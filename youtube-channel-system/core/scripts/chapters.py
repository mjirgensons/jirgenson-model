"""Chapters and clips from a recorded video (profile format "recorded"; step VC5a).

For a podcast, an interview or any recorded material there is no script: the owner gives the transcript with
times, the assistant proposes chapters and clips, and this script checks the proposal against the transcript.
Nothing is placed where the transcript has no words, and every clip's text is the transcript's own text.

  transcript.json: {"duration_s": 5400, "segments": [{"start": 0.0, "end": 6.2, "text": "..."}, ...]}
  proposal.json:   {"chapters": [{"start": 0, "title": "..."}, ...],
                    "clips": [{"start": 812.4, "end": 851.0, "title": "...", "format": "short"}, ...]}

  python chapters.py check transcript.json proposal.json      exit 0 when everything holds
  python chapters.py description transcript.json proposal.json   the chapter lines for the description
"""
import json
import sys

MIN_CHAPTERS = 3          # YouTube Help: the first chapter at 0:00, at least three, each at least 10 seconds
MIN_CHAPTER_S = 10
CLIP_MIN_S = 15
SHORT_MAX_S = 180          # a Short is at most 3 minutes
CLIP_MAX_S = 60            # a clip for other places: at most a minute unless the owner sets otherwise
BOUNDARY_S = 1.0           # a start or end may sit up to 1 s from a segment boundary


def stamp(sec):
    sec = int(round(sec))
    h, m, s = sec // 3600, (sec % 3600) // 60, sec % 60
    return "%d:%02d:%02d" % (h, m, s) if h else "%d:%02d" % (m, s)


def _near_boundary(t, segs, which):
    return any(abs(t - s[which]) <= BOUNDARY_S for s in segs)


def check(transcript, proposal):
    segs = sorted(transcript.get("segments") or [], key=lambda s: s["start"])
    dur = transcript.get("duration_s") or (segs[-1]["end"] if segs else 0)
    problems = []
    if not segs:
        return False, ["the transcript has no segments with times"]
    ch = sorted(proposal.get("chapters") or [], key=lambda c: c["start"])
    if len(ch) < MIN_CHAPTERS:
        problems.append("%d chapters; at least %d are needed" % (len(ch), MIN_CHAPTERS))
    if ch and ch[0]["start"] != 0:
        problems.append("the first chapter must start at 0:00")
    for a, b in zip(ch, ch[1:] + [{"start": dur}]):
        if b["start"] - a["start"] < MIN_CHAPTER_S:
            problems.append("chapter '%s' at %s is shorter than %d seconds" % (a.get("title"), stamp(a["start"]), MIN_CHAPTER_S))
        if a["start"] > 0 and not _near_boundary(a["start"], segs, "start"):
            problems.append("chapter '%s' at %s does not start where the transcript starts a segment" % (a.get("title"), stamp(a["start"])))
        if not (a.get("title") or "").strip():
            problems.append("a chapter at %s has no title" % stamp(a["start"]))
    for c in proposal.get("clips") or []:
        length = c["end"] - c["start"]
        cap = SHORT_MAX_S if c.get("format") == "short" else CLIP_MAX_S
        if length < CLIP_MIN_S or length > cap:
            problems.append("clip '%s' is %.0f s; it must be %d to %d s" % (c.get("title"), length, CLIP_MIN_S, cap))
        if c["start"] < 0 or c["end"] > dur:
            problems.append("clip '%s' lies outside the recording" % c.get("title"))
        if not _near_boundary(c["start"], segs, "start") or not _near_boundary(c["end"], segs, "end"):
            problems.append("clip '%s' does not start and end on transcript segment boundaries" % c.get("title"))
        if not any(s["start"] < c["end"] and s["end"] > c["start"] and s["text"].strip() for s in segs):
            problems.append("clip '%s' has no words in the transcript" % c.get("title"))
    return (not problems), problems


def clip_text(transcript, clip):
    return " ".join(s["text"].strip() for s in transcript["segments"] if s["start"] >= clip["start"] - BOUNDARY_S and s["end"] <= clip["end"] + BOUNDARY_S)


def description(proposal):
    return "\n".join("%s %s" % (stamp(c["start"]), c["title"].strip()) for c in sorted(proposal["chapters"], key=lambda c: c["start"]))


if __name__ == "__main__":
    cmd, tp, pp = sys.argv[1], sys.argv[2], sys.argv[3]
    t = json.load(open(tp, encoding="utf-8"))
    p = json.load(open(pp, encoding="utf-8"))
    if cmd == "description":
        print(description(p))
    else:
        ok, pr = check(t, p)
        print(json.dumps({"ok": ok, "problems": pr, "clips": [{"title": c.get("title"), "text": clip_text(t, c)} for c in p.get("clips") or []]}, ensure_ascii=False, indent=2))
        sys.exit(0 if ok else 1)
