"""Channel audit, the mechanical part (process EC, steps EC2 to EC7a; module M3).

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
    for key, label in (("months", "views by month"), ("traffic", "views by traffic source")):
        rows = _rows(raw, key)
        if not rows:
            continue      # not read (a table export has only the videos): checked when it is read
        s = sum(m["views"] or 0 for m in rows)
        if abs(s - tot["views"]) > max(2, 0.02 * tot["views"]):
            reasons.append("%s add up to %s, the total says %s" % (label, s, tot["views"]))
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
    res["ctr_all"] = _pooled_ctr(vids)[0]
    res["total_row_ctr"] = (raw.get("total_row") or {}).get("ctr")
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
    from_table = 0
    if not diag:
        # no video read in detail yet: the table itself has impressions and click-through rate, so gate 2 of every
        # long video can be judged now (95% range); the later gates stay not measured until a detailed reading
        import gates
        for v in vids:
            if v.get("impressions") and v.get("ctr") is not None and (v.get("duration_s") or 0) > LONG_FROM_S:
                d = gates.diagnose({"video_id": v.get("video_id") or v.get("title"), "impressions": v["impressions"], "ctr": v["ctr"]}, ch)
                st = d["gates"]["2"]["status"]
                key = "2" if st == "not passed" else ("none" if st == "passed" else "not measured")
                stops[key] = stops.get(key, 0) + 1
                from_table += 1
    res["gates"] = {"videos_diagnosed": len(diag), "first_not_passed_counts": {k: v for k, v in stops.items() if k != "not measured"},
                    "from_table_gate2": from_table, "gate2_not_measured": stops.get("not measured", 0),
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
    L += ["## 1. Where the channel's numbers come from"]
    if raw["period"] == PERIOD_NOT_STATED:
        L += ["The file does not say which period was selected in Studio. Ask the owner; until then the period is not measured and no total below is a lifetime number."]
    L += ["Views in the period (%s): %s; from YouTube advertising: %s." % (raw["period"], t["views"], pd["views"]),
          "Computed: %s = %s - %s" % (pd["organic_views"], t["views"], pd["views"]),
          "Computed: %s = %s / %s * 100" % (pd["share"], pd["views"], t["views"]),
          "Subscribers gained in the period: %s; gained from the videos themselves: %s. This is not the channel's current subscriber count: that number is on the Studio dashboard, so ask the owner for it before any subscriber goal is computed." % (t.get("subscribers"), res["subscribers_from_videos"])]
    if res.get("ctr_all") is not None and res.get("total_row_ctr") is not None and abs(res["ctr_all"] - res["total_row_ctr"]) > 0.2:
        L += ["The Total row shows a click-through rate of %s%%; the videos together give %s%%. Ask the owner whether rows are missing from the export before relying on either." % (res["total_row_ctr"], res["ctr_all"])]
    L += [""]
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
    if not gs["videos_diagnosed"] and gs.get("from_table_gate2"):
        c = gs["first_not_passed_counts"]
        L.append("From the table, gate 2 (click) only, %d long videos: %d stop at gate 2, %d pass it, %d not measured (range too wide). Gates 3 to 6 need a detailed reading of single videos." % (
            gs["from_table_gate2"], c.get("2", 0), c.get("none", 0), gs.get("gate2_not_measured", 0)))
    elif not gs["videos_diagnosed"]:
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
                "groups": res["groups"], "trajectory": res["trajectory"],
                "ctr_all": res.get("ctr_all"), "total_row_ctr": res.get("total_row_ctr")} if ok else {}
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


# ---------------------------------------------------------------- the Studio table export (manual mode, a long history)
EXPORT_HEADERS = {   # English YouTube Studio, Advanced mode, "Export current view" > .csv ("Table data.csv")
    "Content": "video_id", "Video title": "title", "Video publish time": "published", "Duration": "duration_s",
    "Views": "views", "Watch time (hours)": "watch_hours", "Subscribers": "subscribers", "Impressions": "impressions",
    "Impressions click-through rate (%)": "ctr", "Average view duration": "avg_view_duration_s",
    "Average percentage viewed (%)": "avg_percent_viewed",
}


def parse_number(text, lang="en"):
    """A number as shown in Studio in the owner's language: '3,428' (en), '3.428' or '3 428' (es, lv, de) are 3428;
    '54,7' (es, lv, de) is 54.7; a duration '0:03:25' is 205 seconds. Returns None for empty or '-'."""
    t = (text or "").strip().replace("\u00a0", " ").replace("%", "").strip()
    if t in ("", "-", "\u2013"):
        return None
    t = t.replace(" ", "")
    if ":" in t:
        # a duration as Studio exports it ("0:03:25" or "3:25"), returned in seconds
        try:
            parts = [float(x.replace(",", ".")) for x in t.split(":")]
        except ValueError:
            return None
        sec = 0.0
        for x in parts:
            sec = sec * 60 + x
        return sec
    if lang.split("-")[0] in ("en",):
        t = t.replace(",", "")
    else:
        if "," in t and "." in t:
            t = t.replace(".", "").replace(",", ".")
        elif "," in t:
            t = t.replace(",", ".")
        elif t.count(".") > 1:
            t = t.replace(".", "")      # 1.209.674: every dot is a thousands separator
        elif t.count(".") == 1 and len(t.split(".")[1]) == 3:
            t = t.replace(".", "")      # 3.428 is a thousands separator in es, lv, de
    try:
        return float(t)
    except ValueError:
        return None


PERIOD_NOT_STATED = "not stated"


def from_export(path, time_read, period=None, lang="en", headers=None):
    """Turn the Studio table export (one row per video, a Total row) into the audit reading. A Studio in another
    language gives its own header names: pass them as `headers` {header: field}; numbers are read for `lang`.
    The file does not carry the period chosen in Studio: pass the period the owner says, otherwise it is
    "not stated" (never assumed to be the channel's life)."""
    period = (period or "").strip() or PERIOD_NOT_STATED
    hmap = dict(EXPORT_HEADERS)
    hmap.update(headers or {})
    with open(path, encoding="utf-8-sig") as f:
        rows = list(csv.reader(f))
    head = [hmap.get(h.strip()) for h in rows[0]]
    if "video_id" not in head or "views" not in head:
        raise ValueError("the export has no Content or Views column for this language: give the header names")
    total, vids = None, []
    for r in rows[1:]:
        rec = {k: v for k, v in zip(head, r) if k}
        if (rec.get("video_id") or "").strip().lower() in ("total", "gesamt", "kopā", "total general", "totales"):
            total = rec
            continue
        if not rec.get("video_id"):
            continue
        vids.append(rec)
    if total is None:
        raise ValueError("the export has no Total row, so the videos cannot be checked against the total")
    cols = ["duration_s", "title", "views", "impressions", "ctr", "avg_view_duration_s", "avg_percent_viewed", "watch_hours", "subscribers"]
    num = lambda rec, k: parse_number(rec.get(k), lang) if k in rec else None
    raw = {"time_read": time_read, "path": "manual", "period": period, "source_note": "Studio export %s" % os.path.basename(path),
           "totals": {k: num(total, k) for k in ("views", "impressions", "subscribers", "watch_hours") if num(total, k) is not None},
           "total_row": {"ctr": num(total, "ctr")},
           "months_columns": ["month", "views", "impressions", "ctr", "watch_hours", "subscribers"], "months": [],
           "traffic_columns": ["source", "views", "impressions", "ctr", "avg_view_duration_s", "watch_hours"], "traffic": [],
           "videos_columns": cols + ["video_id"],
           "videos": [[num(v, "duration_s"), v.get("title", ""), num(v, "views"), num(v, "impressions"), num(v, "ctr"),
                       num(v, "avg_view_duration_s"), num(v, "avg_percent_viewed"), num(v, "watch_hours"), num(v, "subscribers"),
                       v["video_id"]] for v in vids]}
    return raw


def record_now(metric, value, quote, channel=None):
    """A current channel number the owner reads from the Studio dashboard (for example today's subscriber count).
    Stored as a reading of "CHANNEL" with period "now"; the owner's words go to the journal."""
    if not quote or not quote.strip():
        raise ValueError("a number from the owner needs the owner's words (--quote)")
    ch = common.channel_dir(channel)
    val = parse_number(str(value), "en") if not isinstance(value, (int, float)) else value
    if val is None:
        raise ValueError("not a number: %s" % value)
    t = common.now_iso()
    with open(os.path.join(ch, "readings.csv"), "a", encoding="utf-8", newline="") as f:
        csv.writer(f).writerow([t, "CHANNEL", "now", metric, val, "", "owner: Studio dashboard", "as stated"])
    journal.append("OBSERVATION", "Owner states the channel's current %s: %s (Studio dashboard)." % (metric, val), source="owner", quote=quote.strip(), channel=ch)
    return "%s now: %s (from the owner)" % (metric, val)


if __name__ == "__main__":
    a = sys.argv[1:]
    channel = a[a.index("--channel") + 1] if "--channel" in a else None
    if a and a[0] == "now":
        # python audit.py now subscribers 2300 --quote "<owner's words>"  (today's number from the Studio dashboard)
        quote = a[a.index("--quote") + 1] if "--quote" in a else None
        print(record_now(a[1], a[2], quote, channel))
        sys.exit(0)
    if a and a[0] == "export":
        lang = a[a.index("--lang") + 1] if "--lang" in a else "en"
        period = a[a.index("--period") + 1] if "--period" in a else None
        raw = from_export(a[1], common.now_iso(), period=period, lang=lang)
        out = os.path.splitext(a[1])[0] + "-audit.json"
        common.write_json(out, raw)
        a = [out] + a[2:]
    r = run(a[0], channel)
    print(r["report"])
    print("\nreading ok: %s; rows written: %s; numbers check: %s %s" % (r["reading_ok"], r["rows_written"], r["numbers_ok"], r["numbers_problems"][:5]))
    sys.exit(0 if r["reading_ok"] and r["numbers_ok"] else 3)
