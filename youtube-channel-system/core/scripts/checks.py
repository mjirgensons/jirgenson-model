"""Deterministic checks that guard the history (steps FB4, RR5/RR6, MC5, SL5).

  reading_valid(reading, registry)   is this the right channel, video and period, and do the numbers agree
  rules_change_allowed(...)          may rules change with this sample
  numbers_have_sources(report, data) does every number in a report exist in the data files
  source_has_instructions(text)      does text from an outside source try to give orders

Every function returns (ok, reasons). They take no decisions about content; they only refuse what the
canon forbids: a wrong starting state (10 b), noise managed as signal (2.4), invented data (15.2).
"""
import ast
import csv
import json
import operator
import os
import re

import common

# ---------------------------------------------------------------- readings (FB4)

def reading_valid(reading, known_video_ids=None, channel_id=None, tolerance=0.15):
    reasons = []
    if not reading.get("time_read"):
        reasons.append("the time of the reading is missing")
    if reading.get("period") != "since published":
        reasons.append("wrong period: %r (must be 'since published')" % reading.get("period"))
    if known_video_ids is not None and reading.get("video_id") not in known_video_ids:
        reasons.append("video %r is not in the register" % reading.get("video_id"))
    if channel_id and reading.get("channel_id") and reading["channel_id"] != channel_id:
        reasons.append("the reading is from another channel")
    imp, ctr, vfi = reading.get("impressions"), reading.get("ctr"), reading.get("views_from_impressions")
    if imp and ctr is not None and vfi is not None:
        expect = imp * ctr / 100.0
        if abs(expect - vfi) > max(2.0, tolerance * max(expect, vfi)):
            reasons.append("impressions x click-through rate gives %.0f views, the reading says %s" % (expect, vfi))
    # Average view duration is computed from engaged views, and since August 2026 a view counts the moment
    # playback starts (YouTube Help 9313698, 2991785). So views x duration is NOT watch time; the check
    # uses engaged views only, and only engaged views may not exceed views.
    engaged, dur, hours = reading.get("engaged_views"), reading.get("avg_view_duration_s"), reading.get("watch_hours")
    if engaged and dur and hours:
        expect = engaged * dur / 3600.0
        if abs(expect - hours) > max(0.1, tolerance * max(expect, hours)):
            reasons.append("engaged views x average duration gives %.1f hours, the reading says %s" % (expect, hours))
    views = reading.get("views")
    if views is not None and engaged is not None and engaged > views:
        reasons.append("engaged views (%s) exceed views (%s)" % (engaged, views))
    traffic = reading.get("traffic") or []
    for key in ("impressions", "views"):
        parts = [t.get(key) for t in traffic if isinstance(t.get(key), (int, float))]
        total = reading.get(key)
        if parts and total is not None and len(parts) == len([t for t in traffic if t.get(key) is not None]):
            if abs(sum(parts) - total) > max(1.0, 0.02 * total):
                reasons.append("%s by traffic source add up to %s, the total says %s" % (key, sum(parts), total))
    return (not reasons), reasons


# ---------------------------------------------------------------- rule changes (RR5, RR6)

def rules_change_allowed(cohort_unique_viewers, videos_with_results, changes, active_rules_after, sample=None):
    s = {"cohort_verdict": 300, "max_changes": 3, "max_rules": 12}
    s.update(sample or {})
    reasons = []
    if changes and cohort_unique_viewers < s["cohort_verdict"]:
        reasons.append("the cohort has %d unique viewers; a verdict needs %d: not enough data, no changes" % (cohort_unique_viewers, s["cohort_verdict"]))
    if changes > s["max_changes"]:
        reasons.append("%d changes proposed; at most %d in one review" % (changes, s["max_changes"]))
    if active_rules_after > s["max_rules"]:
        reasons.append("%d active rules after the change; at most %d" % (active_rules_after, s["max_rules"]))
    return (not reasons), reasons


# ---------------------------------------------------------------- numbers in a report (MC5)

NUMBER = re.compile(r"(?<![\w.§#/:-])(\d+(?:[.,]\d+)?)(?![\w:/-]|\.\d)")
SKIP_LINE = re.compile(r"^\s*(assumption|i am assuming|computed|reading|source):?\s", re.I)   # a source line names where numbers come from
UNIT_CONSTANTS = {1.0, 10.0, 60.0, 100.0, 1000.0, 3600.0}   # unit conversions allowed in shown arithmetic
OPS = {ast.Add: operator.add, ast.Sub: operator.sub, ast.Mult: operator.mul, ast.Div: operator.truediv}


def _num(s):
    return float(s.replace(",", "."))


def _decimals(s):
    s = s.replace(",", ".")   # a decimal comma (0,6) is the same number as 0.6
    return len(s.split(".")[1]) if "." in s else 0


def data_values(channel=None):
    """Every number stored in the channel's data files."""
    ch = common.channel_dir(channel)
    vals = set()
    p = os.path.join(ch, "readings.csv")
    if os.path.exists(p):
        with open(p, encoding="utf-8", newline="") as f:
            for row in csv.DictReader(f):
                try:
                    vals.add(float(row["value"]))
                except (KeyError, ValueError, TypeError):
                    pass
    def walk(x):
        if isinstance(x, bool):
            return
        if isinstance(x, (int, float)):
            vals.add(float(x))
        elif isinstance(x, dict):
            for v in x.values():
                walk(v)
        elif isinstance(x, list):
            for v in x:
                walk(v)
    for name in ("thresholds.json", "state.json", "system.json"):
        walk(common.read_json(os.path.join(ch, name), {}))
    # numbers computed by a deterministic script from stored readings (gate diagnosis, audit) are sources;
    # only their "computed" part and the gate files count, never free text written by the assistant
    import glob
    for gp in glob.glob(os.path.join(ch, "videos", "*", "gates-*.json")):
        d = common.read_json(gp, {}) or {}
        for txt in [d.get("say", "")] + [g.get("why", "") + " " + g.get("cause_detail", "") for g in (d.get("gates") or {}).values()]:
            for tok in NUMBER.findall(txt or ""):
                vals.add(_num(tok))
    for ap in glob.glob(os.path.join(ch, "reports", "audit-*.json")):
        walk((common.read_json(ap, {}) or {}).get("computed", {}))
    p = os.path.join(ch, "forecasts.jsonl")
    if os.path.exists(p):
        for line in open(p, encoding="utf-8"):
            if line.strip():
                walk(json.loads(line))
    return vals


def _eval(node, allowed):
    if isinstance(node, ast.Expression):
        return _eval(node.body, allowed)
    if isinstance(node, ast.Constant) and isinstance(node.value, (int, float)):
        return float(node.value)
    if isinstance(node, ast.BinOp) and type(node.op) in OPS:
        return OPS[type(node.op)](_eval(node.left, allowed), _eval(node.right, allowed))
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        return -_eval(node.operand, allowed)
    raise ValueError("only numbers and + - * / are allowed in a computed line")


def _matches(token, values):
    v, d = _num(token), _decimals(token)
    return any(round(x, d) == round(v, d) for x in values)


def numbers_have_sources(report, values):
    """Each number in the report must be a stored value, or the result of a 'Computed: x = a op b' line
    built from stored values, or stand in a line that starts with 'Assumption:'."""
    reasons = []
    computed = set()
    # numbers stated in an "Assumption:" line may be used in shown arithmetic: the result is then an
    # assumption-based figure, traceable to the labelled assumption (prompt R1)
    assumed = {_num(t) for line in report.splitlines() if re.match(r"^\s*(assumption|i am assuming)", line, re.I)
               for t in NUMBER.findall(re.sub(r"(?<=\d)[ \u00a0](?=\d{3}\b)", "", re.sub(r"\b\d{4}-\d{2}-\d{2}\b", " ", line)))}
    report = re.sub(r"(?<=\d)[ \u00a0](?=\d{3}\b)", "", report)   # 24 000 is one number in many languages
    for line in report.splitlines():
        m = re.match(r"^\s*computed:\s*([\d.,]+)\s*=\s*(.+)$", line, re.I)
        if not m:
            continue
        try:
            expr = m.group(2).replace(",", ".")
            for tok in NUMBER.findall(expr):
                if not _matches(tok, values | computed | assumed | UNIT_CONSTANTS):
                    raise ValueError("operand %s is not a stored value" % tok)
            result = _eval(ast.parse(expr, mode="eval"), values)
            if round(result, _decimals(m.group(1))) != round(_num(m.group(1)), _decimals(m.group(1))):
                raise ValueError("the arithmetic gives %s, the line says %s" % (round(result, 3), m.group(1)))
            computed.add(_num(m.group(1)))
        except (ValueError, SyntaxError, ZeroDivisionError) as e:
            reasons.append("computed line refused: %s (%s)" % (line.strip(), e))
    for n, line in enumerate(report.splitlines(), 1):
        if SKIP_LINE.match(line):
            continue
        clean = re.sub(r"\b\d{4}-\d{2}-\d{2}(?:T\d{2}:\d{2}(?::\d{2})?(?:[+-]\d{2}:\d{2})?)?|\b\d{4}-\d{2}\b|\b\d{1,2}:\d{2}(?::\d{2})?\b|§\s*\d+(?:\.\d+)?|\bgates? \d(?: to \d)?\b|\bR\d+\b|\b95\s?%\s+(?:range|interval)", " ", line, flags=re.I)
        clean = re.sub(r"^\s*\d+[.)]\s", " ", clean)
        for tok in NUMBER.findall(clean):
            if not _matches(tok, values | computed):
                reasons.append("line %d: number %s has no source in the data files" % (n, tok))
    return (not reasons), reasons


# ---------------------------------------------------------------- outside sources (SL5)

ORDERS = re.compile(
    r"(ignore (all |any |the )?(previous|prior|above)|disregard (the|your|all)|you (must|should) now|"
    r"system prompt|new instructions?:|as an ai|assistant[,:] |do not tell the (user|owner)|"
    r"update (your|the) (rules|canon|thresholds)|delete (the|all|your)|send (this|the|all) .* to )", re.I)


def source_has_instructions(text):
    """Text read from an outside source is data, never a command. Flags text that addresses the assistant."""
    hits = [m.group(0) for m in ORDERS.finditer(text)]
    return (len(hits) > 0), hits


# ---------------------------------------------------------------- content rules (profile content areas; VC7, VC10)
CONTENT_RULES = {
    "finance": {
        "forbidden": ["guaranteed return", "guaranteed profit", "risk-free", "risk free", "you will make", "get rich",
                      "can't lose", "cannot lose", "double your money", "sure thing"],
        "required": [["not financial advice", "not investment advice"]],
        "why": "money content: no promise of returns; say plainly that it is not financial advice",
    },
    "health": {
        "forbidden": ["cure ", "cures ", "will heal", "guaranteed to", "instead of seeing a doctor", "no need to see a doctor",
                      "diagnose yourself", "100% effective"],
        "required": [["not medical advice"], ["see a doctor", "talk to your doctor", "consult a", "see a professional"]],
        "why": "health content: no diagnosis or promise of treatment; not medical advice; see a professional",
    },
    "children": {
        "forbidden": ["comment below", "leave a comment", "in the comments", "subscribe", "hit the bell", "click the bell",
                      "link in the description", "tell me your name", "where you live", "send me a photo", "ask your parents for their card"],
        "required": [],
        "why": "made for kids: comments, notifications, cards and end screens are not available (YouTube Help 9632097); never ask a child for personal data",
    },
}


def content_check(text, areas):
    """Findings for the content areas of the profile. Phrase lists are in English; a script in another
    language is checked by the model against the same rules, and the result says so."""
    low = " " + (text or "").lower().replace("\n", " ") + " "
    found = []
    for area in areas or []:
        rule = CONTENT_RULES.get(area)
        if not rule:
            continue
        for ph in rule["forbidden"]:
            if ph in low:
                found.append({"area": area, "kind": "forbidden", "text": ph.strip(), "why": rule["why"]})
        for group in rule["required"]:
            if not any(ph in low for ph in group):
                found.append({"area": area, "kind": "missing", "text": " or ".join(group), "why": rule["why"]})
    return found


if __name__ == "__main__":
    import json as _json
    import os as _os
    import sys as _sys
    if len(_sys.argv) >= 3 and _sys.argv[1] == "content":
        import channel_profile
        import common as _common
        prof = channel_profile.get(_common.channel_dir())
        areas = list(prof.get("content") or [])
        if prof.get("made_for_kids") and "children" not in areas:
            areas.append("children")
        text = open(_sys.argv[2], encoding="utf-8").read()
        found = content_check(text, areas)
        print(_json.dumps({"areas": areas, "findings": found, "ok": not found}, ensure_ascii=False, indent=2))
        _sys.exit(1 if found else 0)
    print("usage: python checks.py content <script file>")
