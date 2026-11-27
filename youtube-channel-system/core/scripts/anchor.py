"""Anchor: a short summary of the control state, rebuilt from the files (steps CF4, CF5, SC4).

The conversation can be compacted or lost; the files cannot. The anchor is reread at the start of a
session, after a compaction and when it is older than the agreed age. If it disagrees with the
files, the context is treated as damaged (canon 15.4).

  python anchor.py build
  python anchor.py check
"""
import datetime
import os
import re
import sys

import common
import journal

FILE = "anchor.json"


def _rules_version(ch):
    p = os.path.join(ch, "rules.md")
    if not os.path.exists(p):
        return None
    first = open(p, encoding="utf-8").readline()
    m = re.search(r"\bR(\d+)\b", first)
    return "R" + m.group(1) if m else None


def current(channel=None):
    ch = common.channel_dir(channel)
    chan = common.read_json(os.path.join(ch, "channel.json"), {})
    system = common.read_json(os.path.join(ch, "system.json"), {})
    state = common.read_json(os.path.join(ch, "state.json"), {})
    sched = common.read_json(os.path.join(ch, "schedule.json"), {})
    perms = common.read_json(os.path.join(ch, "permissions.json"), {})
    thr = common.read_json(os.path.join(ch, "thresholds.json"), {})
    last = journal.last(ch)
    red = sorted(k for k, v in (state.get("zones") or {}).items() if v == "red")
    return {
        "canon": chan.get("canon"),
        "passport_version": chan.get("passport_version"),
        "mode": chan.get("mode"),
        "rules_version": _rules_version(ch),
        "thresholds_version": thr.get("version"),
        "system_zone": system.get("zone"),
        "learning_paused": system.get("learning_paused"),
        "red_parameters": red,
        "gates_channel": state.get("gates_channel"),
        "autonomy": perms.get("autonomy"),
        "access_path": perms.get("access_path"),
        "waiting_owner": len(sched.get("waiting_owner") or []),
        "active_process": sched.get("active_process"),
        "journal_last": last["n"] if last else 0,
        "journal_hash": last["hash"] if last else "",
    }


def build(channel=None):
    ch = common.channel_dir(channel)
    a = current(ch)
    a["built"] = common.now_iso()
    common.write_json(os.path.join(ch, FILE), a)
    return a


def check(channel=None, max_age_hours=None, at=None):
    ch = common.channel_dir(channel)
    a = common.read_json(os.path.join(ch, FILE))
    if a is None:
        return False, ["anchor is missing"]
    if max_age_hours is None:
        thr = common.read_json(os.path.join(ch, "thresholds.json"), {})
        max_age_hours = (thr.get("sample") or {}).get("anchor_max_age_hours", 6)
    reasons = []
    cur = current(ch)
    for k, v in cur.items():
        if a.get(k) != v:
            reasons.append("anchor disagrees with the files: %s" % k)
    built = datetime.datetime.fromisoformat(a["built"])
    age = ((at or common.now()) - built).total_seconds() / 3600.0
    if age > max_age_hours:
        reasons.append("anchor is older than %s hours" % max_age_hours)
    return (not reasons), reasons


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "check"
    if cmd == "build":
        a = build()
        print("anchor built: journal entry %s, passport version %s, rules %s" % (a["journal_last"], a["passport_version"], a["rules_version"]))
    else:
        ok, reasons = check()
        print("anchor ok" if ok else "\n".join(reasons))
        sys.exit(0 if ok else 2)
