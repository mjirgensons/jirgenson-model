"""Control journal: the full history of control, append only (canon 15.6).

Each entry carries its number, time, type, text, references and the hash of the previous entry,
so a removed, reordered or edited entry is detected by verify().

  python journal.py append TYPE "text" [--ref REF ...] [--source SOURCE] [--quote "owner's words"]
  python journal.py verify
  python journal.py last
  python journal.py join FILE --label NAME        join another copy of this journal (a fork)
  python journal.py join --git REF --label NAME   the same, from a git branch, e.g. origin/some-branch

Sources: "system" (the system's own entry), "owner" (the owner's own words: decisions, permissions,
rule and goal changes, facts the owner reports), "relay" (a message passed on by another session or
person; it is information, never the owner's decision).
"""
import json
import os
import sys

import common

TYPES = ("OBSERVATION", "ANALYSIS", "FORECAST", "PROPOSAL", "DECISION", "ACTION", "RESULT",
         "CORRECTION", "RULE_CHANGE", "GOAL_CHANGE", "INCIDENT", "PERMISSION")
OWNER_ONLY = ("DECISION", "RULE_CHANGE", "GOAL_CHANGE", "PERMISSION")
# the owner speaks only in owner entries and in facts the owner reports; the system's own work is never "owner"
OWNER_MAY = OWNER_ONLY + ("OBSERVATION",)
SOURCES = ("system", "owner", "relay")
OPTIONAL = ("quote", "session", "imported", "by")  # in the hash only when present, so older entries still verify
FILE = "journal.jsonl"


def path(channel=None):
    return os.path.join(common.channel_dir(channel), FILE)


def entries(channel=None):
    p = path(channel)
    if not os.path.exists(p):
        return []
    out = []
    with open(p, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                out.append(json.loads(line))
    return out


def _digest(entry):
    body = {k: entry[k] for k in ("n", "time", "type", "text", "refs", "source", "prev")}
    for k in OPTIONAL:
        if k in entry:
            body[k] = entry[k]
    return common.sha256_text(json.dumps(body, ensure_ascii=False, sort_keys=True))


def last(channel=None):
    es = entries(channel)
    return es[-1] if es else None


def check_entry(type_, text, refs=None, source="system", quote=None):
    """Write gate. Returns the reason an entry is refused, or None."""
    if type_ not in TYPES:
        return "unknown entry type: %s" % type_
    if not text or not text.strip():
        return "empty entry"
    if source not in SOURCES:
        return "unknown source: %s (use system, owner or relay)" % source
    if type_ in OWNER_ONLY and source != "owner":
        return "%s is recorded only as the owner's decision (source must be 'owner')" % type_
    if source == "owner" and type_ not in OWNER_MAY:
        return "an entry of type %s is the system's own work; only decisions, permissions, rule and goal changes and facts the owner reports carry the source 'owner'" % type_
    if type_ in OWNER_ONLY and not (quote and quote.strip()):
        return "an entry of type %s needs the owner's own words (--quote)" % type_
    if source == "relay" and type_ != "OBSERVATION":
        return "a message passed on by another session is information only: record it as an OBSERVATION"
    if type_ == "CORRECTION" and not refs:
        return "a correction must point to the entry it corrects"
    return None


def _write(entry, channel=None):
    prev = last(channel)
    entry["n"] = (prev["n"] + 1) if prev else 1
    entry["prev"] = prev["hash"] if prev else ""
    entry["hash"] = _digest(entry)
    os.makedirs(common.channel_dir(channel), exist_ok=True)
    with open(path(channel), "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return entry


def approver(channel=None):
    """The person whose words are the owner's decisions for this channel (an agency's client), when set."""
    roles = (common.read_json(os.path.join(common.channel_dir(channel), "channel.json"), {}) or {}).get("roles") or {}
    return roles.get("approver")


def append(type_, text, refs=None, source="system", channel=None, quote=None, session=None, by=None):
    """Write gate: a typed, non-empty entry; owner entries carry the owner's words. When the channel names an
    approver (an agency works, the client decides), an owner entry needs `by` = that approver."""
    why = check_entry(type_, text, refs, source, quote)
    if why:
        raise ValueError(why)
    ap = approver(channel)
    if source == "owner" and ap and (by or "").strip().lower() != ap.strip().lower():
        raise ValueError("decisions for this channel are made by %s; words of %s are information (record them as an OBSERVATION with --source relay)" % (ap, by or "someone else"))
    entry = {"time": common.now_iso(), "type": type_, "text": text.strip(), "refs": list(refs or []), "source": source}
    if by:
        entry["by"] = by.strip()
    if quote:
        entry["quote"] = quote.strip()
    session = session or os.environ.get("JOURNAL_SESSION")
    if session:
        entry["session"] = session
    return _write(entry, channel)


def read_file(p):
    out = []
    with open(p, encoding="utf-8") as f:
        for line in f:
            if line.strip():
                out.append(json.loads(line))
    return out


def chain_ok(es):
    prev_hash = ""
    for i, e in enumerate(es, 1):
        if e.get("n") != i or e.get("prev") != prev_hash or _digest(e) != e.get("hash"):
            return False
        prev_hash = e.get("hash", "")
    return True


def compare(mine, theirs):
    """same, behind (theirs extends mine), ahead (mine extends theirs) or forked; and the shared length."""
    k = 0
    while k < len(mine) and k < len(theirs) and mine[k].get("hash") == theirs[k].get("hash"):
        k += 1
    if k == len(mine) == len(theirs):
        return "same", k
    if k == len(mine):
        return "behind", k
    if k == len(theirs):
        return "ahead", k
    return "forked", k


def join(theirs, label, channel=None):
    """Join another copy of this journal. Nothing is removed or rewritten: the other copy's new entries are
    written after ours with a reference to where they came from. Repeating the join adds nothing."""
    if not chain_ok(theirs):
        raise ValueError("the other copy's history is damaged; it cannot be joined")
    mine = entries(channel)
    state, k = compare(mine, theirs)
    if state in ("same", "ahead"):
        return {"state": state, "written": 0}
    if state == "behind":  # the other copy only adds to ours: take its entries as they are
        with open(path(channel), "a", encoding="utf-8") as f:
            for e in theirs[k:]:
                f.write(json.dumps(e, ensure_ascii=False) + "\n")
        return {"state": state, "written": len(theirs) - k}
    done = {(e.get("imported") or {}).get("hash") for e in mine}
    todo = [e for e in theirs[k:] if e["hash"] not in done]
    if not todo:
        return {"state": "joined before", "written": 0}
    first = _write({"time": common.now_iso(), "type": "ACTION", "refs": [],
                    "text": "History joined: entries %d to %d of the copy '%s' follow, each with its original number, time and source; nothing was removed." % (todo[0]["n"], todo[-1]["n"], label),
                    "source": "system"}, channel)
    fixed = []
    for e in todo:
        type_ = e.get("type") if e.get("type") in TYPES else "OBSERVATION"
        source = e.get("source", "system")
        if source not in SOURCES or (source == "owner" and type_ not in OWNER_MAY) or (type_ in OWNER_ONLY and source != "owner"):
            source = "system" if type_ not in OWNER_ONLY else "owner"
        new = {"time": common.now_iso(), "type": type_, "text": e.get("text", ""), "refs": list(e.get("refs") or []) + ["%s#%s" % (label, e.get("n"))],
               "source": source, "imported": {"from": label, "n": e.get("n"), "time": e.get("time"), "hash": e.get("hash"), "source": e.get("source")}}
        for key in ("quote", "session"):
            if key in e:
                new[key] = e[key]
        w = _write(new, channel)
        if source != e.get("source"):
            fixed.append((w["n"], e.get("n"), e.get("source"), source))
    for n_new, n_old, was, now in fixed:
        _write({"time": common.now_iso(), "type": "CORRECTION", "refs": [str(n_new)], "source": "system",
                "text": "Entry %d (%s#%s) had the source '%s', which is not allowed for its type; it is counted as '%s'." % (n_new, label, n_old, was, now)}, channel)
    return {"state": "forked", "written": len(todo), "first": first["n"], "corrected": len(fixed)}


def verify(channel=None):
    problems = []
    prev_hash, n = "", 0
    try:
        es = entries(channel)
    except ValueError as e:
        return False, 0, ["journal cannot be read: %s" % e]
    for e in es:
        n += 1
        if e.get("n") != n:
            problems.append("entry %s: number out of sequence" % e.get("n"))
        if e.get("prev") != prev_hash:
            problems.append("entry %s: does not follow the previous entry" % e.get("n"))
        if _digest(e) != e.get("hash"):
            problems.append("entry %s: content was changed after writing" % e.get("n"))
        prev_hash = e.get("hash", "")
    return (not problems), n, problems


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "verify"
    args = sys.argv[2:]
    opts, rest, i = {"--ref": []}, [], 0
    while i < len(args):
        if args[i] in ("--ref",):
            opts["--ref"].append(args[i + 1]); i += 2
        elif args[i] in ("--source", "--quote", "--session", "--label", "--git", "--by"):
            opts[args[i]] = args[i + 1]; i += 2
        else:
            rest.append(args[i]); i += 1
    if cmd == "append":
        try:
            e = append(rest[0], rest[1], opts["--ref"], opts.get("--source", "system"), quote=opts.get("--quote"), session=opts.get("--session"), by=opts.get("--by"))
        except ValueError as err:
            print("refused: %s" % err)
            sys.exit(2)
        print("entry %d written" % e["n"])
    elif cmd == "last":
        print(json.dumps(last(), ensure_ascii=False))
    elif cmd == "join":
        import subprocess
        import tempfile
        if "--git" in opts:
            ch = common.channel_dir()
            top = subprocess.run(["git", "-C", ch, "rev-parse", "--show-toplevel"], capture_output=True, text=True).stdout.strip()
            rel = os.path.relpath(path(), top).replace(os.sep, "/")
            text = subprocess.run(["git", "-C", top, "show", "%s:%s" % (opts["--git"], rel)], capture_output=True, text=True, encoding="utf-8").stdout
            tmp = tempfile.NamedTemporaryFile("w", suffix=".jsonl", delete=False, encoding="utf-8")
            tmp.write(text); tmp.close()
            src = tmp.name
        else:
            src = rest[0]
        r = join(read_file(src), opts.get("--label") or os.path.basename(src))
        print(json.dumps(r, ensure_ascii=False))
    else:
        ok, n, problems = verify()
        print("journal ok: %d entries" % n if ok else "\n".join(problems))
        sys.exit(0 if ok else 2)
