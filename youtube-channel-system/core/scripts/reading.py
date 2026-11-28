"""Take one reading into the channel folder (steps FB3 to FB5 and FB8; procedure reading/browser.md).

Input: a JSON file written while reading the channel (browser path) or built from the API or from the
owner's screenshots. Nothing is interpreted here: the reading is checked, written with its source,
period and time, and passed to the gate diagnosis.

  {"channel_id": "UC...", "channel_name": "...", "time_read": "2026-11-26T00:25:00-05:00",
   "path": "browser", "period": "since published",
   "videos": [{"video_id": "...", "format": "long", "age_hours": 137,
               "impressions": 3428, "ctr": 0.8, "views": 88, "engaged_views": 26, ...,
               "traffic": [{"source": "Suggested videos", "impressions": 3125, "ctr": 0.6, "views": 28}],
               "retention": [[0, 98.1], [32, 54.7]], "suggesting_videos": [["title", 7.1]]}],
   "same_format_24h": {"long": {"VIDEOID0001": 3135}, "short": {"VIDEOID0002": 5}}}
  same_format_24h: impressions of each video in its first 24 hours, by format; the video itself is left out.

  python reading.py take FILE [--channel DIR]
Exit 0 when every video passed the check, 3 when one or more were refused (they are written as
"not measured" with the reason).
"""
import csv
import json
import os
import re
import statistics
import sys

import catalog
import channel_profile
import checks
import common
import gates
import journal

SCALAR = ["impressions", "ctr", "views", "engaged_views", "unique_viewers", "avg_view_duration_s", "avg_percent_viewed",
          "watch_hours", "likes", "comments", "shares", "subscribers", "end_screen_clicks", "shown_in_feed", "viewed_share"]
UNITS = {"ctr": "percent", "avg_percent_viewed": "percent", "avg_view_duration_s": "seconds", "watch_hours": "hours", "viewed_share": "percent"}
VIDEO_ID = re.compile(r"^[A-Za-z0-9_-]{11}$")


def _registry(ch):
    p = os.path.join(ch, "videos", "registry.csv")
    if not os.path.exists(p):
        return set()
    with open(p, encoding="utf-8", newline="") as f:
        return {r["video_id"] for r in csv.DictReader(f)}


def _existing(ch):
    p = os.path.join(ch, "readings.csv")
    seen = set()
    if os.path.exists(p):
        with open(p, encoding="utf-8", newline="") as f:
            for r in csv.DictReader(f):
                seen.add((r["time_read"], r["video_id"], r["metric"]))
    return seen


def _append_rows(ch, rows):
    seen = _existing(ch)
    new = [r for r in rows if (r[0], r[1], r[3]) not in seen]
    with open(os.path.join(ch, "readings.csv"), "a", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(new)
    return len(new)


def shorts_median(ch, exclude):
    """The channel's median viewed share of its Shorts (latest reading of each), when at least 5 Shorts have it."""
    p = os.path.join(ch, "readings.csv")
    if not os.path.exists(p):
        return None
    latest = {}
    with open(p, encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r.get("metric") != "viewed_share" or r.get("video_id") == exclude:
                continue
            try:
                val = float(r["value"])
            except ValueError:
                continue
            if r["video_id"] not in latest or r["time_read"] >= latest[r["video_id"]][0]:
                latest[r["video_id"]] = (r["time_read"], val)
    vals = [v for _, v in latest.values()]
    return statistics.median(vals) if len(vals) >= 5 else None


def gate_input(v, same_format, made_for_kids=False, shorts_med=None):
    """What the gate diagnosis needs, from one checked video."""
    g = {k: v[k] for k in ("video_id", "unique_viewers", "impressions", "ctr", "traffic", "format", "viewed_share", "shown_in_feed") if k in v}
    if made_for_kids:
        g["made_for_kids"] = True
    if v.get("format") == "short" and shorts_med is not None:
        g["viewed_share_channel_median"] = shorts_med
    ret = dict(v.get("retention") or [])
    near30 = min(ret, key=lambda s: abs(s - 30)) if ret else None
    if near30 is not None and abs(near30 - 30) <= 5:
        g["opening"] = {"share_at_30s": ret[near30]}
    if v.get("avg_percent_viewed") is not None:
        g.setdefault("middle", {})["avg_percent_viewed"] = v["avg_percent_viewed"]
    earlier = [x for x in (same_format or []) if x is not None]
    if v.get("age_hours") is not None and earlier:
        g["exposure"] = {"age_hours": v["age_hours"], "impressions_same_age_median": statistics.median(earlier),
                         "videos_compared": len(earlier)}
    return g


def take(raw, channel=None):
    ch = common.channel_dir(channel)
    perms = common.read_json(os.path.join(ch, "permissions.json"), {}) or {}
    if not perms.get("read_channel"):
        return {"ok": False, "refused": "the owner has not permitted reading the channel (permissions.json read_channel is false)"}
    known = _registry(ch)
    own = (common.read_json(os.path.join(ch, "channel.json"), {}) or {}).get("channel_id")
    out = {"ok": True, "videos": [], "unknown_fields": [], "new_videos": []}
    if not own or own == "not set":
        own = None
        out["channel_id_not_set"] = "channel.json has no channel id yet: write %s there after the owner confirms it is their channel" % raw.get("channel_id")
    rows = []
    for v in raw.get("videos", []):
        vid = v.get("video_id", "")
        if not VIDEO_ID.match(vid):
            out["videos"].append({"video_id": vid, "valid": False, "reasons": ["not a video id"]})
            out["ok"] = False
            continue
        if vid not in known:
            out["new_videos"].append(vid)   # FB3: a video the register does not know becomes a publishing entry
        r = dict(v, time_read=raw.get("time_read"), period=raw.get("period"), channel_id=raw.get("channel_id"))
        if r.get("impressions") and r.get("ctr") is not None and r.get("views_from_impressions") is None:
            r.pop("views_from_impressions", None)
        ok, reasons = checks.reading_valid(r, known | {vid}, channel_id=own)
        unknown = sorted(set(v) - catalog.known_ids() - {"video_id", "age_hours", "title", "views_from_impressions", "retention", "traffic", "suggesting_videos", "format"})
        out["unknown_fields"] += ["%s.%s" % (vid, u) for u in unknown]
        src = "%s: %s" % (raw.get("path", "not given"), raw.get("source_note", "YouTube Studio"))
        if not ok:
            out["ok"] = False
            rows.append([raw.get("time_read"), vid, raw.get("period"), "reading", "", "", src, "not measured: " + "; ".join(reasons)])
            out["videos"].append({"video_id": vid, "valid": False, "reasons": reasons})
            continue
        for k in SCALAR:
            if v.get(k) is not None:
                rows.append([raw["time_read"], vid, raw["period"], k, v[k], UNITS.get(k, "count"), src, "as shown"])
        for t in v.get("traffic") or []:
            for k in ("impressions", "ctr", "views"):
                if t.get(k) is not None:
                    rows.append([raw["time_read"], vid, raw["period"], "traffic:%s:%s" % (t["source"], k), t[k], UNITS.get(k, "count"), src, "as shown"])
        for s, share in v.get("retention") or []:
            rows.append([raw["time_read"], vid, raw["period"], "retention:%ss" % s, share, "percent", src, "read from chart, +-1 point"])
        vdir = os.path.join(ch, "videos", vid)
        os.makedirs(vdir, exist_ok=True)
        stamp = re.sub(r"[^0-9T]", "", raw["time_read"])[:13]
        common.write_json(os.path.join(vdir, "reading-%s.json" % stamp), dict(v, time_read=raw["time_read"], period=raw["period"], source=src))
        same = (raw.get("same_format_24h") or {}).get(v.get("format", "long")) or {}
        if isinstance(same, list):
            raise ValueError("same_format_24h must map video ids to impressions, so that a video is never compared with itself")
        kids = bool(v.get("made_for_kids") or channel_profile.get(ch).get("made_for_kids"))
        diag = gates.diagnose(gate_input(v, [x for k, x in same.items() if k != vid], kids,
                                         shorts_median(ch, vid) if v.get("format") == "short" else None), ch)
        common.write_json(os.path.join(vdir, "gates-%s.json" % stamp), diag)
        out["videos"].append({"video_id": vid, "valid": True, "say": diag.get("say"), "first_not_passed": diag["first_not_passed"]})
    out["rows_written"] = _append_rows(ch, rows)
    journal.append("OBSERVATION", "Reading %s (%s): %d videos, %d valid, %d rows written%s." % (
        raw.get("time_read"), raw.get("path"), len(out["videos"]), sum(1 for x in out["videos"] if x["valid"]), out["rows_written"],
        "; unknown fields queued for learning: " + ", ".join(out["unknown_fields"]) if out["unknown_fields"] else ""), channel=ch)
    if out["unknown_fields"]:
        sched_p = os.path.join(ch, "schedule.json")
        sched = common.read_json(sched_p, {"queue": []})
        sched.setdefault("queue", []).append({"event": "E_UNKNOWN_INDICATOR", "fields": out["unknown_fields"], "added": common.now_iso()})
        common.write_json(sched_p, sched)
    return out


if __name__ == "__main__":
    a = sys.argv[1:]
    channel = a[a.index("--channel") + 1] if "--channel" in a else None
    if not a or a[0] != "take":
        print(__doc__)
        sys.exit(1)
    res = take(common.read_json(a[1]), channel)
    print(json.dumps(res, ensure_ascii=False, indent=2))
    sys.exit(0 if res["ok"] else 3)
