"""Channel audit, the mechanical part (process IV, steps IV2 to IV7a; module M3).

Input: one channel-level reading (lifetime), written while reading the channel (reading/browser.md,
section "Channel audit"). Output: checks, the channel level, the trajectory, the split by format and by
series, the gate status of the channel, and a report draft in which every number is a stored value or a
"Computed:" line. The judgement (what it means, what to do) stays with the assistant and the owner.

  python audit.py FILE [--channel DIR]       writes channel/reports/audit-<date>.md and .json
"""
import csv
import glob
import json
import os
import re
import statistics
import sys

import checks
import common
import journal

LONG_FROM_S = 180          # longer than 3 minutes is a long video (Shorts are at most 3 minutes)
PAID = ("youtube advertising", "advertising")


def _rows(raw, key):
    cols = raw[key + "_columns"]
    return [dict(zip(cols, r)) for r in raw.get(key, [])]


def series_of(title):
    if " | " in title:
        return title.rsplit(" | ", 1)[1].split(",")[0].strip()
    return "no series"


def _pooled_ctr(videos):
    imp = sum(v["impressions"] or 0 for v in videos)
    clicks = sum((v["impressions"] or 0) * (v["ctr"] or 0) / 100.0 for v in videos)
    if imp <= 0:
        return None, None, 0
    rng = common.ci95(clicks / imp, imp)
    return round(100.0 * clicks / imp, 2), (round(rng[0] * 100, 2), round(rng[1] * 100, 2)), imp


def check(raw):
    """Do the parts add up to the totals (canon 10 b)."""
    reasons = []
    tot = raw["totals"]
    vids = _rows(raw, "videos")
    for k in ("views", "impressions"):
        s = sum(v[k] or 0 for v in vids)
        if abs(s - tot[k]) > max(2, 0.02 * tot[k]):
            reasons.append("%s of the videos add up to %s, the total says %s" % (k, s, tot[k]))
    s = sum(m["views"] or 0 for m in _rows(raw, "months"))
    if abs(s - tot["views"]) > max(2, 0.02 * tot["views"]):
        reasons.append("views by month add up to %s, the total says %s" % (s, tot["views"]))
    s = sum(t["views"] or 0 for t in _rows(raw, "traffic"))
    if abs(s - tot["views"]) > max(2, 0.02 * tot["views"]):
        reasons.append("views by traffic source add up to %s, the total says %s" % (s, tot["views"]))
    return (not reasons), reasons


def analyse(raw, channel=None):
    ch = common.channel_dir(channel)
    tot = raw["totals"]
    vids = _rows(raw, "videos")
    for v in vids:
        v["format"] = "long" if (v["duration_s"] or 0) > LONG_FROM_S else "short"
        v["series"] = series_of(v["title"])
    traffic = _rows(raw, "traffic")
    paid = sum(t["views"] or 0 for t in traffic if t["source"].lower() in PAID)
    res = {"time_read": raw["time_read"], "period": raw["period"], "totals": tot}
    res["paid"] = {"views": paid, "organic_views": tot["views"] - paid, "share": round(100.0 * paid / tot["views"], 1) if tot["views"] else None}
    res["subscribers_from_videos"] = sum(v["subscribers"] or 0 for v in vids)
    groups = {}
    for key in ("format", "series"):
        for name in sorted({v[key] for v in vids}):
            g = [v for v in vids if v[key] == name]
            ctr, rng, imp = _pooled_ctr(g)
            pv = [v["avg_percent_viewed"] for v in g if v["avg_percent_viewed"] is not None]
            groups["%s:%s" % (key, name)] = {"videos": len(g), "views": sum(v["views"] or 0 for v in g),
                                            "median_views": statistics.median([v["views"] or 0 for v in g]),
                                            "impressions": imp, "ctr": ctr, "ctr_range": rng,
                                            "median_percent_viewed": round(statistics.median(pv), 1) if pv else None}
    res["groups"] = groups
    months = _rows(raw, "months")
    traj = []
    for i, m in enumerate(months):
        d = None if i == 0 else (m["views"] or 0) - (months[i - 1]["views"] or 0)
        traj.append({"month": m["month"], "views": m["views"], "change": d})
    for i in range(2, len(traj)):
        traj[i]["acceleration"] = traj[i]["change"] - traj[i - 1]["change"]
    res["trajectory"] = traj
    # gates: latest diagnosis of every video the system has read
    diag = {}
    for p in sorted(glob.glob(os.path.join(ch, "videos", "*", "gates-*.json"))):
        d = common.read_json(p)
        diag[d.get("video_id")] = d
    stops = {}
    for vid, d in diag.items():
        k = d.get("first_not_passed") or "none"
        stops[str(k)] = stops.get(str(k), 0) + 1
    res["gates"] = {"videos_diagnosed": len(diag), "first_not_passed_counts": stops,
                    "by_video": {k: d.get("say") for k, d in diag.items()}}
    return res, vids


def store_rows(raw, vids, channel=None):
    """The channel-level reading enters readings.csv like any other reading."""
    ch = common.channel_dir(channel)
    src = "%s: %s" % (raw.get("path"), raw.get("source_note"))
    rows = []
    for k, v in raw["totals"].items():
        rows.append([raw["time_read"], "channel", raw["period"], k, v, "", src, "as shown"])
    for m in _rows(raw, "months"):
        for k in ("views", "impressions", "ctr", "watch_hours", "subscribers"):
            if m[k] is not None:
                rows.append([raw["time_read"], "channel", m["month"], k, m[k], "", src, "as shown"])
    for t in _rows(raw, "traffic"):
        for k in ("views", "impressions", "ctr", "avg_view_duration_s", "watch_hours"):
            if t[k] is not None:
                rows.append([raw["time_read"], "channel", raw["period"], "traffic:%s:%s" % (t["source"], k), t[k], "", src, "as shown"])
    for v in vids:
        key = "title:" + v["title"][:60]
        for k in ("duration_s", "views", "impressions", "ctr", "avg_view_duration_s", "avg_percent_viewed", "watch_hours", "subscribers"):
            if v[k] is not None:
                rows.append([raw["time_read"], key, raw["period"], k, v[k], "", src, "as shown"])
    p = os.path.join(ch, "readings.csv")
    seen = set()
    with open(p, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            seen.add((r["time_read"], r["video_id"], r["period"], r["metric"]))
    new = [r for r in rows if (r[0], r[1], r[2], r[3]) not in seen]
    with open(p, "a", encoding="utf-8", newline="") as f:
        csv.writer(f).writerows(new)
    return len(new)


def report(res, raw, ok, reasons):
    t = res["totals"]
    L = ["# Channel audit, %s" % raw["time_read"][:10], "",
         "Reading: %s, period %s. Thresholds are the kit's starting values; the owner has not approved them yet." % (raw["time_read"], raw["period"]), ""]
    if not ok:
        L += ["The reading did not pass its checks: " + "; ".join(reasons) + ". Nothing below is concluded from it.", ""]
        return "\n".join(L)
    pd = res["paid"]
    L += ["## 1. Where the channel's numbers come from",
          "Views in the channel's life: %s; from YouTube advertising: %s." % (t["views"], pd["views"]),
          "Computed: %s = %s - %s" % (pd["organic_views"], t["views"], pd["views"]),
          "Computed: %s = %s / %s * 100" % (pd["share"], pd["views"], t["views"]),
          "Subscribers: %s; gained from the videos themselves: %s." % (t["subscribers"], res["subscribers_from_videos"]), ""]
    L += ["## 2. Formats and series"]
    for k, g in res["groups"].items():
        rng = "%s%% to %s%%" % g["ctr_range"] if g["ctr_range"] else "not measured"
        L.append("- %s: %s video(s), %s views, median %s views per video; click-through rate %s%% on %s impressions (95%% range %s); median share viewed %s%%." % (
            k.split(":", 1)[1], g["videos"], g["views"], g["median_views"], g["ctr"], g["impressions"], rng, g["median_percent_viewed"]))
    L += ["", "## 3. Trajectory by month (all sources)"]
    for m in res["trajectory"]:
        L.append("- %s: %s views%s%s" % (m["month"], m["views"], "" if m["change"] is None else ", change %s" % m["change"],
                                         "" if m.get("acceleration") is None else ", acceleration %s" % m["acceleration"]))
    L += ["", "## 4. Gates"]
    gs = res["gates"]
    if not gs["videos_diagnosed"]:
        L.append("No video has been read in detail yet: not measured.")
    for vid, say in gs["by_video"].items():
        L.append("- %s: %s" % (vid, say))
    return "\n".join(L)


def run(path, channel=None):
    ch = common.channel_dir(channel)
    raw = common.read_json(path)
    ok, reasons = check(raw)
    res, vids = analyse(raw, ch)
    written = store_rows(raw, vids, ch) if ok else 0
    text = report(res, raw, ok, reasons)
    stamp = re.sub(r"[^0-9T]", "", raw["time_read"])[:13]
    os.makedirs(os.path.join(ch, "reports"), exist_ok=True)
    # what this script computed from the stored readings, so that the number check can trace it
    computed = {"paid": res["paid"], "subscribers_from_videos": res["subscribers_from_videos"],
                "groups": res["groups"], "trajectory": res["trajectory"]} if ok else {}
    common.write_json(os.path.join(ch, "reports", "audit-%s.json" % stamp), {"computed": computed})
    ok_n, why = checks.numbers_have_sources(text, checks.data_values(ch))
    with open(os.path.join(ch, "reports", "audit-%s.md" % stamp), "w", encoding="utf-8") as f:
        f.write(text + "\n")
    common.write_json(os.path.join(ch, "reports", "audit-%s.json" % stamp), dict(res, computed=computed, reading_ok=ok, reading_reasons=reasons, numbers_ok=ok_n, numbers_problems=why))
    st_p = os.path.join(ch, "state.json")
    st = common.read_json(st_p, {})
    st["gates_channel"] = res["gates"]["first_not_passed_counts"] or "not measured"
    common.write_json(st_p, st)
    journal.append("ANALYSIS", "Channel audit %s: reading %s, %d rows written, numbers check %s." % (
        raw["time_read"], "valid" if ok else "refused (" + "; ".join(reasons) + ")", written, "passed" if ok_n else "failed: " + "; ".join(why[:3])), channel=ch)
    return {"reading_ok": ok, "reasons": reasons, "rows_written": written, "numbers_ok": ok_n, "numbers_problems": why, "report": text}


if __name__ == "__main__":
    a = sys.argv[1:]
    channel = a[a.index("--channel") + 1] if "--channel" in a else None
    r = run(a[0], channel)
    print(r["report"])
    print("\nreading ok: %s; rows written: %s; numbers check: %s %s" % (r["reading_ok"], r["rows_written"], r["numbers_ok"], r["numbers_problems"][:5]))
    sys.exit(0 if r["reading_ok"] and r["numbers_ok"] else 3)
