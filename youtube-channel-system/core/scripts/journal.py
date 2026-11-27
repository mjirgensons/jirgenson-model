"""Control journal: the full history of control, append only (canon 15.6).

Each entry carries its number, time, type, text, references and the hash of the previous entry,
so a removed, reordered or edited entry is detected by verify().

  python journal.py append TYPE "text" [--ref REF ...] [--source SOURCE]
  python journal.py verify
  python journal.py last
"""
import json
import os
import sys

import common

TYPES = ("OBSERVATION", "ANALYSIS", "FORECAST", "PROPOSAL", "DECISION", "ACTION", "RESULT",
         "CORRECTION", "RULE_CHANGE", "GOAL_CHANGE", "INCIDENT", "PERMISSION")
OWNER_ONLY = ("DECISION", "RULE_CHANGE", "GOAL_CHANGE", "PERMISSION")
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
    return common.sha256_text(json.dumps(body, ensure_ascii=False, sort_keys=True))


def last(channel=None):
    es = entries(channel)
    return es[-1] if es else None


def append(type_, text, refs=None, source="system", channel=None):
    """Write gate: a typed, non-empty entry; owner decisions must name the owner as source."""
    if type_ not in TYPES:
        raise ValueError("unknown entry type: %s" % type_)
    if not text or not text.strip():
        raise ValueError("empty entry")
    if type_ in OWNER_ONLY and source != "owner":
        raise ValueError("%s is recorded only as the owner's decision (source must be 'owner')" % type_)
    if type_ == "CORRECTION" and not refs:
        raise ValueError("a correction must point to the entry it corrects")
    prev = last(channel)
    entry = {"n": (prev["n"] + 1) if prev else 1, "time": common.now_iso(), "type": type_,
             "text": text.strip(), "refs": list(refs or []), "source": source,
             "prev": prev["hash"] if prev else ""}
    entry["hash"] = _digest(entry)
    os.makedirs(common.channel_dir(channel), exist_ok=True)
    with open(path(channel), "a", encoding="utf-8") as f:
        f.write(json.dumps(entry, ensure_ascii=False) + "\n")
    return entry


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
    if cmd == "append":
        args = sys.argv[2:]
        refs, source, rest = [], "system", []
        i = 0
        while i < len(args):
            if args[i] == "--ref":
                refs.append(args[i + 1]); i += 2
            elif args[i] == "--source":
                source = args[i + 1]; i += 2
            else:
                rest.append(args[i]); i += 1
        e = append(rest[0], rest[1], refs, source)
        print("entry %d written" % e["n"])
    elif cmd == "last":
        print(json.dumps(last(), ensure_ascii=False))
    else:
        ok, n, problems = verify()
        print("journal ok: %d entries" % n if ok else "\n".join(problems))
        sys.exit(0 if ok else 2)
