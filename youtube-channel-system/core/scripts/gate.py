"""Command gate, the mechanical part (steps CF1 to CF5 and CF8).

Run before every command. It answers: is the canon complete, is the immutable layer unchanged, does the
channel folder exist, is the journal intact, is the anchor fresh, is the system itself red.
When "ok" is false the assistant replies with the one sentence in "say" and stops.

  python gate.py            prints JSON; exit 0 when work may continue, 2 when it must stop
"""
import json
import os
import re
import sys

import anchor
import common
import journal
import manifest

CANON = os.path.join("canon", "jirgenson_canon_youtube_v1.0_en.md")
SECTIONS = [str(i) for i in range(0, 18)]
LAST_ITEM = "17.11"
MIN_ITEMS = 91
STOP = "I cannot load the complete Jirgenson Model canon and system files, so I will not continue. Please reinstall the kit."


def canon_check(path):
    if not os.path.exists(path):
        return False, ["canon file is missing"]
    text = open(path, encoding="utf-8").read()
    secs = re.findall(r"^## (\d+)\. ", text, re.M)
    items = re.findall(r"^(\d+\.\d+) ", text, re.M)
    problems = []
    missing = [s for s in SECTIONS if s not in secs]
    if missing:
        problems.append("canon sections missing: " + ", ".join(missing))
    if len(items) < MIN_ITEMS:
        problems.append("canon has %d numbered items, expected at least %d" % (len(items), MIN_ITEMS))
    if LAST_ITEM not in items:
        problems.append("canon is cut short: item %s is missing" % LAST_ITEM)
    return (not problems), problems


def run(channel=None, core=None):
    core = core or common.core_dir()
    ch = common.channel_dir(channel)
    res = {"ok": True, "first_launch": False, "reasons": [], "actions": [], "system_red": False}
    ok, problems = canon_check(os.path.join(core, CANON))
    if not ok:
        res["ok"] = False
        res["reasons"] += problems
    ok, problems = manifest.verify(core)
    if not ok:
        res["ok"] = False
        res["reasons"] += problems
    if not res["ok"]:
        res["say"] = STOP
        return res
    if not os.path.exists(os.path.join(ch, "channel.json")):
        res["first_launch"] = True
        res["actions"].append("only the start process is allowed: no channel folder yet")
        return res
    ok, n, problems = journal.verify(ch)
    if not ok:
        res["ok"] = False
        res["reasons"] += problems
        res["say"] = "The control history of this channel is damaged, so I will not continue until it is repaired."
        return res
    ok, reasons = anchor.check(ch)
    if not ok:
        res["actions"].append("rebuild the anchor and reread the canon and the prompt in full: " + "; ".join(reasons))
    system = common.read_json(os.path.join(ch, "system.json"), {})
    if system.get("zone") == "red":
        res["system_red"] = True
        res["actions"].append("the system is red: only measure, report and repair; no rule or skill changes")
    return res


if __name__ == "__main__":
    r = run()
    print(json.dumps(r, ensure_ascii=False, indent=2))
    sys.exit(0 if r["ok"] else 2)
