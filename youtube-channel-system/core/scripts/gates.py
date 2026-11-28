"""Gate diagnosis: how far did this video get (canon section 17; steps EC7a and FB8).

Six gates in a fixed order: 1 idea, 2 click, 3 promise, 4 attention, 5 payoff, 6 more.
A gate is "not passed" only when the whole 95% range of its indicator lies on the wrong side of the
threshold, "passed" only when the whole range lies on the right side, otherwise "not measured".
Not measured never counts as passed. The first gate not passed is where the work goes.

Input: a JSON file with what was read for one video. Every field is optional; what is absent is
"not measured". Shares and rates are in percent.

  {"video_id": "...", "unique_viewers": 37,
   "impressions": 3300, "ctr": 0.75,
   "traffic": [{"source": "Suggested videos", "impressions": 1200, "ctr": 0.5}, ...],
   "opening": {"share_at_30s": 65.5, "loss_per_10s": 12.0, "background_loss_per_10s": 8.0,
               "channel_typical_share_at_30s": 60.0},
   "middle": {"problem_lines": 0, "avg_percent_viewed": 38.0, "channel_median_percent_viewed": 35.0},
   "payoff": {"answer_given": true, "share_reaching_payoff": 40.0, "likes": 5, "views": 80,
              "channel_median_like_rate": 4.0},
   "more": {"end_screen_shown": 30, "end_screen_clicks": 2, "channel_median_end_screen_rate": 5.0,
            "videos_with_data": 6},
   "demand": {"evidence_before_publishing": true, "channel_median_impressions": 3000},
   "exposure": {"age_hours": 14.5, "impressions_same_age_median": 2900, "videos_compared": 3}}
  Shorts and long videos are different formats: compare only videos of the same format.

  python gates.py reading.json [--channel DIR]
"""
import json
import math
import os
import sys

import common

NAMES = {1: "idea", 2: "click", 3: "promise", 4: "attention", 5: "payoff", 6: "more"}
INTENT = ("youtube search", "channel pages", "search")
SHOWN = ("browse features", "suggested videos", "home", "browse", "suggested")
MIN_SAMPLE = 50


def _thresholds(channel=None):
    data = common.read_json(os.path.join(common.channel_dir(channel), "thresholds.json"), {}) or {}
    by_id = {t["id"]: t for t in data.get("thresholds", [])}
    sample = data.get("sample", {})
    def num(key, default):
        v = by_id.get(key, {}).get("value", default)
        return float(v) if isinstance(v, (int, float)) else default
    return {"exposure": num("exposure_low", 25.0), "exposure_min_videos": num("exposure_min_videos", 3.0),
            "intent_min": num("gate2_cause_min_intent", 30.0),
            "click": num("gate2_click", 2.0), "promise": num("gate3_promise", 2.0),
            "attention": num("gate4_attention", 2.0), "min_sample": sample.get("not_measured_below", MIN_SAMPLE)}


def _pct_range(percent, n):
    rng = common.ci95(percent / 100.0, n)
    return None if rng is None else (rng[0] * 100.0, rng[1] * 100.0)


def _fmt(rng):
    return "not measured" if rng is None else "%.2f%% to %.2f%%" % rng


def _group(traffic, names):
    rows = [t for t in traffic if t.get("source", "").lower() in names and t.get("ctr") is not None and t.get("impressions")]
    imp = sum(t["impressions"] for t in rows)
    clicks = sum(t["impressions"] * t["ctr"] / 100.0 for t in rows)
    return imp, clicks


def by_source(traffic, threshold):
    """Click-through rate per traffic source with its 95% range and status."""
    out = []
    for t in traffic:
        if t.get("impressions") and t.get("ctr") is not None:
            rng = _pct_range(t["ctr"], t["impressions"])
            out.append({"source": t["source"], "impressions": t["impressions"], "ctr": t["ctr"],
                        "range": _fmt(rng), "status": common.range_status(rng, threshold)})
    return out


def _two_prop_z(c1, n1, c2, n2):
    if n1 <= 0 or n2 <= 0:
        return None
    p = (c1 + c2) / (n1 + n2)
    if p <= 0 or p >= 1:
        return None
    return (c1 / n1 - c2 / n2) / math.sqrt(p * (1 - p) * (1.0 / n1 + 1.0 / n2))


def click_cause(traffic, threshold, intent_min=30):
    """Packaging or audience (canon 17.6). Needs impressions and click-through rate per traffic source.

    Packaging: low also where viewers arrive with intent (search, channel page).
    Audience: low where the platform shows the video beside other videos, normal where viewers chose it.
    The same packaging clicking much better in one place the platform shows it (browse) than in another
    (suggested) is reported as support for the audience hypothesis, never as a verdict."""
    i_imp, i_clicks = _group(traffic, INTENT)
    s_imp, s_clicks = _group(traffic, SHOWN)
    notes = []
    sug = _group(traffic, ("suggested videos", "suggested"))
    brw = _group(traffic, ("browse features", "browse", "home"))
    z = _two_prop_z(brw[1], brw[0], sug[1], sug[0])
    if z is not None and abs(z) >= 1.96:
        notes.append("the same title and thumbnail got %.1f times the click-through rate in browse (%.0f impressions) as in suggested (%.0f impressions); z = %.2f, not chance: this supports the audience hypothesis for suggested" % (
            (brw[1] / brw[0]) / (sug[1] / sug[0]) if sug[1] else float("inf"), brw[0], sug[0], z))
    if i_imp < intent_min or s_imp <= 0:
        why = "where viewers arrive with intent there are %.0f impressions (at least %.0f needed)" % (i_imp, intent_min) if s_imp > 0 else "click-through rate by traffic source was not read"
        return "not separated", "; ".join([why] + notes)
    intent = _pct_range(100.0 * i_clicks / i_imp, i_imp)
    shown = _pct_range(100.0 * s_clicks / s_imp, s_imp)
    s_intent = common.range_status(intent, threshold)
    s_shown = common.range_status(shown, threshold)
    detail = "; ".join(["where viewers arrive with intent: %s; where the platform shows it: %s" % (_fmt(intent), _fmt(shown))] + notes)
    if s_intent == "not passed" and s_shown == "not passed":
        return "packaging", detail
    if s_shown == "not passed" and (s_intent == "passed" or intent[0] > shown[1]):
        return "audience", detail
    return "not separated", detail


def diagnose(r, channel=None):
    th = _thresholds(channel)
    uniq = r.get("unique_viewers")
    enough = uniq is not None and uniq >= th["min_sample"]
    small = "sample too small: %s unique viewers (below %d)" % (uniq, th["min_sample"]) if uniq is not None else "unique viewers not read"
    g = {}
    short = r.get("format") == "short"
    kids = bool(r.get("made_for_kids"))

    # 2 click (for a Short: viewed vs. swiped away in the Shorts feed; no benchmark is published, so the
    # threshold is the channel's own median of its Shorts)
    if short:
        vs, shown, med = r.get("viewed_share"), r.get("shown_in_feed"), r.get("viewed_share_channel_median")
        if vs is None or not shown:
            g[2] = {"status": "not measured", "why": "Short: viewed (vs. swiped away) or shown in feed not read"}
        elif med is None:
            g[2] = {"status": "not measured", "why": "Short: viewed %s%% of %s shown in feed; no benchmark is published, and the channel's own median needs 5 Shorts with data" % (vs, shown)}
        else:
            rng = _pct_range(vs, shown)
            g[2] = {"status": common.range_status(rng, med), "why": "Short: viewed (vs. swiped away) %s, the channel's Shorts median %s%%" % (_fmt(rng), med)}
    elif r.get("impressions") and r.get("ctr") is not None:
        rng = _pct_range(r["ctr"], r["impressions"])
        st = common.range_status(rng, th["click"])
        g[2] = {"status": st, "why": "click-through rate %s%% on %s impressions, 95%% range %s, threshold %s%%" % (r["ctr"], r["impressions"], _fmt(rng), th["click"])}
        if st == "not passed":
            cause, detail = click_cause(r.get("traffic") or [], th["click"], th["intent_min"])
            g[2]["cause"] = cause
            g[2]["cause_detail"] = detail
        if r.get("traffic"):
            g[2]["by_source"] = by_source(r["traffic"], th["click"])
    else:
        g[2] = {"status": "not measured", "why": "impressions or click-through rate not read"}

    # 3 promise
    o = r.get("opening") or {}
    if short:
        g[3] = {"status": "not measured", "why": "Short: the opening is measured in gate 2 (viewed vs. swiped away)"}
    elif not enough:
        g[3] = {"status": "not measured", "why": small}
    elif o.get("share_at_30s") is not None and o.get("channel_typical_share_at_30s") is not None:
        rng = _pct_range(o["share_at_30s"], uniq)
        g[3] = {"status": common.range_status(rng, o["channel_typical_share_at_30s"]),
                "why": "share at 0:30 %s%%, 95%% range %s, channel typical %s%%" % (o["share_at_30s"], _fmt(rng), o["channel_typical_share_at_30s"])}
    elif o.get("loss_per_10s") is not None and o.get("background_loss_per_10s"):
        ratio = o["loss_per_10s"] / o["background_loss_per_10s"]
        g[3] = {"status": "not passed" if ratio >= th["promise"] else "passed",
                "why": "opening loss per 10 s is %.1f times the background (threshold %s)" % (ratio, th["promise"])}
    else:
        g[3] = {"status": "not measured", "why": "opening retention not read"}

    # 4 attention
    m = r.get("middle") or {}
    if not enough:
        g[4] = {"status": "not measured", "why": small}
    elif m.get("problem_lines") is None and m.get("avg_percent_viewed") is None:
        g[4] = {"status": "not measured", "why": "retention by lines not read"}
    else:
        bad = []
        if (m.get("problem_lines") or 0) > 0:
            bad.append("%d problem lines in the middle" % m["problem_lines"])
        if m.get("avg_percent_viewed") is not None and m.get("channel_median_percent_viewed") is not None:
            if m["avg_percent_viewed"] > 100 or m["channel_median_percent_viewed"] > 100:
                # a Short that loops: the share is above 100%, so no range; a plain comparison, said as such
                if m["avg_percent_viewed"] < m["channel_median_percent_viewed"]:
                    bad.append("average percent viewed %s%% below the channel median %s%% (looping Short: point comparison, no range)" % (m["avg_percent_viewed"], m["channel_median_percent_viewed"]))
            else:
                rng = _pct_range(m["avg_percent_viewed"], uniq)
                if common.range_status(rng, m["channel_median_percent_viewed"]) == "not passed":
                    bad.append("average percent viewed %s below the channel median %s%%" % (_fmt(rng), m["channel_median_percent_viewed"]))
        g[4] = {"status": "not passed" if bad else "passed", "why": "; ".join(bad) or "no problem lines; percent viewed not below the channel median"}

    # 5 payoff (partly measurable: the platform's satisfaction surveys are not shown to the owner)
    p = r.get("payoff") or {}
    if p.get("answer_given") is False:
        g[5] = {"status": "not passed", "why": "the promised answer is not given in the video"}
    elif not enough:
        g[5] = {"status": "not measured", "why": small}
    elif p.get("likes") is not None and p.get("views") and p.get("channel_median_like_rate") is not None:
        rng = _pct_range(100.0 * p["likes"] / p["views"], p["views"])
        st = common.range_status(rng, p["channel_median_like_rate"])
        if st == "passed" and p.get("share_reaching_payoff") is not None and p["share_reaching_payoff"] < 50.0:
            st = "not passed"
        g[5] = {"status": st, "why": "like rate %s, channel median %s%%; share reaching the payoff %s%%" % (_fmt(rng), p["channel_median_like_rate"], p.get("share_reaching_payoff"))}
    else:
        g[5] = {"status": "not measured", "why": "likes or the channel median not read"}
    g[5]["note"] = "partly measurable: satisfaction surveys are not visible to the owner" + (
        "; made for kids: comments are not available" if kids else "")

    # 6 more
    mo = r.get("more") or {}
    if kids:
        if mo.get("playlist_views_share") is not None and mo.get("channel_median_playlist_views_share") is not None and mo.get("views"):
            rng = _pct_range(mo["playlist_views_share"], mo["views"])
            g[6] = {"status": common.range_status(rng, mo["channel_median_playlist_views_share"]),
                    "why": "made for kids: share of views from playlists %s, channel median %s%%" % (_fmt(rng), mo["channel_median_playlist_views_share"])}
        else:
            g[6] = {"status": "not measured", "why": "made for kids: end screens, cards and notifications are not available (YouTube Help 9632097); gate 6 is read from views from playlists and returning viewers"}
    elif (mo.get("videos_with_data") or 0) < 5:
        g[6] = {"status": "not measured", "why": "fewer than 5 earlier videos with data to compare with"}
    elif mo.get("end_screen_shown") and mo.get("end_screen_clicks") is not None and mo.get("channel_median_end_screen_rate") is not None:
        rng = _pct_range(100.0 * mo["end_screen_clicks"] / mo["end_screen_shown"], mo["end_screen_shown"])
        g[6] = {"status": common.range_status(rng, mo["channel_median_end_screen_rate"]),
                "why": "end-screen click rate %s, channel median %s%%" % (_fmt(rng), mo["channel_median_end_screen_rate"])}
    else:
        g[6] = {"status": "not measured", "why": "end-screen data not read"}

    # 1 idea: before publishing by evidence; after publishing only by exclusion
    d = r.get("demand") or {}
    if d.get("evidence_before_publishing") is False:
        g[1] = {"status": "not passed", "why": "no evidence of demand for the topic before publishing"}
    elif all(g[i]["status"] == "passed" for i in (2, 3, 4, 5)) and r.get("impressions") and d.get("channel_median_impressions"):
        low = r["impressions"] < d["channel_median_impressions"]
        g[1] = {"status": "not passed" if low else "passed",
                "why": "gates 2 to 5 passed; impressions %s against the channel median %s" % (r["impressions"], d["channel_median_impressions"])}
    else:
        g[1] = {"status": "not measured", "why": "can be concluded only when gates 2 to 5 are passed"}

    first = next((i for i in range(1, 7) if g[i]["status"] == "not passed"), None)
    out = {"video_id": r.get("video_id"), "gates": {str(i): dict(name=NAMES[i], **g[i]) for i in range(1, 7)},
           "first_not_passed": first}
    # exposure: a video the platform has barely shown cannot be judged at any gate (canon 17.11)
    ex = r.get("exposure") or {}
    compared = ex.get("videos_compared") or 0
    if r.get("impressions") is not None and ex.get("impressions_same_age_median") and compared >= th["exposure_min_videos"]:
        ratio = 100.0 * r["impressions"] / ex["impressions_same_age_median"]
        low = ratio < th["exposure"]
        out["exposure"] = {"status": "low" if low else "normal",
                           "why": "%s impressions at %s hours; %s earlier videos of the same format had a median of %s at the same age: %.1f%%" % (
                               r["impressions"], ex.get("age_hours"), compared, ex["impressions_same_age_median"], ratio)}
    elif ex.get("impressions_same_age_median"):
        out["exposure"] = {"status": "not measured",
                           "why": "only %s earlier video(s) of the same format to compare with at the same age (at least %.0f needed)" % (compared, th["exposure_min_videos"])}
    else:
        out["exposure"] = {"status": "not measured", "why": "impressions of earlier videos at the same age not read"}
    if out["exposure"]["status"] == "low" and first is None:
        out["say"] = ("The platform has barely shown this video: %s. No gate can be judged yet. Hypotheses to test, not verdicts: "
                      "interest in the topic (gate 1); how viewers responded to the channel's earlier videos; the season. "
                      "Do not repair the script or the packaging of a video that has not been shown." % out["exposure"]["why"])
        return out
    if first:
        out["say"] = "This video stops at gate %d (%s): %s." % (first, NAMES[first], g[first]["why"])
        if first == 2 and not short:
            out["say"] += " Cause: %s%s." % (g[2].get("cause", "not separated"), (" (" + g[2]["cause_detail"] + ")") if g[2].get("cause_detail") else "")
        later = [i for i in range(first + 1, 7) if g[i]["status"] == "not measured"]
        if later:
            out["say"] += " Gates %s cannot be judged yet." % ", ".join(str(i) for i in later)
    elif all(g[i]["status"] == "passed" for i in range(1, 7)):
        out["say"] = "This video passed all six gates."
    else:
        out["say"] = "No gate is shown as not passed, but gates %s are not measured, so nothing is confirmed as passed there." % ", ".join(str(i) for i in range(1, 7) if g[i]["status"] == "not measured")
    return out


if __name__ == "__main__":
    args = sys.argv[1:]
    channel = None
    if "--channel" in args:
        channel = args[args.index("--channel") + 1]
    reading = common.read_json(args[0])
    print(json.dumps(diagnose(reading, channel), ensure_ascii=False, indent=2))
