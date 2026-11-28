"""Step gate: run before every step of a process that makes something for the owner (module M4).

The session gate runs once at the start; a long session forgets (audit 2026-11-28: a session of 29 hours
quoted skills from memory, lost the owner's decisions between threads and skipped the forecast record).
The step gate makes every step start from the files, not from the conversation:

  1. the command gate (gate.py) must pass;
  2. the preconditions of the step must hold (for the production process: the video is approved in the
     register and its forecast is in the forecast log; after VP2 the video decisions file exists);
  3. it prints the step as written in the procedure, the video decisions in full and every channel skill
     that names this step, with their versions;
  4. it writes an ACTION entry in the journal naming what was printed, with checksums, as the evidence.

  python step.py VP3 --video V01        exit 0: go on with the printed step; exit 2: stop and say why
  python step.py VP3 --video V01 --json the same as JSON

A channel skill is a file channel/skills/<name>.md whose first lines contain "Steps: VP5, VP6" and
"Version: <n> | Status: <approved or draft>". A fenced ```json block in it holds machine settings that the
production checks compare against (core/scripts/production.py).
"""
import csv
import json
import os
import re
import sys

import channel_profile
import common
import gate
import journal

PROC_RE = re.compile(r"^([A-Z]{2})\d")


def procedure_step(step_id, core=None):
    core = core or common.core_dir()
    m = PROC_RE.match(step_id)
    if not m:
        return None, None
    p = os.path.join(core, "procedures", m.group(1) + ".md")
    if not os.path.exists(p):
        return None, p
    text = open(p, encoding="utf-8").read()
    m2 = re.search(r"^## %s \(.*?(?=^## |\Z)" % re.escape(step_id), text, re.M | re.S)
    return (m2.group(0).strip() if m2 else None), p


def skills_for(step_id, ch):
    out = []
    d = os.path.join(ch, "skills")
    if not os.path.isdir(d):
        return out
    for name in sorted(os.listdir(d)):
        if not name.endswith(".md"):
            continue
        p = os.path.join(d, name)
        text = open(p, encoding="utf-8").read()
        head = "\n".join(text.splitlines()[:8])
        m = re.search(r"^Steps:\s*(.+)$", head, re.M)
        if not m:
            continue
        steps = [x.strip() for x in m.group(1).split(",")]
        if step_id not in steps and step_id.rstrip("abcdefgh") not in steps:
            continue
        v = re.search(r"Version:\s*([^|\n]+)", head)
        st = re.search(r"Status:\s*([^|\n]+)", head)
        out.append({"name": name[:-3], "file": p, "version": (v.group(1).strip() if v else "?"),
                    "status": (st.group(1).strip() if st else "not stated"), "text": text,
                    "sha": common.sha256_text(text)[:12]})
    return out


def registry_row(ch, video):
    p = os.path.join(ch, "videos", "registry.csv")
    if not os.path.exists(p):
        return None
    with open(p, encoding="utf-8", newline="") as f:
        for row in csv.DictReader(f):
            if row.get("video_id") == video:
                return row
    return None


def forecast_for(ch, video):
    p = os.path.join(ch, "forecasts.jsonl")
    if not os.path.exists(p):
        return None
    for line in open(p, encoding="utf-8"):
        if line.strip():
            e = json.loads(line)
            if video in (e.get("video"), e.get("video_id")):
                return e
    return None


def video_dir(ch, video):
    return os.path.join(ch, "videos", video)


def preconditions(step_id, ch, video):
    """Problems that stop the step. Only the production process has preconditions in this version."""
    if not step_id.startswith("VP") or step_id in ("VP1a", "VP1b"):
        return []
    if not video:
        return ["a production step needs --video <id>"]
    problems = []
    row = registry_row(ch, video)
    if row is None:
        problems.append("video %s is not in the video register (VC12 writes it)" % video)
    elif "approved" not in (row.get("status") or "") and step_id not in ("VP1", "VP1a", "VP1b"):
        problems.append("video %s is not approved in the register (status: %s)" % (video, row.get("status")))
    if forecast_for(ch, video) is None:
        problems.append("video %s has no forecast in the forecast log (VC12 writes it before production)" % video)
    n = int(re.sub(r"\D", "", step_id[2:]) or 0)
    if n > 2 and not os.path.exists(os.path.join(video_dir(ch, video), "decisions.md")):
        problems.append("the video decisions file videos/%s/decisions.md does not exist (step VP2 writes it)" % video)
    allowed, why = channel_profile.step_allowed(channel_profile.get(ch), step_id)
    if not allowed:
        problems.append(why)
    return problems


def run(step_id, video=None, channel=None, core=None, fetch=True, write=True):
    ch = common.channel_dir(channel)
    res = {"step": step_id, "video": video, "ok": True, "reasons": [], "printed": []}
    g = gate.run(ch, core, fetch=fetch)
    res["gate"] = {k: g.get(k) for k in ("ok", "say", "reasons", "actions", "system_red")}
    if not g["ok"] or g.get("first_launch"):
        res["ok"] = False
        res["reasons"] += g.get("reasons") or ["first launch: only the start is allowed"]
        res["say"] = g.get("say") or "The channel folder does not exist yet; only the start is allowed."
        return res
    text, path = procedure_step(step_id, core)
    if text is None:
        res["ok"] = False
        res["reasons"].append("step %s is not in %s" % (step_id, path or "the procedures"))
        res["say"] = "I cannot find step %s in the procedures, so I will not do it from memory." % step_id
        return res
    res["step_text"] = text
    res["printed"].append("%s#%s (%s)" % (os.path.relpath(path, os.path.dirname(core or common.core_dir())), step_id, common.sha256_text(text)[:12]))
    problems = preconditions(step_id, ch, video)
    if problems:
        res["ok"] = False
        res["reasons"] += problems
        res["say"] = "Step %s cannot start: %s." % (step_id, "; ".join(problems))
    if video:
        dp = os.path.join(video_dir(ch, video), "decisions.md")
        if os.path.exists(dp):
            t = open(dp, encoding="utf-8").read()
            res["video_decisions"] = t
            res["printed"].append("videos/%s/decisions.md (%s)" % (video, common.sha256_text(t)[:12]))
    sk = skills_for(step_id, ch)
    res["skills"] = [{k: s[k] for k in ("name", "version", "status", "sha")} for s in sk]
    res["skill_texts"] = {s["name"]: s["text"] for s in sk}
    for s in sk:
        res["printed"].append("skills/%s.md v%s %s (%s)" % (s["name"], s["version"], s["status"], s["sha"]))
    if step_id.startswith("VP") and not sk:
        res["note"] = "no channel skill names this step: follow the step as written and the kit's thresholds"
    if write:
        journal.append("ACTION", "Step gate %s%s: %s; read: %s." % (
            step_id, (" for " + video) if video else "", "may start" if res["ok"] else "stopped (" + "; ".join(res["reasons"]) + ")",
            "; ".join(res["printed"])), channel=ch)
    return res


def show(res):
    lines = []
    if not res["ok"]:
        lines.append("STOP: " + res.get("say", ""))
        for r in res["reasons"]:
            lines.append("  - " + r)
        if not res.get("step_text"):
            return "\n".join(lines)
        lines.append("")
    lines.append("=== STEP (read it now and do exactly this) ===")
    lines.append(res["step_text"])
    for a in (res.get("gate") or {}).get("actions") or []:
        lines.append("gate action: " + a)
    if res.get("video_decisions") is not None:
        lines.append("\n=== VIDEO DECISIONS (the owner's words; they win over anything you remember) ===")
        lines.append(res["video_decisions"].strip())
    for name, text in (res.get("skill_texts") or {}).items():
        lines.append("\n=== CHANNEL SKILL: %s ===" % name)
        lines.append(text.strip())
    if res.get("note"):
        lines.append("\nnote: " + res["note"])
    lines.append("\nrecorded: " + "; ".join(res["printed"]))
    return "\n".join(lines)


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args:
        print(__doc__)
        sys.exit(2)
    step_id = args[0]
    video = args[args.index("--video") + 1] if "--video" in args else None
    r = run(step_id, video, fetch="--no-fetch" not in args)
    print(json.dumps(r, ensure_ascii=False, indent=2) if "--json" in args else show(r))
    sys.exit(0 if r["ok"] else 2)
