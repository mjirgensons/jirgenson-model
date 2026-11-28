"""Set-up check: can this computer run the system, and can it run on a schedule without the owner's computer.

  python setup_check.py              the computer: Python, the kit files, the channel folder, ffmpeg
  python setup_check.py scheduled    a run on a schedule without the owner: API path, token, shared history

Every line says what is in order and, for what is not, the one thing to do next (core/setup.md).
"""
import os
import shutil
import subprocess
import sys

import common


def computer(channel=None):
    out = []
    ok_py = sys.version_info >= (3, 8)
    out.append((ok_py, "Python %d.%d" % sys.version_info[:2], "install Python 3.8 or newer from python.org (core/setup.md step 2)"))
    try:
        import manifest
        ok_m = manifest.verify(common.core_dir())[0]
    except Exception:
        ok_m = False
    out.append((ok_m, "kit files unchanged (manifest)", "unzip the kit again; a file of the kit was changed or is missing"))
    ch = common.channel_dir(channel)
    parent = ch if os.path.exists(ch) else os.path.dirname(ch)
    ok_w = os.access(parent, os.W_OK)
    out.append((ok_w, "the channel folder can be written (%s)" % ch, "move the kit to a folder of your own, for example Documents"))
    ff = shutil.which("ffmpeg") is not None
    out.append((ff, "ffmpeg (optional: audio length and clip checks in production)", "only needed when the system makes your videos: core/setup.md step 4"))
    return out


def scheduled(channel=None):
    import api_reader
    ch = common.channel_dir(channel)
    out = []
    ok, why = api_reader.ready(ch)
    out.append((ok, "the API path is ready", "; ".join(why) + " (reading/api.md)"))
    chj = common.read_json(os.path.join(ch, "channel.json"), {}) or {}
    shared = bool(chj.get("shared_history"))
    git_ok = False
    if shared:
        r = subprocess.run(["git", "-C", ch, "rev-parse", "--is-inside-work-tree"], capture_output=True, text=True)
        git_ok = r.returncode == 0 and r.stdout.strip() == "true"
    out.append((shared and git_ok, "the channel folder is in a private git repository with shared history",
                "put the channel folder in a private repository and set shared_history in channel.json (reading/cloud.md)"))
    return out


def say(rows):
    return "\n".join(("[ok]   " if ok else "[todo] ") + what + ("" if ok else ": " + todo) for ok, what, todo in rows)


if __name__ == "__main__":
    rows = scheduled() if len(sys.argv) > 1 and sys.argv[1] == "scheduled" else computer()
    print(say(rows))
    sys.exit(0 if all(r[0] for r in rows if "optional" not in r[1]) else 1)
