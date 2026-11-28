"""Command gate, the mechanical part (steps CF1 to CF5 and CF8).

Run before every command. It answers: is the canon complete, is the immutable layer unchanged, does the
channel folder exist, is the journal intact, is the anchor fresh, is the system itself red.
When "ok" is false the assistant replies with the one sentence in "say" and stops.

  python gate.py            prints JSON; exit 0 when work may continue, 2 when it must stop
"""
import json
import os
import re
import subprocess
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


def _git(args, cwd, timeout=20):
    try:
        r = subprocess.run(["git"] + args, cwd=cwd, capture_output=True, text=True, encoding="utf-8", timeout=timeout)
        return r.returncode, r.stdout
    except (OSError, subprocess.TimeoutExpired) as e:
        return 1, str(e)


def shared_check(ch, fetch=True):
    """When the channel folder is shared through git (channel.json "shared_history"), compare this copy's
    journal with the shared one. Two sessions writing on different copies split the history (2026-11-26)."""
    cfg = (common.read_json(os.path.join(ch, "channel.json"), {}) or {}).get("shared_history")
    if not cfg:
        return {"state": "not shared"}
    remote, branch = cfg.get("remote", "origin"), cfg.get("branch", "main")
    code, top = _git(["rev-parse", "--show-toplevel"], ch)
    if code != 0:
        return {"state": "not compared", "why": "the channel folder is not in a git repository"}
    top = top.strip()
    out = {"branch_required": branch if cfg.get("require_branch") else None}
    code, cur = _git(["rev-parse", "--abbrev-ref", "HEAD"], top)
    out["branch"] = cur.strip()
    if fetch:
        code, msg = _git(["fetch", "-q", remote, branch], top)
        if code != 0:
            out.update(state="not compared", why="the shared copy could not be fetched: " + msg.strip()[:200])
            return out
    rel = os.path.relpath(journal.path(ch), top).replace(os.sep, "/")
    code, text = _git(["show", "%s/%s:%s" % (remote, branch, rel)], top)
    theirs = [json.loads(l) for l in text.splitlines() if l.strip()] if code == 0 else []
    state, k = journal.compare(journal.entries(ch), theirs)
    out.update(state=state, shared_entries=len(theirs), common=k, remote="%s/%s" % (remote, branch))
    return out


def run(channel=None, core=None, fetch=True):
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
    sh = shared_check(ch, fetch)
    res["shared_history"] = sh
    if sh.get("branch_required") and sh.get("branch") and sh["branch"] != sh["branch_required"]:
        res["ok"] = False
        res["reasons"].append("this session works on branch %s; the channel history lives on %s" % (sh["branch"], sh["branch_required"]))
        res["say"] = "This session is on branch %s, but the channel's history lives on %s. Switch to %s and update it, then start again." % (sh["branch"], sh["branch_required"], sh["branch_required"])
        return res
    if sh.get("state") == "behind":
        res["ok"] = False
        res["reasons"].append("the shared history (%s) has %d entries this copy does not have" % (sh["remote"], sh["shared_entries"] - sh["common"]))
        res["say"] = "This copy of the channel history is behind the shared one, so I will update it before I continue."
        res["actions"].append("update this copy (git pull) and run the gate again")
        return res
    if sh.get("state") == "forked":
        res["ok"] = False
        res["reasons"].append("the history has two versions: they share %d entries, then differ (%s)" % (sh["common"], sh["remote"]))
        res["say"] = "The channel history has two versions, so I will not continue until they are joined."
        res["actions"].append("join them: python core/scripts/journal.py join --git %s --label <name>, then push" % sh["remote"])
        return res
    if sh.get("state") == "ahead":
        res["actions"].append("this copy has history entries the shared copy does not have: push them after this command")
    if sh.get("state") == "not compared":
        res["actions"].append("the history was not compared with the shared copy: " + sh.get("why", ""))
    ok, reasons = anchor.check(ch)
    if not ok:
        res["actions"].append("rebuild the anchor and reread the canon and the prompt in full: " + "; ".join(reasons))
    system = common.read_json(os.path.join(ch, "system.json"), {})
    if system.get("zone") == "red":
        res["system_red"] = True
        res["actions"].append("the system is red: only measure, report and repair; no rule or skill changes")
    return res


if __name__ == "__main__":
    r = run(fetch="--no-fetch" not in sys.argv)
    print(json.dumps(r, ensure_ascii=False, indent=2))
    sys.exit(0 if r["ok"] else 2)
