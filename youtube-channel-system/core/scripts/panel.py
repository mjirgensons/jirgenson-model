"""Control panel and help: the owner's text interface (step AN4).

  python panel.py          the control panel: is the system in order, how ready the control function is,
                           every goal (now, target, error, zone, path), where the videos stop, the skill level,
                           what waits for the owner, what comes next in the calendar, the last entries
  python panel.py help     what the owner can write, what the system does by itself, what is built but not yet tried on a real channel
  python panel.py questions   only what waits for the owner
  python panel.py all DIR     every channel folder in DIR side by side (an agency with several channels)

Everything is read from the channel folder; nothing is computed from memory and nothing is changed.
The model shows the output in the owner's language and keeps every number as it is.
"""
import os
import sys

import common
import journal
import readiness

COMMANDS = [
    ("start", "set the system up for your channel (the first time)"),
    ("panel", "this control panel: goals, state, zones, what waits for you"),
    ("help", "this list"),
    ("questions", "only what the system waits for from you"),
    ("results", "read the newest numbers and compare them with the forecast"),
    ("new script", "a new video: topic, the brief for whoever writes, the script, the forecast before publishing"),
    ("produce", "make an approved video step by step: only the parts your profile gives to the system"),
    ("review", "change the rules of the craft, only after enough measured videos"),
    ("learn a skill", "learn a missing skill from your niche's best videos; shown to you before it is used"),
    ("learn", "check the skills against their sources"),
    ("profile", "what the system does for you, formats, tools, hours a week, content rules"),
    ("publish", "the checked package of a finished video; the system uploads only if your profile gives it publishing, after your yes, as private first"),
    ("self-test", "check the whole system again on a throw-away folder"),
    ("permissions", "what the system may do, and change it"),
    ("finish or maintain", "end the work on a goal, or keep the result with less work"),
    ("stop / resume", "stop everything at once / go on"),
    ("any question", "about your channel, answered from your data and the model"),
]

BY_ITSELF = [
    "before every command: checks itself and stops if its files were changed or the model is not loaded",
    "after each reading: state, error, zones and the path to every deadline (control.py)",
    "a weekly control report and a weekly control test with planted errors",
    "a red zone: says it at once and proposes one action on the red goal",
    "a forecast before every video it writes, and the fact against it after 48 hours, 7, 14 and 28 days",
]

NOT_YET_TRIED = [
    "reading through the YouTube API: tested with a sample answer of the API, not yet on a real channel",
    "publishing (optional, off unless your profile switches it on): the package and its check are tested; the upload through the browser is not yet tried on a real channel",
    "runs on a schedule while your computer is off: the check of what it needs is tested; a real scheduled run is not yet tried",
    "YouTube Studio in another language: numbers in that language are tested; card names are learned on your first reading",
    "the Studio table export in another language: you name the columns once",
]


def _goal_lines(state):
    goals = {g.get("id"): g for g in state.get("goals") or []}
    S = {x.get("goal"): x for x in state.get("state") or [] if isinstance(x, dict)}
    E = {x.get("goal"): x for x in state.get("error") or [] if isinstance(x, dict)}
    P = {x.get("goal"): x for x in state.get("path") or [] if isinstance(x, dict)}
    Z = state.get("zones") or {}
    out = []
    for gid, g in sorted(goals.items(), key=lambda kv: kv[1].get("rank", 99)):
        s, e, p = S.get(gid, {}), E.get(gid, {}), P.get(gid, {})
        unit = s.get("unit") or (g.get("measure") or {}).get("unit", "")
        now = ("%s %s" % (s["value"], unit)).strip() if s.get("status") == "measured" else "not measured"
        tgt = g.get("target")
        line = "  %s (rank %s) %s: now %s; target %s%s" % (gid, g.get("rank", "?"), g.get("parameter", ""), now, tgt,
                                                       (" by " + g["deadline"]) if g.get("deadline") else ", no deadline")
        if e.get("status") == "measured":
            line += "; reached %s%%" % e.get("achieved_pct")
            if e.get("verdict"):
                line += " (%s)" % e["verdict"]
        line += "; zone %s" % Z.get(gid, "not set")
        if p.get("speed_needed_per_day") is not None:
            line += "; needs %s %s a day for %s days" % (p["speed_needed_per_day"], unit, p.get("days_left"))
        if p.get("speed") == "not measured":
            line += "; speed not measured"
        elif p.get("speed") is not None:
            line += "; speed %s a day" % p["speed"]
        out.append(line)
    return out or ["  no goals yet: they are set with you in the setting up"]


def questions(ch, res=None):
    res = res or readiness.readiness(ch, write=False)
    sched = common.read_json(os.path.join(ch, "schedule.json"), {}) or {}
    out = []
    for w in sched.get("waiting_owner") or []:
        out.append("  %s (asked %s, step %s)" % (w.get("question"), (w.get("asked") or "")[:10], w.get("step")))
    for x in res["parts"]:
        if x["whose"] == "owner" and x["status"] in ("empty", "partly") and x.get("ask"):
            out.append("  %s" % x["ask"])
    return out or ["  nothing waits for you"]


def panel(channel=None):
    ch = common.channel_dir(channel)
    chj = common.read_json(os.path.join(ch, "channel.json"), {}) or {}
    sysj = common.read_json(os.path.join(ch, "system.json"), {}) or {}
    state = common.read_json(os.path.join(ch, "state.json"), {}) or {}
    sched = common.read_json(os.path.join(ch, "schedule.json"), {}) or {}
    res = readiness.readiness(ch, write=False)
    ok, n = journal.verify(ch)[:2] if os.path.exists(os.path.join(ch, "journal.jsonl")) else (True, 0)
    ct = sysj.get("control_test") or {}
    L = ["CONTROL PANEL: %s (%s)" % (chj.get("channel_name", "channel"), common.now_iso()[:16].replace("T", " ")), ""]
    L.append("System: %s; control test %s; journal %s entries, %s" % (
        "in working order" if sysj.get("zone", "ok") == "ok" else "RED, repair first",
        ("%s, %s of %s caught" % ((ct.get("time") or "")[:10], ct.get("caught"), ct.get("planted"))) if ct else "not run yet",
        n, "chain intact" if ok else "CHAIN BROKEN"))
    L.append(readiness.line(res) + (" Control can start." if res["can_start"] else " Control cannot start yet."))
    L += ["", "Goals:"] + _goal_lines(state)
    from_gates = readiness.first_gate(state)
    L += ["", "Where the videos stop: %s" % (("gate %d (first not passed for the channel)" % from_gates) if from_gates else "not measured yet")]
    lv = [readiness.skill_level(ch, "gate%d" % i)["level"] for i in range(1, 7)]
    L.append("Skill by gate 1 to 6: " + ", ".join(lv))
    roles = chj.get("roles") or {}
    L.append("Who writes: %s; who makes the videos: %s" % (roles.get("script", "not chosen"), roles.get("production", "not chosen")))
    L += ["", "Waits for you:"] + questions(ch, res)
    q = sorted(sched.get("queue") or [], key=lambda e: e.get("due") or e.get("at") or "")
    L += ["", "Next in the calendar:"] + (["  %s %s %s" % ((e.get("due") or e.get("at") or "")[:10], e.get("event"), e.get("why", "")) for e in q[:5]] or ["  nothing planned"])
    last = journal.entries(ch)[-3:] if n else []
    L += ["", "Last entries:"] + (["  %s %s %s" % (e.get("n"), e.get("type"), (e.get("text") or "")[:110]) for e in last] or ["  none"])
    L += ["", "Write \"help\" for what you can ask."]
    return "\n".join(L)


def help_text():
    w = max(len(c) for c, _ in COMMANDS)
    L = ["WHAT YOU CAN WRITE (in your own words, in any language)"]
    L += ["  %s  %s" % (c.ljust(w), d) for c, d in COMMANDS]
    L += ["", "WHAT THE SYSTEM DOES BY ITSELF"] + ["  " + x for x in BY_ITSELF]
    L += ["", "BUILT, NOT YET TRIED ON A REAL CHANNEL"] + ["  " + x for x in NOT_YET_TRIED]
    L += ["", "Nothing is published, deleted or changed on YouTube without your yes. It never asks for a password or a key."]
    return "\n".join(L)


def overview(root):
    """Several channel folders side by side (an agency): readiness, goals in red, what waits for the owner."""
    L = ["CHANNELS in %s" % root, ""]
    for name in sorted(os.listdir(root)):
        ch = os.path.join(root, name)
        if not os.path.exists(os.path.join(ch, "channel.json")):
            continue
        chj = common.read_json(os.path.join(ch, "channel.json"), {}) or {}
        st = common.read_json(os.path.join(ch, "state.json"), {}) or {}
        res = readiness.readiness(ch, write=False)
        red = [g for g, z in (st.get("zones") or {}).items() if z == "red"]
        waits = len([q for q in questions(ch, res) if q.strip() != "nothing waits for you"])
        L.append("  %-28s readiness %3d%%  red: %-10s waits for the client: %d  approver: %s" % (
            chj.get("channel_name", name)[:28], res["percent"], ",".join(red) or "none", waits,
            (chj.get("roles") or {}).get("approver") or "the owner"))
    return "\n".join(L)


if __name__ == "__main__":
    arg = sys.argv[1] if len(sys.argv) > 1 else "panel"
    if arg == "all":
        print(overview(sys.argv[2] if len(sys.argv) > 2 else os.path.dirname(common.channel_dir())))
    elif arg == "help":
        print(help_text())
    elif arg == "questions":
        print("\n".join(["Waits for you:"] + questions(common.channel_dir())))
    else:
        print(panel())
