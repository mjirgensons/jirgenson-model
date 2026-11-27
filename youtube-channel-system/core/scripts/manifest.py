"""Checksums of the immutable layer (step CF2).

  python manifest.py build     write core/MANIFEST.sha256
  python manifest.py verify    compare the files with the manifest; exit 2 on any difference
"""
import os
import sys

import common

NAME = "MANIFEST.sha256"


def files(core=None):
    core = core or common.core_dir()
    out = []
    for base, dirs, names in os.walk(core):
        dirs[:] = sorted(d for d in dirs if d != "__pycache__")
        for n in sorted(names):
            if n == NAME or n.endswith(".pyc") or n.endswith(".tmp"):
                continue
            full = os.path.join(base, n)
            out.append(os.path.relpath(full, core).replace(os.sep, "/"))
    return out


def build(core=None):
    core = core or common.core_dir()
    lines = ["%s  %s" % (common.sha256_file(os.path.join(core, rel)), rel) for rel in files(core)]
    with open(os.path.join(core, NAME), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    return len(lines)


def verify(core=None):
    core = core or common.core_dir()
    path = os.path.join(core, NAME)
    if not os.path.exists(path):
        return False, ["manifest is missing"]
    want = {}
    for line in open(path, encoding="utf-8"):
        line = line.rstrip("\n")
        if line:
            digest, rel = line.split("  ", 1)
            want[rel] = digest
    problems = []
    have = set(files(core))
    for rel, digest in want.items():
        if rel not in have:
            problems.append("missing: " + rel)
        elif common.sha256_file(os.path.join(core, rel)) != digest:
            problems.append("changed: " + rel)
    for rel in sorted(have - set(want)):
        problems.append("not in manifest: " + rel)
    return (not problems), problems


if __name__ == "__main__":
    cmd = sys.argv[1] if len(sys.argv) > 1 else "verify"
    if cmd == "build":
        print("manifest written: %d files" % build())
    else:
        ok, problems = verify()
        print("manifest ok" if ok else "\n".join(problems))
        sys.exit(0 if ok else 2)
