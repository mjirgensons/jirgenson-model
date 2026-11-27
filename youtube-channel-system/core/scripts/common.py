"""Shared helpers for the channel control system. Standard library only."""
import datetime
import hashlib
import json
import math
import os


def root():
    return os.path.abspath(os.path.join(os.path.dirname(__file__), "..", ".."))


def core_dir():
    return os.path.join(root(), "core")


def channel_dir(path=None):
    return os.path.abspath(path or os.environ.get("CHANNEL_DIR") or os.path.join(root(), "channel"))


def now():
    return datetime.datetime.now().astimezone()


def now_iso():
    return now().isoformat(timespec="seconds")


def read_json(path, default=None):
    if not os.path.exists(path):
        return default
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def write_json(path, obj):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    tmp = path + ".tmp"
    with open(tmp, "w", encoding="utf-8") as f:
        json.dump(obj, f, ensure_ascii=False, indent=2)
        f.write("\n")
    os.replace(tmp, path)


def sha256_file(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()


def sha256_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def ci95(share, n):
    """95% range of a share measured on n cases (canon 17.4). share is a fraction 0..1."""
    if n is None or share is None or n <= 0:
        return None
    # Wilson range: unlike p +/- 1.96*sqrt(p(1-p)/n) it does not collapse to a point when the share
    # is 0 or n is small (0 clicks from 46 impressions is not proof of a zero rate).
    z = 1.96
    denom = 1.0 + z * z / n
    centre = (share + z * z / (2.0 * n)) / denom
    half = z * math.sqrt(max(share * (1.0 - share), 0.0) / n + z * z / (4.0 * n * n)) / denom
    return (max(0.0, centre - half), min(1.0, centre + half))


def range_status(rng, threshold, higher_is_better=True):
    """passed / not passed only when the whole range lies on one side of the threshold."""
    if rng is None:
        return "not measured"
    lo, hi = rng
    if higher_is_better:
        if hi < threshold:
            return "not passed"
        if lo > threshold:
            return "passed"
    else:
        if lo > threshold:
            return "not passed"
        if hi < threshold:
            return "passed"
    return "not measured"
