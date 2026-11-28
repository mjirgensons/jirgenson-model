"""Production checks (module M4, process VP). Each check measures; none of them only looks for a file.

The audit of 2026-11-28 found that "checked" meant "the file exists": pictures changed every 5 s whatever
was written on them, the voice ran faster than planned, the music was mixed with other settings than the
skill's, 5 of 12 animated clips drifted from the original caricature, and a real person on screen had no
caption. These checks turn those rules into numbers. Files of one video live in channel/videos/<id>/:

  visual_plan.json   {"items": [{"line": 1, "kind": "text|quote|caricature|diagram|footage|person|title|end",
                       "on_screen": "words that must be read", "planned_s": 5.0, "key": false, "joke": false,
                       "music_pause": false, "person": {"name": "...", "role": "..."}, "min_s": null}],
                      "script_words": 520}
  voice.json         {"file": "voice.wav", "words": 520, "duration_s": 171.0}
  music.json         {"track": "...", "artist": "...", "licence": "...", "credit": "...", "skill": "music",
                      "settings": {...}, "loop": {"length_s": 103.0, "crossfade_s": 4.0, "overlap_s": 0}}
  animation.json     {"clips": [{"id": "c1", "picture": "pictures/p1.png", "clip": "clips/c1.mp4",
                       "comparison": "clips/c1_compare.png", "similarity": {"first": 0.81, "last": 0.64},
                       "forbidden": [{"motion": "the gun fires", "present": false}]}]}
  montage.json       {"timeline": [{"item": 1, "start": 0.0, "end": 5.2, "kind": "...", "on_screen": "...",
                       "person": {...}, "key": false, "joke": false, "music_pause": false}],
                      "voice_duration_s": 171.0, "sample": "sample.mp4", "render": "render.mp4",
                      "drawn_end_screen_buttons": false, "music_settings": {...}}
  packaging.json     {"promise": "...", "concepts": [{"idea": "...", "why": "..."}],
                      "candidates": [{"file": "...", "title": "...", "text_on_image": "...", "small": "..."}],
                      "competitors_grid": "..."}
  checks.json        written by this script: the result of every check with its attempt number

  python production.py plan|voice|music|animation|montage|package --video ID
  python production.py frames --video ID --clip ID      first and last frame next to the original, with a
                                                        similarity score (needs ffmpeg)
  python production.py show --video ID                  the show gate (step VP17)

Thresholds come from channel/thresholds.json (ids prod_*); an item may carry its own "min_s" only when the
video decisions say so. Exit 0: passed; 1: not passed; 2: cannot check (a file is missing).
"""
import json
import os
import re
import shutil
import subprocess
import sys

import common
import journal

DEFAULTS = {"prod_read_rate": 3.0, "prod_read_margin": 1.0, "prod_min_item": 4.0, "prod_quote_min": 6.0,
            "prod_key_min": 3.0, "prod_pace_min": 130.0, "prod_pace_max": 190.0, "prod_total_tolerance": 1.5,
            "prod_similarity_min": 0.5, "prod_repairs": 3.0}
CHECKS = ("plan", "voice", "music", "animation", "montage", "package")
SHOW_NEEDS = ("plan", "voice", "music", "animation", "montage")
STOP = {"the", "a", "an", "of", "to", "and", "or", "in", "on", "is", "it", "your", "you", "for", "how", "why", "this", "that", "with", "be", "are"}


def thresholds(ch):
    t = dict(DEFAULTS)
    thr = common.read_json(os.path.join(ch, "thresholds.json"), {}) or {}
    for x in thr.get("thresholds", []):
        if x.get("id") in t and isinstance(x.get("value"), (int, float)):
            t[x["id"]] = float(x["value"])
    return t


def vdir(ch, video):
    return os.path.join(ch, "videos", video)


def load(ch, video, name):
    return common.read_json(os.path.join(vdir(ch, video), name))


def words(text):
    return len(re.findall(r"[\w'’%-]+", text or ""))


def required_s(item, t):
    """Shortest time an item may stay on screen."""
    need = max(t["prod_min_item"], words(item.get("on_screen")) / t["prod_read_rate"] + t["prod_read_margin"])
    if item.get("kind") == "quote":
        need = max(need, t["prod_quote_min"])
    if item.get("key") or item.get("joke"):
        need = max(need, t["prod_key_min"])
    if item.get("min_s"):
        need = max(need, float(item["min_s"]))
    return round(need, 1)


def person_problem(item):
    p = item.get("person")
    if item.get("kind") == "person" and not p:
        return "a real person on screen without a caption (name and role)"
    if p and not ((p.get("name") or "").strip() and (p.get("role") or "").strip()):
        return "the caption of %s needs both name and role" % ((p.get("name") or "a real person").strip() or "a real person")
    return None


def items_check(items, t, dur_key):
    errors, rows = [], []
    for i, it in enumerate(items, 1):
        label = "item %s (line %s, %s)" % (it.get("item", i), it.get("line", "?"), it.get("kind", "?"))
        dur = float(it["end"]) - float(it["start"]) if dur_key == "timeline" else float(it.get("planned_s") or 0)
        need = required_s(it, t)
        rows.append({"item": it.get("item", i), "seconds": round(dur, 1), "required": need, "words": words(it.get("on_screen"))})
        if dur + 0.05 < need:
            errors.append("%s is on screen %.1f s, needs at least %.1f s (%d words on screen)" % (label, dur, need, words(it.get("on_screen"))))
        if it.get("joke") and not it.get("music_pause"):
            errors.append("%s is a joke without a music pause before it" % label)
        pp = person_problem(it)
        if pp:
            errors.append("%s: %s" % (label, pp))
    return errors, rows


def check_plan(ch, video, t):
    plan = load(ch, video, "visual_plan.json")
    if not plan or not plan.get("items"):
        return None, ["visual_plan.json is missing or has no items"], {}
    errors, rows = items_check(plan["items"], t, "plan")
    total = sum(float(i.get("planned_s") or 0) for i in plan["items"])
    m = {"items": len(plan["items"]), "planned_total_s": round(total, 1), "items_under_required": len([e for e in errors if "needs at least" in e])}
    sw = plan.get("script_words")
    if sw:
        lo, hi = sw / t["prod_pace_max"] * 60.0, sw / t["prod_pace_min"] * 60.0
        m.update(voice_range_s=[round(lo, 1), round(hi, 1)])
        if total < lo - t["prod_total_tolerance"]:
            errors.append("the plan lasts %.1f s, but %d words need at least %.1f s even at %d words a minute" % (total, sw, lo, t["prod_pace_max"]))
        if total > hi + t["prod_total_tolerance"]:
            errors.append("the plan lasts %.1f s, longer than %d words need at %d words a minute (%.1f s)" % (total, sw, t["prod_pace_min"], hi))
    return not errors, errors, m


def probe_duration(path):
    if not path or not os.path.exists(path) or not shutil.which("ffprobe"):
        return None
    r = subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "default=nw=1:nk=1", path], capture_output=True, text=True)
    try:
        return float(r.stdout.strip())
    except ValueError:
        return None


def check_voice(ch, video, t):
    v = load(ch, video, "voice.json")
    if not v:
        return None, ["voice.json is missing"], {}
    f = v.get("file")
    fp = os.path.join(vdir(ch, video), f) if f else None
    measured = probe_duration(fp)
    dur = measured if measured is not None else v.get("duration_s")
    if not dur or not v.get("words"):
        return None, ["voice.json needs words and the recording (or duration_s)"], {}
    wpm = v["words"] / (float(dur) / 60.0)
    m = {"duration_s": round(float(dur), 1), "measured_by": "ffprobe" if measured is not None else "voice.json (not measured by the script)", "words": v["words"], "words_per_minute": round(wpm, 1),
         "range": [t["prod_pace_min"], t["prod_pace_max"]]}
    errors = []
    if wpm > t["prod_pace_max"]:
        errors.append("the voice runs at %.0f words a minute, faster than %d" % (wpm, t["prod_pace_max"]))
    if wpm < t["prod_pace_min"]:
        errors.append("the voice runs at %.0f words a minute, slower than %d" % (wpm, t["prod_pace_min"]))
    plan = load(ch, video, "visual_plan.json") or {}
    total = sum(float(i.get("planned_s") or 0) for i in plan.get("items", []))
    if total:
        m["plan_total_s"] = round(total, 1)
        if abs(total - float(dur)) > max(t["prod_total_tolerance"], 0.05 * total):
            errors.append("the voice lasts %.1f s but the visual plan %.1f s: one of them must change before the montage" % (float(dur), total))
    return not errors, errors, m


def skill_settings(ch, name):
    p = os.path.join(ch, "skills", name + ".md")
    if not os.path.exists(p):
        return None
    m = re.search(r"```json\s*(\{.*?\})\s*```", open(p, encoding="utf-8").read(), re.S)
    return json.loads(m.group(1)).get("settings") if m else None


def check_music(ch, video, t):
    mu = load(ch, video, "music.json")
    if not mu:
        return None, ["music.json is missing"], {}
    errors = []
    for k in ("track", "licence", "credit"):
        if not (mu.get(k) or "").strip():
            errors.append("music.json has no %s" % k)
    want = skill_settings(ch, mu.get("skill") or "music")
    used = mu.get("settings") or {}
    m = {"track": mu.get("track"), "settings_used": used, "settings_in_skill": want}
    if want is None:
        m["note"] = "no channel skill with music settings: settings not compared"
    else:
        for k, v in want.items():
            if used.get(k) != v:
                errors.append("music setting %s is %s, the skill says %s" % (k, used.get(k), v))
    loop = mu.get("loop") or {}
    if loop and float(loop.get("overlap_s") or 0) > 0 and not float(loop.get("crossfade_s") or 0):
        errors.append("the music loop overlaps by %.1f s without a crossfade" % float(loop["overlap_s"]))
    return not errors, errors, m


def check_animation(ch, video, t):
    a = load(ch, video, "animation.json")
    if a is None:
        return None, ["animation.json is missing (write it with an empty clip list when the video has no animation)"], {}
    errors, low = [], []
    for c in a.get("clips", []):
        cid = c.get("id", "?")
        comp = c.get("comparison")
        if not comp or not os.path.exists(os.path.join(vdir(ch, video), comp)):
            errors.append("clip %s has no comparison of its first and last frame with the original picture" % cid)
        sim = c.get("similarity") or {}
        for end in ("first", "last"):
            if isinstance(sim.get(end), (int, float)) and sim[end] < t["prod_similarity_min"]:
                low.append(cid)
                errors.append("clip %s: the %s frame resembles the original only %.2f (minimum %.2f): it drifted" % (cid, end, sim[end], t["prod_similarity_min"]))
        for f in c.get("forbidden", []):
            if "present" not in f:
                errors.append("clip %s: forbidden motion '%s' is not checked" % (cid, f.get("motion")))
            elif f["present"]:
                errors.append("clip %s shows a forbidden motion: %s" % (cid, f.get("motion")))
    m = {"clips": len(a.get("clips", [])), "drifted": sorted(set(low))}
    return not errors, errors, m


def check_montage(ch, video, t):
    mo = load(ch, video, "montage.json")
    if not mo or not mo.get("timeline"):
        return None, ["montage.json is missing or has no timeline"], {}
    tl = mo["timeline"]
    errors, rows = items_check(tl, t, "timeline")
    for a, b in zip(tl, tl[1:]):
        if float(b["start"]) + 0.05 < float(a["end"]):
            errors.append("items %s and %s overlap" % (a.get("item"), b.get("item")))
    end = float(tl[-1]["end"])
    m = {"items": len(tl), "length_s": round(end, 1), "shortest_s": min(r["seconds"] for r in rows),
         "items_under_required": len([e for e in errors if "needs at least" in e])}
    plan = load(ch, video, "visual_plan.json") or {}
    if plan.get("items"):
        planned = {i.get("item", n): i for n, i in enumerate(plan["items"], 1)}
        missing = [k for k in planned if k not in {x.get("item") for x in tl}]
        if missing:
            errors.append("plan items missing from the montage: %s" % ", ".join(map(str, missing)))
    vd = mo.get("voice_duration_s") or (load(ch, video, "voice.json") or {}).get("duration_s")
    if vd and end + t["prod_total_tolerance"] < float(vd):  # the montage must carry the whole voice
        errors.append("the montage ends at %.1f s, before the voice (%.1f s)" % (end, float(vd)))
    if mo.get("drawn_end_screen_buttons"):
        errors.append("the end screen has drawn buttons; end screen elements are added in the platform")
    mu = load(ch, video, "music.json") or {}
    if mu.get("settings") and mo.get("music_settings") is not None and mo["music_settings"] != mu["settings"]:
        errors.append("the music in the montage is mixed with other settings than music.json")
    rd = probe_duration(os.path.join(vdir(ch, video), mo["render"])) if mo.get("render") else None
    if rd is not None:
        m["render_s"] = round(rd, 1)
        if abs(rd - end) > t["prod_total_tolerance"]:
            errors.append("the render lasts %.1f s, the timeline %.1f s" % (rd, end))
    return not errors, errors, m


def check_package(ch, video, t):
    pk = load(ch, video, "packaging.json")
    if not pk:
        return None, ["packaging.json is missing"], {}
    errors = []
    concepts = [c for c in pk.get("concepts", []) if (c.get("idea") or "").strip() and (c.get("why") or "").strip()]
    if not (pk.get("promise") or "").strip():
        errors.append("no promise written before the concepts")
    if len(concepts) < 10:
        errors.append("%d concepts with reasoning; 10 are needed before any picture" % len(concepts))
    for c in pk.get("candidates", []):
        title, img = c.get("title") or "", c.get("text_on_image") or ""
        if len(title) > 100:
            errors.append("title longer than 100 characters: %s" % title[:40])
        shared = {w for w in re.findall(r"[a-z']+", title.lower()) if w not in STOP} & {w for w in re.findall(r"[a-z']+", img.lower()) if w not in STOP}
        if img and len(shared) >= 2:
            errors.append("title and picture repeat the same words (%s): %s" % (", ".join(sorted(shared)), c.get("file")))
        if not c.get("small") or not os.path.exists(os.path.join(vdir(ch, video), c["small"])):
            errors.append("candidate %s has no small preview (as on a phone)" % c.get("file"))
    if not pk.get("competitors_grid") or not os.path.exists(os.path.join(vdir(ch, video), pk["competitors_grid"])):
        errors.append("no side by side comparison with the competitors' thumbnails")
    return not errors, errors, {"concepts": len(concepts), "candidates": len(pk.get("candidates", []))}


RUN = {"plan": check_plan, "voice": check_voice, "music": check_music, "animation": check_animation,
       "montage": check_montage, "package": check_package}


def record(ch, video, name, ok, errors, measured, t):
    p = os.path.join(vdir(ch, video), "checks.json")
    allc = common.read_json(p, {}) or {}
    prev = allc.get(name) or {}
    attempt = int(prev.get("attempt", 0)) + 1
    allc[name] = {"ok": ok, "attempt": attempt, "last_attempt": attempt >= int(t["prod_repairs"]), "time": common.now_iso(),
                  "errors": errors, "measured": measured}
    common.write_json(p, allc)
    journal.append("RESULT", "Production check %s for %s, attempt %d: %s%s." % (
        name, video, attempt, "passed" if ok else ("cannot check" if ok is None else "not passed"),
        "" if ok else ": " + "; ".join(errors[:4]) + (" (and %d more)" % (len(errors) - 4) if len(errors) > 4 else "")), channel=ch)
    return allc[name]


def run_check(name, video, channel=None):
    ch = common.channel_dir(channel)
    t = thresholds(ch)
    ok, errors, measured = RUN[name](ch, video, t)
    return record(ch, video, name, ok, errors, measured, t)


def show_gate(video, channel=None):
    """Step VP17: nothing is shown to the owner before the checks are written and passed; the errors of a
    check that did not pass after its last attempt go with the sample, never hidden."""
    ch = common.channel_dir(channel)
    allc = common.read_json(os.path.join(vdir(ch, video), "checks.json"), {}) or {}
    missing = [c for c in SHOW_NEEDS if c not in allc or allc[c].get("ok") is None]
    open_errors = {c: allc[c]["errors"] for c in SHOW_NEEDS if c in allc and allc[c].get("ok") is False}
    not_last = [c for c in open_errors if not allc[c].get("last_attempt")]
    if missing:
        verdict, ok = "not ready: checks missing (%s)" % ", ".join(missing), False
    elif not_last:
        verdict, ok = "not ready: %s not passed and attempts are left; repair first" % ", ".join(not_last), False
    elif open_errors:
        verdict, ok = "may be shown with the open errors listed", True
    else:
        verdict, ok = "all production checks passed", True
    summary = []
    for c in SHOW_NEEDS:
        if c in allc:
            x = allc[c]
            summary.append("%s: %s (attempt %d)%s" % (c, "passed" if x["ok"] else ("not passed" if x["ok"] is False else "cannot check"), x["attempt"],
                                                     "" if x["ok"] else ": " + "; ".join(x["errors"][:3])))
        else:
            summary.append("%s: not run" % c)
    journal.append("RESULT", "Show gate for %s: %s." % (video, verdict), channel=ch)
    return {"ok": ok, "verdict": verdict, "summary": summary, "open_errors": open_errors, "missing": missing}


def frames(video, clip_id, channel=None):
    """Writes the comparison of a clip's first and last frame with its original picture and the similarity
    (SSIM, 1 = the same picture) into animation.json. Needs ffmpeg; without it nothing is measured."""
    ch = common.channel_dir(channel)
    d = vdir(ch, video)
    a = load(ch, video, "animation.json") or {"clips": []}
    c = next((x for x in a["clips"] if x.get("id") == clip_id), None)
    if c is None:
        raise SystemExit("clip %s is not in animation.json" % clip_id)
    if not shutil.which("ffmpeg"):
        raise SystemExit("ffmpeg is not installed: the similarity is not measured; make the comparison picture by hand")
    pic, clip = os.path.join(d, c["picture"]), os.path.join(d, c["clip"])
    first, last = os.path.join(d, "clips", clip_id + "_first.png"), os.path.join(d, "clips", clip_id + "_last.png")
    os.makedirs(os.path.dirname(first), exist_ok=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", clip, "-frames:v", "1", first], check=True)
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-sseof", "-0.1", "-i", clip, "-frames:v", "1", "-update", "1", last], check=True)
    sim = {}
    for end, f in (("first", first), ("last", last)):
        r = subprocess.run(["ffmpeg", "-v", "info", "-i", f, "-i", pic, "-lavfi", "[1:v][0:v]scale2ref[ref][f];[f][ref]ssim", "-f", "null", "-"], capture_output=True, text=True)
        m = re.search(r"All:([0-9.]+)", r.stderr)
        sim[end] = round(float(m.group(1)), 3) if m else None
    comp = os.path.join("clips", clip_id + "_compare.png")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-i", pic, "-i", first, "-i", last, "-filter_complex",
                    "[1:v][0:v]scale2ref[a][o];[2:v][o]scale2ref[b][o2];[o2][a][b]hstack=inputs=3", os.path.join(d, comp)], check=True)
    c["comparison"], c["similarity"] = comp, sim
    common.write_json(os.path.join(d, "animation.json"), a)
    return c


if __name__ == "__main__":
    args = sys.argv[1:]
    if not args or "--video" not in args:
        print(__doc__)
        sys.exit(2)
    cmd, video = args[0], args[args.index("--video") + 1]
    if cmd == "show":
        r = show_gate(video)
        print(json.dumps(r, ensure_ascii=False, indent=2))
        sys.exit(0 if r["ok"] else 1)
    if cmd == "frames":
        print(json.dumps(frames(video, args[args.index("--clip") + 1]), ensure_ascii=False, indent=2))
        sys.exit(0)
    if cmd not in RUN:
        print("unknown check: %s (use %s, frames or show)" % (cmd, ", ".join(CHECKS)))
        sys.exit(2)
    r = run_check(cmd, video)
    print(json.dumps(r, ensure_ascii=False, indent=2))
    sys.exit(0 if r["ok"] else (2 if r["ok"] is None else 1))
