"""The brief for another writer and the inbox (step VC5a): the owner, their own agent or a writer session.

The brief says what the system knows and the writer needs: the first gate not passed, the rules in force for it
with their grades, the content rules of the profile, the constraints, and the list of what must be true in the
script so that it can be checked. The writer puts the script into videos/<id>/inbox/; the system takes the
newest file from there and checks it like any other script (VC6, VC7).

  python brief.py make --video ID --topic "..."     writes videos/ID/brief.md and creates videos/ID/inbox/
  python brief.py inbox --video ID                  the newest script in the inbox, or nothing
"""
import os
import sys

import channel_profile
import checks
import common
import readiness

NAMES = {1: "idea", 2: "click", 3: "promise", 4: "attention", 5: "payoff", 6: "more"}


def make(video, topic, channel=None):
    ch = common.channel_dir(channel)
    state = common.read_json(os.path.join(ch, "state.json"), {}) or {}
    prof = channel_profile.get(ch)
    gate = readiness.first_gate(state)
    rules = readiness.rules(ch)
    mine = [r for r in rules if gate and r["area"] == "gate%d" % gate] + [r for r in rules if r["area"] == "general"]
    others = [r for r in rules if r not in mine]
    areas = list(prof.get("content") or []) + (["children"] if prof.get("made_for_kids") and "children" not in (prof.get("content") or []) else [])
    lvl = readiness.skill_level(ch, "gate%d" % gate)["level"] if gate else "none"
    L = ["# Brief: %s" % video, "", "Topic: %s" % topic, "Written: %s" % common.now_iso()[:16], ""]
    L.append("## The gate this video must open")
    L.append(("Gate %d (%s): the channel's videos stop here most often." % (gate, NAMES[gate])) if gate else "Not measured yet: no gate is known to stop the channel's videos.")
    L.append("Skill level of the system for it: %s. %s" % (lvl, readiness.LEVEL_MEANS[lvl]))
    L += ["", "## Rules to follow (grade, area)"]
    L += ["- [%s] (%s) %s" % (r["grade"], r["area"], r["text"]) for r in mine] or ["- none in force for this gate: write by the general practice of the niche and say so"]
    if others:
        L += ["", "Other rules in force:"] + ["- [%s] (%s) %s" % (r["grade"], r["area"], r["text"]) for r in others]
    L += ["", "## Content rules"]
    if areas:
        for a in areas:
            rule = checks.CONTENT_RULES[a]
            L.append("- %s: %s. Never: %s." % (a, rule["why"], ", ".join(rule["forbidden"])))
    else:
        L.append("- none beyond the platform's rules")
    L += ["", "## Constraints"] + ["- %s" % c for c in state.get("constraints") or []] or ["- none written"]
    L += ["", "## Must be true in the script (it is checked before the forecast)"]
    L += ["- [ ] %s" % r["text"] for r in mine]
    L += ["- [ ] every fact has a source or is marked [verify: what to check]",
          "- [ ] the owner's own example, opinion and fact are in it (S1)",
          "- [ ] lines with types and what to show, a version line on top"]
    if areas:
        L.append("- [ ] none of the forbidden phrases of: %s" % ", ".join(areas))
    L += ["", "## Hand it back", "Put the script as a .md or .txt file into videos/%s/inbox/. It is checked like any other script." % video]
    vdir = os.path.join(ch, "videos", video)
    os.makedirs(os.path.join(vdir, "inbox"), exist_ok=True)
    p = os.path.join(vdir, "brief.md")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(L) + "\n")
    return p


def inbox(video, channel=None):
    d = os.path.join(common.channel_dir(channel), "videos", video, "inbox")
    if not os.path.isdir(d):
        return None
    files = [os.path.join(d, f) for f in os.listdir(d) if f.endswith((".md", ".txt"))]
    return max(files, key=os.path.getmtime) if files else None


if __name__ == "__main__":
    a = sys.argv[1:]
    vid = a[a.index("--video") + 1]
    if a[0] == "make":
        print(make(vid, a[a.index("--topic") + 1] if "--topic" in a else "not given"))
    else:
        print(inbox(vid) or "nothing in the inbox")
