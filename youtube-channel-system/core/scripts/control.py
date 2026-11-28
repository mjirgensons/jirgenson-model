"""Control function of the Jirgenson Model (steps FB6, FB9; used by EC19 and CC1).

This is the core of the system in code, so that it never depends on what the model remembers:
for every goal parameter in state.json

  S     the measured value now, computed from readings.csv, with the rows it came from (canon 2.1)
  E     S minus G with a sign, and as a share of G (canon 3.0)
  zone  by the passport's boundaries, with a stricter exit than entry (canon 3.1, 3.3); "not set" when the
        passport has no boundaries, "not measured" when S is not measured
  path  speed per day from the state history, the speed still needed to reach G by the deadline, the value
        at the deadline if nothing changes, and whether that lands within the goal's tolerance (canon 7.6, 7.7)

and for every forecast written before a video: the fact, the error and whether the fact is in the range.
Nothing is guessed: what cannot be computed from stored readings is "not measured", with the reason.

A goal carries its measurement in "measure" (written when the passport is approved, from its definitions):
  {"kind": "sum" | "pooled_ctr" | "latest" | "mean", "metric": "watch_hours",
   "videos": ["id", ...] or {"title_contains": "Lecture"}, "exclude_traffic": ["YouTube advertising"],
   "traffic": ["Browse features", "Suggested videos"], "window_days": 28, "unit": "hours"}
A goal of the whole channel or from outside YouTube (bookings, sales) reads rows with video_id "CHANNEL"
and its own period: {"kind": "latest", "metric": "bookings", "videos": ["CHANNEL"], "period": "28 days"}.
and may carry "direction" ("up" or "down"), "deadline", "tolerance_pct" and
  "zones": {"red": 10, "yellow": 20, "exit_margin": 2}   (for "up": red below 10, yellow below 20)

  python control.py state        update state.json and state-history.jsonl, print the state
  python control.py forecasts    compare forecasts with readings, append the facts to forecasts.jsonl
  python control.py run          both: step FB6, then FB9
"""
import csv
import datetime
import json
import os
import sys

import common
import journal

HISTORY = "state-history.jsonl"
ZONE_ORDER = {"green": 0, "yellow": 1, "red": 2}


# ---------------------------------------------------------------- reading the stored data

def readings(ch):
    p = os.path.join(ch, "readings.csv")
    if not os.path.exists(p):
        return []
    out = []
    with open(p, encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            try:
                r["value"] = float(r["value"])
            except (TypeError, ValueError):
                continue
            out.append(r)
    return out


def registry(ch):
    p = os.path.join(ch, "videos", "registry.csv")
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8", newline="") as f:
        return list(csv.DictReader(f))


def parse_time(s):
    if not s:
        return None
    s = s.strip()
    for fmt in (None, "%Y-%m-%d %H:%M", "%Y-%m-%d"):
        try:
            d = datetime.datetime.fromisoformat(s) if fmt is None else datetime.datetime.strptime(s, fmt)
        except ValueError:
            continue
        if d.tzinfo is None:
            d = d.replace(tzinfo=common.now().tzinfo)
        return d
    return None


def published(reg, vid):
    for r in reg:
        if r.get("video_id") == vid:
            return parse_time(r.get("published"))
    return None


def videos_for(measure, reg):
    v = measure.get("videos")
    if isinstance(v, list):
        return v
    if isinstance(v, dict) and v.get("title_contains"):
        return [r["video_id"] for r in reg if v["title_contains"] in (r.get("title") or "") and published(reg, r["video_id"])]
    return [r["video_id"] for r in reg if published(reg, r["video_id"])]


def latest_reading(rows, vid, metric, period="since published"):
    """The newest reading of one metric for one video (or for "CHANNEL"), for the given period."""
    same = (lambda v: v.upper() == "CHANNEL") if vid.upper() == "CHANNEL" else (lambda v: v == vid)   # the audit writes "channel"
    cand = [r for r in rows if same(r["video_id"]) and r["metric"] == metric and r.get("period", "").startswith(period)]
    return max(cand, key=lambda r: r["time_read"]) if cand else None


def at_time(rows, vid, metric, t):
    for r in rows:
        if r["video_id"] == vid and r["metric"] == metric and r["time_read"] == t:
            return r
    return None


# ---------------------------------------------------------------- S: the measured value of one goal

def measure_goal(goal, rows, reg, now):
    m = goal.get("measure")
    if not m:
        return {"status": "not measured", "why": "the goal has no measurement definition yet (written when the passport is approved)"}
    vids = videos_for(m, reg)
    if not vids:
        return {"status": "not measured", "why": "no published video matches the goal's definition"}
    kind, metric = m.get("kind", "sum"), m.get("metric")
    used, notes, missing = [], [], []
    window = m.get("window_days")
    if kind == "pooled_ctr":
        clicks = impressions = 0.0
        for vid in vids:
            for src in m.get("traffic") or []:
                ri = latest_reading(rows, vid, "traffic:%s:impressions" % src)
                if ri is None:
                    missing.append("%s %s" % (vid, src))
                    continue
                rc = at_time(rows, vid, "traffic:%s:ctr" % src, ri["time_read"])
                if rc is None:
                    missing.append("%s %s click-through rate" % (vid, src))
                    continue
                impressions += ri["value"]
                clicks += ri["value"] * rc["value"] / 100.0
                used += [ri, rc]
        if impressions <= 0:
            return {"status": "not measured", "why": "no impressions read for these traffic sources", "missing": missing}
        share = clicks / impressions
        rng = common.ci95(share, impressions)
        out = {"status": "measured", "value": round(share * 100.0, 2), "unit": "percent",
               "range": [round(rng[0] * 100.0, 2), round(rng[1] * 100.0, 2)], "impressions": impressions}
    else:
        vals = []
        for vid in vids:
            r = latest_reading(rows, vid, metric, m.get("period") or "since published")
            if r is None:
                missing.append(vid)
                continue
            v = r["value"]
            used.append(r)
            for src in m.get("exclude_traffic") or []:
                x = at_time(rows, vid, "traffic:%s:%s" % (src, metric), r["time_read"])
                if x is not None:
                    v -= x["value"]
                    used.append(x)
                else:
                    notes.append("Assumption: %s has no %s row from %s in the reading of %s; counted as 0" % (vid, src, metric, r["time_read"]))
            if window:
                pub = published(reg, vid)
                if pub and (now - pub).days > window:
                    notes.append("%s is %d days old: its total since publishing covers more than the %d-day window" % (vid, (now - pub).days, window))
            vals.append(v)
        if not vals:
            return {"status": "not measured", "why": "no reading of %s for these videos" % metric, "missing": missing}
        if kind == "sum":
            value = sum(vals)
        elif kind == "mean":
            value = sum(vals) / len(vals)
        else:
            value = vals[-1]
        out = {"status": "measured", "value": round(value, 2), "unit": m.get("unit", "")}
        if any("covers more than" in n for n in notes):
            out["status"] = "not measured"
            out["why"] = "a video is older than the window, so its total since publishing is not the window's value"
    out["videos"] = vids
    out["basis"] = max((r["time_read"] for r in used), default=None)
    oldest = min((r["time_read"] for r in used), default=None)
    out["spread_days"] = round((parse_time(out["basis"]) - parse_time(oldest)).total_seconds() / 86400.0, 2) if oldest else None
    if out["spread_days"] and out["spread_days"] >= 1:
        out.setdefault("notes", []).append("the readings behind this value span %.1f days (oldest %s): re-read the older videos for a value of one moment" % (out["spread_days"], oldest))
    out["rows"] = [{"time_read": r["time_read"], "video_id": r["video_id"], "metric": r["metric"], "value": r["value"]} for r in used]
    if missing:
        out["missing"] = missing
    if notes:
        out["notes"] = notes
    return out


# ---------------------------------------------------------------- E, zone and path

def error(goal, s):
    t = goal.get("target")
    if isinstance(t, list):
        return {"status": "not measured", "why": "the goal has %d targets; each needs its own goal line to be compared" % len(t)}
    if not isinstance(t, (int, float)):
        return {"status": "not measured", "why": "target not set"}
    if s.get("status") != "measured":
        return {"status": "not measured", "why": s.get("why", "state not measured")}
    e = s["value"] - t
    out = {"status": "measured", "error": round(e, 2), "error_pct": round(100.0 * e / abs(t), 1) if t else None,
           "achieved_pct": round(100.0 * s["value"] / t, 1) if t else None}
    if "range" in s:  # a share measured on a sample: judged only when the whole range lies on one side
        up = goal.get("direction", "up") == "up"
        out["verdict"] = common.range_status([s["range"][0] / 100.0, s["range"][1] / 100.0], t / 100.0, up)
    return out


def zone(goal, s, previous):
    z = goal.get("zones")
    if s.get("status") != "measured":
        return "not measured"
    if not z:
        return "not set"
    v, up = s["value"], goal.get("direction", "up") == "up"
    margin = float(z.get("exit_margin", 0))

    def worse(val, edge):
        return val < edge if up else val > edge

    raw = "red" if worse(v, z["red"]) else ("yellow" if worse(v, z["yellow"]) else "green")
    prev = previous if previous in ZONE_ORDER else None
    if prev and ZONE_ORDER[raw] < ZONE_ORDER[prev]:
        # leaving a worse zone needs the stricter exit threshold (canon 3.3)
        edge = z["red"] if prev == "red" else z["yellow"]
        need = edge + margin if up else edge - margin
        if worse(v, need):
            return prev
    return raw


def history(ch):
    p = os.path.join(ch, HISTORY)
    if not os.path.exists(p):
        return []
    return [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()]


def path(goal, s, hist, now):
    """Speed, the speed still needed, the value at the deadline if nothing changes."""
    # a value counts for the speed only when all its videos were read at one moment (within a day)
    pts = sorted({(h["basis"], h["value"]) for h in hist if h["goal"] == goal["id"] and h.get("value") is not None and h.get("basis") and (h.get("spread_days") or 0) < 1})
    out = {"points": len(pts)}
    left = None
    deadline = parse_time(goal.get("deadline"))
    t = goal.get("target")
    if s.get("status") == "measured" and deadline and isinstance(t, (int, float)):
        basis = parse_time(s["basis"]) or now
        left = (deadline - basis).total_seconds() / 86400.0
        out["days_left"] = round(left, 1)
        if left > 0:
            out["speed_needed_per_day"] = round((t - s["value"]) / left, 3)
    if len(pts) < 2:
        out["speed"] = "not measured"
        out["why"] = "the speed needs two values at different times, each with all its videos read at one moment"
        return out
    (t1, v1), (t2, v2) = pts[-2], pts[-1]
    d = (parse_time(t2) - parse_time(t1)).total_seconds() / 86400.0
    if d <= 0:
        out["speed"] = "not measured"
        return out
    speed = (v2 - v1) / d
    out["speed_per_day"] = round(speed, 3)
    if len(pts) >= 3:
        (t0, v0) = pts[-3]
        d0 = (parse_time(t1) - parse_time(t0)).total_seconds() / 86400.0
        if d0 > 0:
            out["acceleration_per_day2"] = round((speed - (v1 - v0) / d0) / ((d + d0) / 2.0), 4)
    if left and left > 0:
        at_deadline = s["value"] + speed * left
        out["at_deadline_if_nothing_changes"] = round(at_deadline, 2)
        tol = float(goal.get("tolerance_pct", 0)) / 100.0
        up = goal.get("direction", "up") == "up"
        out["within_tolerance"] = at_deadline >= t * (1 - tol) if up else at_deadline <= t * (1 + tol)
        out["on_track"] = speed >= out.get("speed_needed_per_day", 0) if up else speed <= out.get("speed_needed_per_day", 0)
    return out


def queue_red(ch, goal_id, now):
    p = os.path.join(ch, "schedule.json")
    sched = common.read_json(p, {}) or {}
    q = sched.setdefault("queue", [])
    if any(e.get("event") == "E_RED" and e.get("goal") == goal_id for e in q):
        return False
    q.append({"event": "E_RED", "goal": goal_id, "due": now.isoformat(timespec="seconds"), "why": "goal %s entered the red zone (control.py, step FB6)" % goal_id})
    common.write_json(p, sched)
    return True


# ---------------------------------------------------------------- step FB6

def update_state(channel=None, now=None, write=True):
    ch = common.channel_dir(channel)
    now = now or common.now()
    st = common.read_json(os.path.join(ch, "state.json"), {}) or {}
    rows, reg = readings(ch), registry(ch)
    hist = history(ch)
    prev_zones = st.get("zones") or {}
    S, E, Z, P, new_hist, red = [], [], {}, [], [], []
    for g in sorted(st.get("goals") or [], key=lambda x: x.get("rank", 99)):
        if g.get("measure") and not any(h["goal"] == g["id"] for h in hist):
            # first run for this goal: rebuild its past values from the stored readings, one per reading time
            for t in sorted({r["time_read"] for r in rows})[:-1]:
                past = measure_goal(g, [r for r in rows if r["time_read"] <= t], reg, parse_time(t))
                if past.get("status") == "measured" and past.get("basis") == t and not any(h["goal"] == g["id"] and h["basis"] == t for h in new_hist):
                    new_hist.append({"time": now.isoformat(timespec="seconds"), "goal": g["id"], "value": past["value"], "basis": t, "spread_days": past.get("spread_days"), "rebuilt": True})
        s = measure_goal(g, rows, reg, now)
        s["goal"] = g["id"]
        S.append(s)
        e = dict(error(g, s), goal=g["id"])
        E.append(e)
        z = zone(g, s, prev_zones.get(g["id"]))
        Z[g["id"]] = z
        if s.get("status") == "measured" and s.get("basis") and not any(h["goal"] == g["id"] and h.get("basis") == s["basis"] for h in hist):
            new_hist.append({"time": now.isoformat(timespec="seconds"), "goal": g["id"], "value": s["value"], "basis": s["basis"], "spread_days": s.get("spread_days")})
        P.append(dict(path(g, s, hist + new_hist, now), goal=g["id"]))
        if z == "red" and prev_zones.get(g["id"]) != "red":
            red.append(g["id"])
    res = {"time": now.isoformat(timespec="seconds"), "state": S, "error": E, "zones": Z, "path": P, "entered_red": red}
    if write:
        st.update(state=S, error=E, zones=Z, path=P, control_run=res["time"])
        common.write_json(os.path.join(ch, "state.json"), st)
        if new_hist:
            with open(os.path.join(ch, HISTORY), "a", encoding="utf-8") as f:
                for h in new_hist:
                    f.write(json.dumps(h, ensure_ascii=False) + "\n")
        for gid in red:
            queue_red(ch, gid, now)
        journal.append("RESULT", "Control (FB6): " + summary(res), channel=ch)
    return res


def summary(res):
    if not res["state"]:
        return "no goals yet: the control passport is not approved, so there is nothing to measure against."
    parts = []
    for s, e, p in zip(res["state"], res["error"], res["path"]):
        gid = s["goal"]
        if s.get("status") != "measured":
            parts.append("%s not measured (%s)" % (gid, s.get("why", "")))
            continue
        txt = "%s %s %s" % (gid, s["value"], s.get("unit", ""))
        if e.get("status") == "measured":
            txt += ", %s%% of the goal" % e["achieved_pct"]
            if e.get("verdict"):
                txt += " (%s on the 95%% range)" % e["verdict"]
        if "at_deadline_if_nothing_changes" in p:
            txt += ", %s at the deadline if nothing changes" % p["at_deadline_if_nothing_changes"]
        elif "speed_needed_per_day" in p:
            txt += ", needs %s a day; speed not measured yet" % p["speed_needed_per_day"]
        txt += ", zone %s" % res["zones"][gid]
        parts.append(txt.strip())
    if res["entered_red"]:
        parts.append("entered red: %s (red protocol queued)" % ", ".join(res["entered_red"]))
    return "; ".join(parts) + "."


# ---------------------------------------------------------------- step FB9

def _ranges(fc):
    out = {}
    for k, v in (fc.get("forecast") or {}).items():
        if isinstance(v, list) and len(v) == 2 and all(isinstance(x, (int, float)) for x in v):
            out[k] = {"range": v, "at_days": None}
        elif isinstance(v, dict) and isinstance(v.get("range"), list):
            out[k] = {"range": v["range"], "at_days": v.get("at_days")}
    return out


def check_forecasts(channel=None, now=None, write=True):
    ch = common.channel_dir(channel)
    now = now or common.now()
    p = os.path.join(ch, "forecasts.jsonl")
    lines = [json.loads(l) for l in open(p, encoding="utf-8") if l.strip()] if os.path.exists(p) else []
    rows, reg = readings(ch), registry(ch)
    done = {(l.get("video_id"), l.get("forecast_written"), json.dumps(l.get("basis"), sort_keys=True)) for l in lines if l.get("type") == "fact"}
    facts = []
    for fc in lines:
        if fc.get("type") == "fact":
            continue
        vid = fc.get("video_id")
        pub = published(reg, vid) if vid else None
        if not pub:
            continue
        results, not_measured, basis = {}, {}, {}
        for metric, spec in _ranges(fc).items():
            cand = [r for r in rows if r["video_id"] == vid and r["metric"] == metric and r.get("period", "").startswith("since published")]
            if spec["at_days"]:
                lo_d, hi_d = spec["at_days"] * 0.75, spec["at_days"] * 1.5
                cand = [r for r in cand if lo_d <= ((parse_time(r["time_read"]) - pub).total_seconds() / 86400.0) <= hi_d]
            if not cand:
                not_measured[metric] = "no reading of %s%s" % (metric, " near day %s" % spec["at_days"] if spec["at_days"] else "")
                continue
            r = max(cand, key=lambda x: x["time_read"])
            lo, hi = spec["range"]
            mid = (lo + hi) / 2.0
            results[metric] = {"range": [lo, hi], "fact": r["value"], "reading_time": r["time_read"],
                               "error": round(r["value"] - mid, 3), "in_range": lo <= r["value"] <= hi}
            basis[metric] = r["time_read"]
        if not results:
            continue
        key = (vid, fc.get("written"), json.dumps(basis, sort_keys=True))
        if key in done:
            continue
        fact = {"type": "fact", "video": fc.get("video"), "video_id": vid, "forecast_written": fc.get("written"),
                "written_before_publishing": bool(fc.get("written") and parse_time(fc["written"]) and parse_time(fc["written"]) < pub),
                "checked": now.isoformat(timespec="seconds"), "basis": basis, "results": results, "not_measured": not_measured}
        facts.append(fact)
        done.add(key)
    if write and facts:
        with open(p, "a", encoding="utf-8") as f:
            for x in facts:
                f.write(json.dumps(x, ensure_ascii=False) + "\n")
        for x in facts:
            d = os.path.join(ch, "videos", x["video_id"])
            os.makedirs(d, exist_ok=True)
            common.write_json(os.path.join(d, "forecast-check-%s.json" % now.strftime("%Y%m%dT%H%M")), x)
        _hits(ch)
        for x in facts:
            r = x["results"]
            journal.append("RESULT", "Forecast against fact (FB9) for %s: %s." % (x["video_id"], "; ".join(
                "%s %s against %s to %s, %s" % (k, v["fact"], v["range"][0], v["range"][1], "in the range" if v["in_range"] else "outside the range") for k, v in r.items())), channel=ch)
    return facts


def _hits(ch):
    """Share of forecast ranges the facts hit, newest fact per video and metric (system indicator, SC3)."""
    p = os.path.join(ch, "forecasts.jsonl")
    latest = {}
    for l in open(p, encoding="utf-8"):
        if not l.strip():
            continue
        x = json.loads(l)
        if x.get("type") != "fact":
            continue
        for k, v in x["results"].items():
            latest[(x["video_id"], k)] = v["in_range"]
    sp = os.path.join(ch, "system.json")
    system = common.read_json(sp, {}) or {}
    ind = system.setdefault("indicators", {})
    ind["forecast_ranges_compared"] = len(latest)
    ind["forecast_ranges_hit"] = sum(1 for v in latest.values() if v)
    common.write_json(sp, system)


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "run"
    out = {}
    if cmd in ("state", "run"):
        r = update_state()
        out["state"] = summary(r)
        out["entered_red"] = r["entered_red"]
    if cmd in ("forecasts", "run"):
        out["facts"] = check_forecasts()
    if not out:
        print(__doc__)
        sys.exit(2)
    print(json.dumps(out, ensure_ascii=False, indent=2))
