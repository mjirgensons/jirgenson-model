"""Create the channel folder (step ST2). Idempotent: an existing file is never overwritten.

Defaults follow the rule "start from no": nothing is permitted, the autonomy level is observer,
no access path is chosen. Thresholds start as kit defaults, each with its source (canon A3.6).

  python init_channel.py [--language xx]
"""
import os
import sys

import catalog
import common
import journal

THRESHOLDS = [
    {"id": "exposure_low", "what": "Exposure: impressions against the channel's earlier videos at the same age", "value": 25.0, "unit": "% of their median; below it no gate is judged (canon 17.11)", "source": "assumption"},
    {"id": "exposure_min_videos", "what": "Exposure: earlier videos of the same format needed before a video may be called barely shown", "value": 3.0, "unit": "videos (Shorts and long videos are separate formats)", "source": "assumption"},
    {"id": "gate2_cause_min_intent", "what": "Gate 2, cause: impressions needed where viewers arrive with intent (search, channel page) before packaging and audience can be separated", "value": 30.0, "unit": "impressions", "source": "assumption"},
    {"id": "gate1_idea", "what": "Gate 1, idea", "value": "before publishing: at least one piece of demand evidence; after publishing: impressions below the median of the channel's recent videos once gates 2 to 5 are passed", "source": "own data"},
    {"id": "gate2_click", "what": "Gate 2, click", "value": 2.0, "unit": "% click-through rate", "source": "official", "note": "the platform's orientation: half of all channels and videos lie between 2% and 10%; replaced by the channel's own median per traffic source after 5 videos with enough data"},
    {"id": "gate2_short", "what": "Gate 2 for a Short: viewed (vs. swiped away) in the Shorts feed", "value": "the channel's own median of its Shorts; not judged before 5 Shorts with data", "source": "own data", "note": "the platform defines the metric (YouTube Help 9314355) but publishes no benchmark"},
    {"id": "gate3_promise", "what": "Gate 3, promise", "value": 2.0, "unit": "times the opening background loss, first 30 seconds", "source": "assumption"},
    {"id": "gate4_attention", "what": "Gate 4, attention", "value": 2.0, "unit": "times the background loss for a problem line; or average percent viewed below the channel median", "source": "own data"},
    {"id": "gate5_payoff", "what": "Gate 5, payoff", "value": "the promised answer is missing or comes after half of the viewers left; like rate below the channel median", "source": "assumption"},
    {"id": "gate6_more", "what": "Gate 6, more", "value": "end-screen clicks and returning viewers below the median of the channel's recent videos; not measured before 5 videos", "source": "own data"},
    {"id": "prod_read_rate", "what": "Production: reading speed of words on screen", "value": 3.0, "unit": "words a second", "source": "assumption", "note": "audit 2026-11-28: pictures changed every 5 s whatever was written on them"},
    {"id": "prod_read_margin", "what": "Production: time added to the reading time of an item", "value": 1.0, "unit": "seconds", "source": "assumption"},
    {"id": "prod_min_item", "what": "Production: shortest time any item stays on screen", "value": 4.0, "unit": "seconds", "source": "assumption"},
    {"id": "prod_quote_min", "what": "Production: shortest time of a quote card", "value": 6.0, "unit": "seconds", "source": "assumption"},
    {"id": "prod_key_min", "what": "Production: shortest time of a key line or a joke (with a music pause before a joke)", "value": 3.0, "unit": "seconds", "source": "assumption"},
    {"id": "prod_pace_min", "what": "Production: slowest speech pace", "value": 130.0, "unit": "words a minute (the channel's rules may set their own range)", "source": "assumption"},
    {"id": "prod_pace_max", "what": "Production: fastest speech pace", "value": 190.0, "unit": "words a minute (the channel's rules may set their own range)", "source": "assumption"},
    {"id": "prod_total_tolerance", "what": "Production: allowed difference between voice, plan and montage length", "value": 1.5, "unit": "seconds", "source": "assumption"},
    {"id": "prod_similarity_min", "what": "Production: how close the first and last frame of an animated clip must stay to the original picture", "value": 0.5, "unit": "SSIM (1 = the same picture)", "source": "assumption"},
    {"id": "prod_repairs", "what": "Production: repair attempts the system makes itself before the owner sees the errors", "value": 3.0, "unit": "attempts", "source": "assumption"},
    {"id": "sys_number_without_source", "what": "System: a number without a source", "value": "red on the first one", "source": "canon"},
    {"id": "sys_script_without_forecast", "what": "System: a script it wrote was published without a forecast written before", "value": "red on the first one", "source": "canon"},
    {"id": "sys_control_test", "what": "System: control test", "value": "red when any injected error is not caught", "source": "canon"},
    {"id": "sys_forecast_error", "what": "System: forecast error", "value": "red when it grows over 3 videos in a row", "source": "assumption"},
    {"id": "sys_forecast_hits", "what": "System: forecast hits", "value": "forecast range is 80%; after 10 forecasts: yellow at 6 hits or fewer of 10, red at 4 or fewer", "source": "assumption"},
    {"id": "sys_valid_readings", "what": "System: valid readings", "value": "yellow below 90%, red below 80% of the last 10 readings", "source": "assumption"},
    {"id": "sys_time_to_report", "what": "System: time to report", "value": "yellow when more than 48 hours pass from data to report", "source": "assumption"},
]

TERMS_VERSION = "2026-11-28"   # the version of DISCLAIMER.md the owner agrees to

SAMPLE = {"not_measured_below": 50, "drop15_from": 50, "drop10_from": 150, "compare_levels_from": 300,
          "cohort_verdict": 300, "review_after_videos": 3, "max_changes": 3, "max_rules": 12,
          "max_tests_per_script": 3, "anchor_max_age_hours": 6, "reading_attempts": 3}


def files(language, created):
    for t in THRESHOLDS:
        t.setdefault("status", "kit default")
        t.setdefault("date", created[:10])
        t.setdefault("approved_by", "not yet")
    return {
        "channel.json": {"created": created, "passport_version": 0, "mode": "steady",
                         "language_owner": language, "language_channel": "not set",
                         "canon": "JMC-1-YT v1.0", "channel_id": "not set", "channel_name": "not set",
                         "terms": {"version": TERMS_VERSION, "accepted": None},
                         "roles": {"script": "not chosen", "production": "not chosen"},
                         "profile": {"does": [], "formats": [], "budget": "not set", "tools": [], "face": None,
                                     "hours_per_week": None, "content": [], "made_for_kids": False, "studio_language": "not set"}},
        "permissions.json": {"read_channel": False, "analyze": False, "research_niche": False,
                             "advise": False, "write_script": False, "auto_readings": False,
                             "auto_sources": False, "autonomy": "observer",
                             "access_path": "not chosen", "access_ok": False},
        "thresholds.json": {"version": 0, "order_of_sources": ["canon", "official", "own data", "niche norm", "assumption"],
                            "sample": SAMPLE, "thresholds": THRESHOLDS},
        "schedule.json": {"queue": [], "waiting_owner": [], "active_process": None},
        "system.json": {"zone": "ok", "learning_paused": False, "control_test": None, "indicators": {}},
        "state.json": {"goals": [], "state": [], "error": [], "zones": {}, "gates_channel": "not measured", "frozen": False},
        "calibration.json": {"forecast_range_percent": 80, "base_values": {}, "hits": 0, "compared": 0},
        "learning-pending.json": {"items": []},
        "skills.json": {"zones": []},
        "statistics.json": catalog.catalog(),
    }


TEXT_FILES = {
    "passport.md": "# Control passport\n\nVersion 0: not approved yet. Goals, order, zones, plans and mode enter here only after the owner approves them.\n",
    "passport-draft.md": "# Control passport, draft\n",
    "rules.md": ("Rules R0 | not approved yet\n\n"
                 "Empty at the start: the kit brings no craft rules of its own. Rules enter when the owner approves them: "
                 "learned from measured outlier videos of the niche (LN, grade C norm), the owner's own rules, "
                 "or advice from others as tests (C test). Every later change is made in a rules review and logged in rules-log.md.\n"
                 "Line format, one rule per line (readiness.py reads them): - [A, B, C norm or C test] (gate 1 to 6) text\n"),
    "rules-log.md": "# Rules log (append only)\n",
    "hypotheses.md": "# Hypotheses (append only)\n",
    "tests.md": "# Tests\n",
    "decisions.md": "# Owner's decisions (append only, in the owner's own words)\n",
    "readings.csv": "time_read,video_id,period,metric,value,unit,source,precision\n",
    "forecasts.jsonl": "",
    "state-history.jsonl": "",
    "learning-log.jsonl": "",
    os.path.join("videos", "registry.csv"): "video_id,title,status,rules_version,published,forecast_written\n",
    os.path.join("reports", ".keep"): "",
    os.path.join("niche", "norms.md"): ("# Niche norms\n\nVersion 0: empty until the niche research (NR) measures outlier videos. "
                                        "Each norm carries its basis (how many of how many videos). "
                                        "Line format: - [C norm] (gate 1 to 6) text (basis: k of n videos)\n"
                                        "A norm enters the rules only with the owner's yes (LN6) or in a rules review.\n"),
    os.path.join("skills", ".keep"): "",
}


def init(channel=None, language="not set"):
    ch = common.channel_dir(channel)
    created = common.now_iso()
    made = []
    os.makedirs(ch, exist_ok=True)
    for name, obj in files(language, created).items():
        p = os.path.join(ch, name)
        if not os.path.exists(p):
            common.write_json(p, obj)
            made.append(name)
    for name, text in TEXT_FILES.items():
        p = os.path.join(ch, name)
        if not os.path.exists(p):
            os.makedirs(os.path.dirname(p), exist_ok=True)
            with open(p, "w", encoding="utf-8") as f:
                f.write(text)
            made.append(name)
    if made:
        import anchor
        journal.append("ACTION", "Channel folder created: %d files. Nothing is permitted yet; autonomy level observer; no access path chosen." % len(made), channel=ch)
        anchor.build(ch)
    return made


def accept_terms(quote, channel=None):
    """The owner's agreement to DISCLAIMER.md, in their own words, before anything else is asked (step ST3a)."""
    import journal
    ch = common.channel_dir(channel)
    p = os.path.join(ch, "channel.json")
    cj = common.read_json(p)
    e = journal.append("DECISION", "The owner agrees to the terms and disclaimer (DISCLAIMER.md, version %s)." % TERMS_VERSION,
                       source="owner", quote=quote, channel=ch)
    cj["terms"] = {"version": TERMS_VERSION, "accepted": common.now_iso(), "journal_entry": e["n"]}
    common.write_json(p, cj)
    return cj["terms"]


if __name__ == "__main__":
    if "--accept-terms" in sys.argv:
        print(accept_terms(sys.argv[sys.argv.index("--accept-terms") + 1]))
        sys.exit(0)
    lang = "not set"
    if "--language" in sys.argv:
        lang = sys.argv[sys.argv.index("--language") + 1]
    made = init(language=lang)
    print("created %d files" % len(made) if made else "channel folder already exists; nothing changed")
