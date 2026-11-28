"""Production profile of the channel (step EC20a): what the system does for this owner, in which formats,
with which tools and how much time, and which content rules apply.

The profile lives in channel.json under "profile". The owner sets it in the setting up; it can be changed at any
time. It switches parts of the system on and off: a production step the profile does not give to the system is
not run by it (step.py stops it), a content area adds its rules to every script check (checks.content_check),
made for kids changes how gates 5 and 6 are read (gates.py), and the hours a week limit the plan.

  {"does": ["analysis", "brief", "script", "packaging", "voice", "pictures", "montage", "publishing"],
   "formats": ["long", "short", "recorded", "animation"],
   "budget": "free" | "paid", "tools": ["camera", "editor", ...], "face": true | false,
   "hours_per_week": 6, "content": ["finance", "health", "children"], "made_for_kids": false,
   "studio_language": "en", "step_hours": {"script": 2.0, ...}}

  python channel_profile.py                 print the profile and what it switches on
  python channel_profile.py budget          hours a video takes the owner, and how many videos a week fit
  python channel_profile.py set hours_per_week 5 --quote "<owner's words>"
                                            record one fact the owner stated, at once, in any step
"""
import os
import sys

import common

PARTS = ["analysis", "brief", "script", "packaging", "voice", "pictures", "montage", "publishing"]
FORMATS = ["long", "short", "recorded", "animation"]
CONTENT = ["finance", "health", "children"]

# Which production steps (VP) belong to which part. A step of a part the system does not do is the owner's.
VP_PART = {"VP3": "pictures", "VP4": "pictures", "VP5": "packaging", "VP6": "packaging",
           "VP7": "voice", "VP8": "voice", "VP9": "voice", "VP10": "voice", "VP11": "voice",
           "VP12": "pictures", "VP13": "pictures", "VP14": "pictures", "VP15": "montage", "VP16": "montage",
           "VP17": "montage", "VP18": "montage", "VP19": "montage"}

# Hours the owner spends on one video for a part the owner does, and for checking a part the system does.
# Assumptions until the owner gives their own (step_hours); shown as assumptions.
OWNER_HOURS = {"analysis": 0.5, "brief": 0.5, "script": 2.0, "packaging": 0.75, "voice": 1.0, "pictures": 1.5,
               "montage": 3.0, "publishing": 0.5}
REVIEW_HOURS = 0.25

EMPTY = {"does": [], "formats": [], "budget": "not set", "tools": [], "face": None, "hours_per_week": None,
         "content": [], "made_for_kids": False, "studio_language": "not set"}


def get(channel=None):
    ch = common.channel_dir(channel)
    p = (common.read_json(os.path.join(ch, "channel.json"), {}) or {}).get("profile") or {}
    out = dict(EMPTY)
    out.update(p)
    return out


def problems(p):
    """What is missing or wrong in a profile; an empty list means it is complete."""
    out = []
    if not p.get("does"):
        out.append("what the system does is not chosen")
    bad = [x for x in p.get("does") or [] if x not in PARTS]
    if bad:
        out.append("unknown parts: " + ", ".join(bad))
    if not p.get("formats"):
        out.append("no format chosen")
    bad = [x for x in p.get("formats") or [] if x not in FORMATS]
    if bad:
        out.append("unknown formats: " + ", ".join(bad))
    if not isinstance(p.get("hours_per_week"), (int, float)) or p["hours_per_week"] <= 0:
        out.append("hours a week not given")
    if p.get("budget") not in ("free", "paid"):
        out.append("budget not given (free tools only or paid)")
    bad = [x for x in p.get("content") or [] if x not in CONTENT]
    if bad:
        out.append("unknown content areas: " + ", ".join(bad))
    if "children" in (p.get("content") or []) and not p.get("made_for_kids"):
        out.append("content for children must be set as made for kids on the platform")
    if "recorded" in (p.get("formats") or []) and "script" in (p.get("does") or []):
        out.append("recorded material has no script to write: choose 'brief' and 'packaging' for it instead of 'script'")
    return out


def system_does(p, part):
    return part in (p.get("does") or [])


def step_allowed(p, step_id):
    """(allowed, why) for a production step; a profile that was never set allows everything (as before)."""
    if not p.get("does"):
        return True, "no profile yet: every step is allowed"
    part = VP_PART.get(step_id)
    if part is None or system_does(p, part):
        return True, ""
    return False, "the profile gives '%s' to the owner: the system does not do step %s; it gives the brief and checks what comes back" % (part, step_id)


def budget(p):
    """Hours one video takes the owner and how many videos a week fit in the owner's hours."""
    own = dict(OWNER_HOURS)
    own.update(p.get("step_hours") or {})
    rows, total = [], 0.0
    for part in PARTS:
        if part == "publishing" and not p.get("does"):
            continue
        if system_does(p, part):
            h, who = REVIEW_HOURS, "system does it, owner checks"
        else:
            h, who = own[part], "owner"
        if part == "script" and "recorded" in (p.get("formats") or []):
            h, who = own.get("recording", 1.5), "owner records"
        rows.append({"part": part, "hours": h, "who": who, "source": "owner" if part in (p.get("step_hours") or {}) else "assumption"})
        total += h
    hw = p.get("hours_per_week")
    per_week = round(hw / total, 2) if isinstance(hw, (int, float)) and total else None
    return {"rows": rows, "hours_per_video": round(total, 2), "hours_per_week": hw, "videos_per_week": per_week,
            "fits_one_a_week": per_week is not None and per_week >= 1.0}


def say_budget(p):
    b = budget(p)
    lines = ["%-11s %4.2f h  %s (%s)" % (r["part"], r["hours"], r["who"], r["source"]) for r in b["rows"]]
    lines.append("One video takes you about %.2f hours." % b["hours_per_video"])
    if b["videos_per_week"] is None:
        lines.append("Hours a week not given: how many videos fit is not measured.")
    else:
        lines.append("With %s hours a week: %.2f videos a week%s." % (b["hours_per_week"], b["videos_per_week"],
                     "" if b["fits_one_a_week"] else "; less than one a week, so a weekly rhythm and these hours cannot go together (canon §1.7)"))
    return "\n".join(lines)


LIST_FIELDS = ("does", "formats", "tools", "content")
BOOL_FIELDS = ("face", "made_for_kids")


def set_field(field, value, quote, channel=None):
    """Record one profile fact in the owner's words as soon as the owner states it (hours a week, face, budget,
    tools, formats, who does what, Studio language). EC20a later asks only for what is still missing."""
    import journal
    if field not in EMPTY and field != "step_hours":
        raise ValueError("unknown profile field: %s" % field)
    if not quote or not quote.strip():
        raise ValueError("a profile fact needs the owner's words (--quote)")
    if field == "hours_per_week":
        value = float(str(value).replace(",", "."))
    elif field in BOOL_FIELDS:
        value = str(value).strip().lower() in ("1", "true", "yes", "y", "si", "sí", "jā", "ja")
    elif field in LIST_FIELDS:
        value = [x.strip() for x in str(value).split(",") if x.strip()]
    ch = common.channel_dir(channel)
    cp = os.path.join(ch, "channel.json")
    cj = common.read_json(cp, {}) or {}
    prof = cj.get("profile") or {}
    prof[field] = value
    cj["profile"] = prof
    common.write_json(cp, cj)
    journal.append("DECISION", "Profile: %s = %s." % (field, value), source="owner", quote=quote.strip(), channel=ch)
    return "%s = %s" % (field, value)


if __name__ == "__main__":
    if len(sys.argv) > 3 and sys.argv[1] == "set":
        a = sys.argv[1:]
        q = a[a.index("--quote") + 1] if "--quote" in a else None
        print(set_field(a[1], a[2], q))
        sys.exit(0)
    p = get()
    if len(sys.argv) > 1 and sys.argv[1] == "budget":
        print(say_budget(p))
    else:
        import json
        print(json.dumps(p, ensure_ascii=False, indent=2))
        pr = problems(p)
        print("Profile complete." if not pr else "Missing: " + "; ".join(pr))
