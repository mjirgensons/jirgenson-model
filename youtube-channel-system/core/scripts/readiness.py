"""Readiness of the control function (steps EC21 and EC21a; LN1 for the skill level).

How much of the control function is in place for this channel, read from the channel files, by the canon's
completeness test (§13: goals, state, error, levers, concept, structures, forecast with factors, scheme, mode),
with the start before it (permissions, access) and the approved passport after it.

Each part is filled, partly filled or empty. Partly counts half. The percent counts parts, not their quality:
it says how far the setting up has come, not whether the goals are good. For every part that is not filled
it says whose it is: the owner's (only the owner can set it: goals, order, zones, who writes) or the system's
(the system can fill it from the data), and the next question or action.

Until the passport is approved, every question to the owner starts with the readiness line (JAUTAJUMU_NOTEIKUMI),
so the owner always sees where in the setting up they are.

Skill level of an area of work (LN1): the best evidence grade of the rules in rules.md and the norms in
niche/norms.md written for that area (canon A4.4): A, B, C norm, C test or none. A rule line:
    - [C norm] (gate 3) The first sentence names a concrete thing from the title within 5 seconds.

  python readiness.py                 print the readiness and the next question; write it to system.json
  python readiness.py skills [area]   skill level for gate1 .. gate6 (or one area)
"""
import csv
import json
import os
import re
import sys

import channel_profile
import common

TERMS_VERSION = "2026-11-28"    # keep equal to init_channel.TERMS_VERSION; a new version asks again
GRADES = ["none", "C test", "C norm", "B", "A"]          # weakest to strongest
RULE_LINE = re.compile(r"^\s*-\s*\[(A|B|C norm|C test)\]\s*(?:\((gate\s*[1-6]|[a-z_ ]+)\))?\s*(.*)$", re.I)
SECTION = re.compile(r"\((?:EC|IV)(\d+)[a-z]?\)")
ROLE_CHOICES = ["owner", "owner's agent", "system", "writer session", "nobody"]

LEVEL_MEANS = {
    "none": "no rule for this area: the system can say where and which lever, not how; a forecast here is a marked assumption with a wide range",
    "C test": "only advice from others: used as a test (at most 3 in a script); the range is wide",
    "C norm": "a borrowed norm measured on the niche's outlier videos: the range is wide and marked as borrowed",
    "B": "seen once in this channel's own curves: the range is narrower; checked again in the next cohort",
    "A": "proven here in at least 2 videos: the rule is mandatory and the range is the narrowest",
}

CATEGORIES = [
    ("start", "Start"), ("1", "Goal vector"), ("2", "State vector"), ("3", "Error vector"), ("4", "Levers"),
    ("5", "Concept"), ("6", "Structures"), ("7", "Forecast with factors"), ("8", "Scheme"), ("9", "Mode"),
    ("passport", "Passport"),
]


# ---------------------------------------------------------------- reading the channel files
def _text(path):
    if not os.path.exists(path):
        return ""
    with open(path, encoding="utf-8") as f:
        return f.read()


def passport_sections(ch):
    """{step number: has content} from passport.md and passport-draft.md; a section header carries its
    step code, e.g. '## Levers and conditions (EC16)'. Language independent."""
    found = {}
    for name in ("passport.md", "passport-draft.md"):
        cur = None
        for line in _text(os.path.join(ch, name)).splitlines():
            if line.startswith("#"):
                m = SECTION.search(line)
                cur = m.group(1) if m else None
                if cur and cur not in found:
                    found[cur] = False
                continue
            if cur and line.strip():
                found[cur] = True
    return found


def readings_rows(ch):
    p = os.path.join(ch, "readings.csv")
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def registry(ch):
    p = os.path.join(ch, "videos", "registry.csv")
    if not os.path.exists(p):
        return []
    with open(p, encoding="utf-8") as f:
        return list(csv.DictReader(f))


def rules(ch):
    """Every rule or norm line: {grade, area, text, file}."""
    out = []
    for name in ("rules.md", os.path.join("niche", "norms.md")):
        for line in _text(os.path.join(ch, name)).splitlines():
            m = RULE_LINE.match(line)
            if not m:
                continue
            area = (m.group(2) or "general").lower().replace(" ", "")
            grade = {"a": "A", "b": "B", "c norm": "C norm", "c test": "C test"}[m.group(1).lower()]
            out.append({"grade": grade, "area": area, "text": m.group(3).strip(), "file": name})
    return out


def skill_level(ch, area):
    """Best grade for one area (gate1 .. gate6 or a production zone)."""
    area = area.lower().replace(" ", "")
    found = [r for r in rules(ch) if r["area"] == area]
    counts = {g: sum(1 for r in found if r["grade"] == g) for g in GRADES[1:]}
    level = "none"
    for g in GRADES[1:]:
        if counts[g]:
            level = g
    return {"area": area, "level": level, "counts": counts, "means": LEVEL_MEANS[level]}


def first_gate(state):
    """The channel's first gate not passed, from gates_channel (videos stopping at each gate)."""
    g = state.get("gates_channel")
    if not isinstance(g, dict):
        return None
    counts = {k: v for k, v in g.items() if str(k).isdigit() and v}
    if not counts:
        return None
    return int(sorted(counts, key=lambda k: (-counts[k], int(k)))[0])


# ---------------------------------------------------------------- the parts
def _goal_problems(goal):
    why = []
    t = goal.get("target")
    if isinstance(t, list):
        why.append("%d targets in one goal" % len(t))
    elif not isinstance(t, (int, float)):
        why.append("no target number")
    if not goal.get("deadline"):
        why.append("no deadline")
    return why


def parts(ch):
    chj = common.read_json(os.path.join(ch, "channel.json"), {}) or {}
    perm = common.read_json(os.path.join(ch, "permissions.json"), {}) or {}
    state = common.read_json(os.path.join(ch, "state.json"), {}) or {}
    sched = common.read_json(os.path.join(ch, "schedule.json"), {}) or {}
    goals = state.get("goals") or []
    sec = passport_sections(ch)
    approved = (chj.get("passport_version") or 0) >= 1
    rows = readings_rows(ch)
    roles = chj.get("roles") or {}
    P = []

    def add(pid, cat, whose, what, status, detail, ask):
        P.append({"id": pid, "category": cat, "whose": whose, "what": what, "status": status,
                  "detail": detail, "ask": ask})

    def by_count(ok, total):
        return "filled" if total and ok == total else ("partly" if ok else "empty")

    def section(n):
        return "filled" if sec.get(n) else "empty"

    # start
    terms = chj.get("terms") or {}
    add("terms", "start", "owner", "your agreement to the terms and disclaimer (DISCLAIMER.md)",
        "filled" if terms.get("accepted") and terms.get("version") == TERMS_VERSION else "empty",
        ("accepted %s (version %s)" % (terms.get("accepted"), terms.get("version"))) if terms.get("accepted") else "not yet",
        "Before we start: the kit is provided as is, without warranty; it promises no views, subscribers or income; it is not financial, legal, medical or business advice; you decide and approve everything, and you are responsible for your channel and for following YouTube's terms. The full text is in DISCLAIMER.md. Do you agree?")
    r, a = perm.get("read_channel"), perm.get("analyze")
    add("permissions", "start", "owner", "permission to read and analyse the channel",
        "filled" if r and a else ("partly" if r or a else "empty"),
        "read %s, analyse %s" % ("yes" if r else "no", "yes" if a else "no"),
        "May I read your channel's statistics and analyse them? Reading changes nothing; nothing is ever published or changed without your yes for that exact thing.")
    path = perm.get("access_path") or "not chosen"
    add("access", "start", "owner", "a working way to read the data",
        "filled" if perm.get("access_ok") else ("partly" if path != "not chosen" else "empty"),
        "path: %s, works: %s" % (path, "yes" if perm.get("access_ok") else "no"),
        "How should I read your data: through your browser (nothing to install) or the API?")

    # 1 goal vector
    by_owner = [g for g in goals if g.get("set_by") == "owner"]
    add("goals", "1", "owner", "goals the owner set",
        "filled" if by_owner and len(by_owner) == len(goals) else ("partly" if goals else "empty"),
        "%d goals, %d set by you, %d are system proposals" % (len(goals), len(by_owner), len(goals) - len(by_owner)),
        ("Do you confirm, change or drop the goals the system proposed: %s?" % ", ".join(
            g.get("id", "?") for g in goals if g.get("set_by") != "owner")) if goals
        else "What result do you want from the channel, by which date? One number is enough to start.")
    bad = {g.get("id", "?"): _goal_problems(g) for g in goals}
    bad = {k: v for k, v in bad.items() if v}
    add("goal_fields", "1", "owner", "every goal has one number and a deadline (otherwise it is a wish, §1.5)",
        by_count(len(goals) - len(bad), len(goals)) if goals else "empty",
        "; ".join("%s: %s" % (k, ", ".join(v)) for k, v in sorted(bad.items())) or ("all goals complete" if goals else "no goals"),
        "Which single number and which date for: %s?" % ", ".join(sorted(bad)) if bad else "")
    ranked = goals and all(isinstance(g.get("rank"), int) for g in goals)
    add("order", "1", "owner", "the order of giving up, confirmed by the owner (§1.2)",
        "filled" if ranked and approved else ("partly" if ranked else "empty"),
        "ranks %s, passport %s" % ("set" if ranked else "not set", "approved" if approved else "not approved"),
        "If you had to drop goals one by one, which would you drop first, and which keep to the last?")
    cons = state.get("constraints") or []
    add("constraints", "1", "owner", "what the channel will never do (constraints, §1.10)",
        "filled" if cons else "empty", "%d constraints" % len(cons),
        "What will this channel never do, even if it would be faster?")

    # 2 state vector
    sourced = [x for x in rows if (x.get("source") or "").strip()]
    add("readings", "2", "system", "the state read from the data, every number with its source",
        by_count(len(sourced), len(rows)) if rows else "empty", "%d readings, %d with a source" % (len(rows), len(sourced)),
        "read the channel's videos and statistics (EC2 to EC6)")
    measurable = [g for g in goals if g.get("measure")]
    add("measurable", "2", "system", "every goal can be computed by the script (control.py)",
        by_count(len(measurable), len(goals)) if goals else "empty",
        "%d of %d goals have a measurement definition" % (len(measurable), len(goals)),
        "write the measurement definition of each goal from the passport")
    gc = state.get("gates_channel")
    add("gates", "2", "system", "how far the channel's videos get through the six gates",
        "filled" if isinstance(gc, dict) and gc else "empty",
        "first gate not passed: %s" % (first_gate(state) or "not measured"),
        "gate diagnosis of the videos (EC7a)")

    # 3 error vector
    zoned = [g for g in goals if isinstance(g.get("zones"), dict) and "red" in g["zones"]]
    add("zones", "3", "owner", "zone boundaries for every goal, confirmed by the owner (§3.2)",
        by_count(len(zoned), len(goals)) if goals else "empty",
        "%d of %d goals have zones" % (len(zoned), len(goals)),
        "Below which value is a goal in danger (red), and below which only worse than normal (yellow)?")
    add("control_run", "3", "system", "error and zones computed by the script",
        "filled" if state.get("control_run") else "empty",
        "last run %s" % (state.get("control_run") if isinstance(state.get("control_run"), str)
                         else (state.get("control_run") or {}).get("time", "never")),
        "run core/scripts/control.py state")

    # 4 levers
    add("levers", "4", "system", "levers and conditions listed (EC16)", section("16"),
        "passport section 16 %s" % ("has content" if sec.get("16") else "missing"), "list the levers and the conditions (EC16)")
    fg = first_gate(state)
    if fg:
        sk = skill_level(ch, "gate%d" % fg)
        st = "filled" if GRADES.index(sk["level"]) >= GRADES.index("C norm") else ("partly" if sk["level"] == "C test" else "empty")
        det = "gate %d (first not passed): %s" % (fg, sk["level"])
    else:
        allr = rules(ch)
        st = "partly" if allr else "empty"
        det = "%d rules; first gate not passed not measured yet" % len(allr)
    add("skill", "4", "system", "craft rules for the first gate not passed (otherwise the system can say where, not how)",
        st, det, "learn the missing skill from measured sources, with the owner's yes (LN)")

    # 5 concept
    add("plans", "5", "system", "a plan for each goal (EC20)", section("20"),
        "passport section 20 %s" % ("has content" if sec.get("20") else "missing"), "draw up the plans (EC20)")
    add("forecasts", "5", "system", "two forecasts: if nothing changes, if the plan works (EC19)", section("19"),
        "passport section 19 %s" % ("has content" if sec.get("19") else "missing"), "write the two forecasts (EC19)")

    # 6 structures
    w, p = roles.get("script", "not chosen"), roles.get("production", "not chosen")
    nchosen = (w in ROLE_CHOICES) + (p in ROLE_CHOICES)
    add("roles", "6", "owner", "who writes the scripts and who makes the videos (EC20a)",
        "filled" if nchosen == 2 else ("partly" if nchosen else "empty"),
        "script: %s, production: %s" % (w, p),
        "Who writes your scripts: you, your own agent or tool, me (I check my skill first), or nobody and you want only the brief and advice? And who makes the video?")
    prof = channel_profile.get(ch)
    pp = channel_profile.problems(prof)
    any_set = bool(prof.get("does") or prof.get("formats") or prof.get("hours_per_week"))
    add("profile", "6", "owner", "the production profile: what the system does, formats, tools and budget, hours a week, content rules (EC20a)",
        "filled" if not pp else ("partly" if any_set else "empty"), "; ".join(pp) or "complete",
        "What should the system do for you (analysis, brief, script, thumbnail and title, voice, pictures, montage, publishing)? Which formats (long, Shorts, recorded, animation)? Free tools only or paid? How many hours a week? Is it about money, health or for children?")
    add("schedule", "6", "system", "readings and reviews in the calendar (EC23)",
        "filled" if sched.get("queue") else "empty", "%d planned events" % len(sched.get("queue") or []),
        "plan the readings and reviews (EC23)")

    # 7 forecast with factors
    add("factors", "7", "system", "environment factors (EC17)", section("17"),
        "passport section 17 %s" % ("has content" if sec.get("17") else "missing"), "list the factors (EC17)")
    add("offsets", "7", "system", "the three offsets checked (EC18)", section("18"),
        "passport section 18 %s" % ("has content" if sec.get("18") else "missing"), "check the three offsets (EC18)")

    # 8 scheme: a forecast before every video made in the system
    made = [v for v in registry(ch)
            if (v.get("status") or "").lower().startswith(("approved", "produced", "published"))
            and "outside the system" not in ((v.get("rules_version") or "") + (v.get("forecast_written") or "")).lower()]
    fc = [v for v in made if (v.get("forecast_written") or "").lower().startswith("yes")]
    add("scheme", "8", "system", "a forecast written before every video made in the system (§8, level 3)",
        by_count(len(fc), len(made)) if made else "n/a",
        "%d of %d videos made in the system had a forecast first" % (len(fc), len(made)) if made else "no video made in the system yet",
        "write the forecast before the next video (VC9, VC12)")

    # 9 mode
    mode_ok = chj.get("mode") in ("steady", "maneuver") and sec.get("20")
    add("mode", "9", "system", "the mode: steady or maneuver (decided with the concept)",
        "filled" if mode_ok else "empty", "mode %s" % chj.get("mode", "not set"), "decide the mode with the concept (EC20)")

    # passport
    add("passport", "passport", "owner", "the control passport approved by the owner (EC22)",
        "filled" if approved else "empty", "version %s" % (chj.get("passport_version") or 0),
        "Do you approve the control passport and the first actions?")
    return P


# ---------------------------------------------------------------- the result
def readiness(channel=None, write=True):
    ch = common.channel_dir(channel)
    P = parts(ch)
    counted = [x for x in P if x["status"] != "n/a"]
    score = sum(1.0 if x["status"] == "filled" else 0.5 if x["status"] == "partly" else 0.0 for x in counted)
    pct = int(round(100.0 * score / len(counted))) if counted else 0
    empty_cats = [name for cid, name in CATEGORIES
                  if cid not in ("start", "passport")
                  and not any(x["category"] == cid and x["status"] in ("filled", "partly", "n/a") for x in P)]
    passport_ok = any(x["id"] == "passport" and x["status"] == "filled" for x in P)
    nxt_owner = next((x for x in P if x["whose"] == "owner" and x["status"] in ("empty", "partly")), None)
    nxt_system = next((x for x in P if x["whose"] == "system" and x["status"] in ("empty", "partly")), None)
    res = {
        "percent": pct, "time": common.now_iso(),
        "filled": sum(1 for x in counted if x["status"] == "filled"),
        "partly": sum(1 for x in counted if x["status"] == "partly"),
        "empty": sum(1 for x in counted if x["status"] == "empty"),
        "parts_counted": len(counted),
        "can_start": not empty_cats and passport_ok,
        "empty_categories": empty_cats,
        "next_owner": nxt_owner, "next_system": nxt_system, "parts": P,
    }
    if write:
        sp = os.path.join(ch, "system.json")
        sysj = common.read_json(sp, {}) or {}
        sysj["readiness"] = {"percent": pct, "time": res["time"], "can_start": res["can_start"],
                             "next_owner": nxt_owner["id"] if nxt_owner else None}
        common.write_json(sp, sysj)
    return res


def line(res):
    """The one line shown before every question until the passport is approved."""
    s = "Readiness of the control function: %d%% (%d of %d parts filled, %d partly)." % (
        res["percent"], res["filled"], res["parts_counted"], res["partly"])
    if res["next_owner"]:
        s += " Next from you: %s." % res["next_owner"]["what"]
    return s


def summary(res):
    mark = {"filled": "[x]", "partly": "[~]", "empty": "[ ]", "n/a": "[-]"}
    out = [line(res), ""]
    names = dict(CATEGORIES)
    for cid, _ in CATEGORIES:
        rows = [x for x in res["parts"] if x["category"] == cid]
        out.append(("%s. %s" % (cid, names[cid])) if cid.isdigit() else names[cid])
        for x in rows:
            out.append("  %s %s (%s): %s" % (mark[x["status"]], x["what"], x["whose"], x["detail"]))
    out.append("")
    out.append("Control can start: %s" % ("yes" if res["can_start"] else "no"))
    if res["empty_categories"]:
        out.append("Empty categories (§13): " + ", ".join(res["empty_categories"]))
    if res["next_owner"]:
        out.append("Next question to the owner: " + res["next_owner"]["ask"])
    if res["next_system"]:
        out.append("Next work of the system: " + res["next_system"]["ask"])
    return "\n".join(out)


def skills_summary(ch, areas):
    out = []
    for a in areas:
        sk = skill_level(ch, a)
        c = ", ".join("%s %d" % (g, n) for g, n in sk["counts"].items() if n) or "no rules"
        out.append("%s: %s (%s). %s" % (a, sk["level"], c, sk["means"]))
    return "\n".join(out)


if __name__ == "__main__":
    args = sys.argv[1:]
    if args and args[0] == "skills":
        areas = args[1:] or ["gate%d" % i for i in range(1, 7)]
        print(skills_summary(common.channel_dir(), areas))
    elif args and args[0] == "json":
        print(json.dumps(readiness(write=False), ensure_ascii=False, indent=2))
    else:
        print(summary(readiness()))
