"""Publishing (module M5, process PB): the package, its check, the owner's yes, the record.

The package of one video lives in videos/<id>/publish.json:
  {"video_file": "final.mp4", "thumbnail": "thumb.png", "captions": "captions.srt",
   "title": "...", "description": "...", "tags": ["..."], "playlist": "...", "category": "Education",
   "language": "en", "visibility": "public" | "unlisted" | "private", "publish_at": "2026-12-01T09:00:00-05:00",
   "made_for_kids": false, "altered_or_synthetic": true, "end_screen": "...", "cards": ["..."]}
File paths are relative to videos/<id>/.

  python publish.py check --video ID      every rule of the package; exit 0 only when all hold
  python publish.py record --video ID --url URL [--by-owner]   after the publication: register, journal, readings

Publishing is optional (Martin 2026-11-28 16:14): the system always prepares and checks the package, but
uploads only when the production profile gives "publishing" to the system and the journal holds the owner's
DECISION for this video in their own words (prompt A1, GATE 5); the upload is private unless that decision names
another visibility. Otherwise the checked package is handed to the owner, who uploads it, and `record --by-owner`
writes the record afterwards.
"""
import json
import os
import re
import struct
import sys

import channel_profile
import chapters
import checks
import common
import journal

TITLE_MAX = 100            # YouTube: a title has at most 100 characters
DESCRIPTION_MAX = 5000     # YouTube: a description has at most 5000 characters
TAGS_MAX = 500             # YouTube: tags together at most 500 characters
THUMB_MAX_BYTES = 2 * 1024 * 1024
THUMB_SIZE = (1280, 720)
CHAPTER_LINE = re.compile(r"^\s*((?:\d+:)?\d{1,2}:\d{2})\s+(.+)$")


def image_size(path):
    """(width, height) of a PNG or JPEG, read from its header with the standard library."""
    with open(path, "rb") as f:
        head = f.read(26)
        if head[:8] == b"\x89PNG\r\n\x1a\n":
            return struct.unpack(">II", head[16:24])
        if head[:2] == b"\xff\xd8":
            f.seek(2)
            while True:
                marker = f.read(2)
                if len(marker) < 2 or marker[0] != 0xFF:
                    return None
                ln = struct.unpack(">H", f.read(2))[0]
                if marker[1] in (0xC0, 0xC1, 0xC2):
                    f.read(1)
                    h, w = struct.unpack(">HH", f.read(4))
                    return (w, h)
                f.seek(ln - 2, 1)
    return None


def _secs(stamp):
    parts = [int(x) for x in stamp.split(":")]
    return parts[0] * 3600 + parts[1] * 60 + parts[2] if len(parts) == 3 else parts[0] * 60 + parts[1]


def description_chapters(text):
    return [{"start": _secs(m.group(1)), "title": m.group(2)} for m in (CHAPTER_LINE.match(l) for l in (text or "").splitlines()) if m]


def owner_yes(ch, video):
    """The owner's DECISION in their own words that names this video and publishing."""
    for e in reversed(journal.entries(ch)):
        if e.get("type") == "DECISION" and e.get("source") == "owner" and video in (e.get("text") or "") \
                and re.search(r"publish|public|schedule|public", (e.get("text") or "") + " " + (e.get("quote") or ""), re.I):
            return e
    return None


def check(video, channel=None):
    ch = common.channel_dir(channel)
    vdir = os.path.join(ch, "videos", video)
    pkg = common.read_json(os.path.join(vdir, "publish.json"))
    if pkg is None:
        return {"ok": False, "problems": ["videos/%s/publish.json does not exist: the package is not prepared" % video]}
    prof = channel_profile.get(ch)
    P = []
    for key in ("video_file", "thumbnail"):
        f = pkg.get(key)
        if not f or not os.path.exists(os.path.join(vdir, f)):
            P.append("%s is missing" % key)
    t = pkg.get("thumbnail")
    if t and os.path.exists(os.path.join(vdir, t)):
        if os.path.getsize(os.path.join(vdir, t)) > THUMB_MAX_BYTES:
            P.append("the thumbnail is larger than 2 MB")
        size = image_size(os.path.join(vdir, t))
        if size != THUMB_SIZE:
            P.append("the thumbnail is %s, it must be 1280x720" % (("%dx%d" % size) if size else "not a PNG or JPEG"))
    title, desc = pkg.get("title") or "", pkg.get("description") or ""
    if not title.strip():
        P.append("no title")
    if len(title) > TITLE_MAX:
        P.append("the title has %d characters (at most %d)" % (len(title), TITLE_MAX))
    if len(desc) > DESCRIPTION_MAX:
        P.append("the description has %d characters (at most %d)" % (len(desc), DESCRIPTION_MAX))
    if "<" in title + desc or ">" in title + desc:
        P.append("the title or description contains < or >, which YouTube does not accept")
    if len(",".join(pkg.get("tags") or [])) > TAGS_MAX:
        P.append("the tags have more than %d characters together" % TAGS_MAX)
    chs = description_chapters(desc)
    if chs:
        ok, pr = chapters.check({"duration_s": 10 ** 6, "segments": [{"start": c["start"], "end": c["start"] + 1, "text": c["title"]} for c in chs]},
                                {"chapters": chs})
        P += ["chapters: " + x for x in pr if "segment" not in x]
    kids = bool(prof.get("made_for_kids") or "children" in (prof.get("content") or []))
    if pkg.get("made_for_kids") is None:
        P.append("audience not set (made for kids or not)")
    elif bool(pkg["made_for_kids"]) != kids:
        P.append("audience: the package says made for kids = %s, the profile says %s" % (pkg["made_for_kids"], kids))
    if pkg.get("altered_or_synthetic") is None:
        P.append("altered or synthetic content not answered (a synthetic voice or realistic generated pictures need yes)")
    if pkg.get("visibility") not in ("public", "unlisted", "private"):
        P.append("visibility not set")
    areas = list(prof.get("content") or [])
    for f in checks.content_check(title + "\n" + desc, areas):
        if f["kind"] == "forbidden":
            P.append("content (%s): '%s' in the title or description" % (f["area"], f["text"]))
    package_ok = not P
    yes = owner_yes(ch, video)
    if "publishing" not in (prof.get("does") or []):
        P.append("the profile gives publishing to the owner: the system hands the checked package over and does not upload")
    if yes is None:
        P.append("no DECISION of the owner in their own words to publish %s in the journal" % video)
    return {"ok": not P, "package_ok": package_ok, "problems": P, "owner_yes": yes and {"n": yes["n"], "quote": yes.get("quote")}}


def record(video, url, channel=None, by_owner=False):
    """After the publication: by the system (needs everything of check) or by the owner by hand (needs the package)."""
    ch = common.channel_dir(channel)
    c = check(video, ch)
    if not (c["package_ok"] if by_owner else c["ok"]):
        raise ValueError("the package does not pass its check: " + "; ".join(c["problems"]))
    vdir = os.path.join(ch, "videos", video)
    rec = {"video": video, "url": url, "recorded": common.now_iso(), "package": common.read_json(os.path.join(vdir, "publish.json")),
           "owner_yes": c["owner_yes"], "uploaded_by": "owner" if by_owner else "system"}
    common.write_json(os.path.join(vdir, "publishing-record.json"), rec)
    sch_p = os.path.join(ch, "schedule.json")
    sch = common.read_json(sch_p, {"queue": []})
    sch.setdefault("queue", []).append({"event": "E_PUBLISHED", "video": video, "added": common.now_iso(), "why": "publishing record written (PB4); VC14 plans the readings"})
    common.write_json(sch_p, sch)
    journal.append("ACTION", ("The owner published %s (%s) by hand from the checked package" % (video, url)) if by_owner else
                   ("Published %s (%s) after the owner's decision n%s" % (video, url, c["owner_yes"]["n"])) +
                   "; publishing record written; readings queued.", channel=ch)
    return rec


if __name__ == "__main__":
    a = sys.argv[1:]
    vid = a[a.index("--video") + 1]
    if a[0] == "record":
        print(json.dumps(record(vid, a[a.index("--url") + 1], by_owner="--by-owner" in a), ensure_ascii=False, indent=2))
    else:
        r = check(vid)
        print(json.dumps(r, ensure_ascii=False, indent=2))
        sys.exit(0 if r["ok"] else 1)
