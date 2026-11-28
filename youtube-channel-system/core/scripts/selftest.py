"""Self-test of the kit (the owner's command "self-test"; run once at the first start).

Runs the whole chain on a throw-away channel folder, so the owner's own folder is never touched:
the kit files, the computer, the control test with planted errors, a new channel at 0%, a sample reading,
the gate diagnosis, the control function, the panel and the help, the content rules, a Short and a made for
kids video, the Studio table export, the publishing check. Each line passes or fails with the reason.

  python selftest.py          prints "Self-test: N of N passed" and exits 0 only when all pass
"""
import json
import os
import shutil
import sys
import tempfile

import audit
import channel_profile
import checks
import common
import control
import control_test
import gates
import init_channel
import manifest
import panel
import publish
import readiness
import reading
import setup_check


def run():
    R = []

    def t(name, cond, why=""):
        R.append((name, bool(cond), why))

    tmp = tempfile.mkdtemp(prefix="selftest-")
    try:
        t("kit files unchanged", manifest.verify(common.core_dir())[0], "unzip the kit again")
        t("Python is recent enough", sys.version_info >= (3, 8), "install Python 3.8 or newer")
        c = control_test.run()
        t("control test: every planted error is caught", c.get("ok"), "the system's own checks do not work")
        ch = os.path.join(tmp, "channel")
        init_channel.init(ch, "en")
        r0 = readiness.readiness(ch, write=False)
        t("a new channel starts at 0% and asks first for the terms or the permission", r0["percent"] == 0 and r0["next_owner"]["id"] in ("terms", "permissions"))
        pm = common.read_json(os.path.join(ch, "permissions.json")); pm.update({"read_channel": True, "analyze": True, "access_path": "manual", "access_ok": True})
        common.write_json(os.path.join(ch, "permissions.json"), pm)
        cj = common.read_json(os.path.join(ch, "channel.json")); cj["channel_id"] = "UCSELFTEST000000000000000"; common.write_json(os.path.join(ch, "channel.json"), cj)
        v = {"video_id": "SELFTEST001", "format": "long", "age_hours": 200, "impressions": 4000, "ctr": 1.0, "views": 60, "unique_viewers": 55,
             "avg_percent_viewed": 35.0, "watch_hours": 3.0, "retention": [[0, 100.0], [30, 50.0]]}
        rd = reading.take({"channel_id": "UCSELFTEST000000000000000", "time_read": "2026-11-28T12:00:00-05:00", "path": "manual",
                           "period": "since published", "videos": [v]}, ch)
        t("a sample reading is checked and written with its source", rd["ok"] and rd["rows_written"] >= 5)
        t("the gate diagnosis finds where the sample video stops", rd["videos"][0].get("first_not_passed") == 2, str(rd["videos"][0]))
        st = common.read_json(os.path.join(ch, "state.json"))
        st["goals"] = [{"id": "G1", "rank": 1, "set_by": "owner", "target": 10, "deadline": "2027-01-31", "direction": "up",
                        "measure": {"kind": "sum", "metric": "watch_hours", "videos": ["SELFTEST001"], "unit": "hours"}, "zones": {"red": 2, "yellow": 5, "exit_margin": 0.5}}]
        common.write_json(os.path.join(ch, "state.json"), st)
        control.update_state(ch)
        s1 = [x for x in common.read_json(os.path.join(ch, "state.json"))["state"] if x.get("goal") == "G1"]
        t("the control function computes the goal from the reading", s1 and s1[0].get("value") == 3.0, str(s1)[:120])
        pn = panel.panel(ch)
        t("the panel and the help open", "Goals:" in pn and "WHAT YOU CAN WRITE" in panel.help_text())
        t("content rules catch a promise of returns", len(checks.content_check("A risk-free way to get rich.", ["finance"])) == 3)
        gs = gates.diagnose({"video_id": "S", "format": "short", "viewed_share": 30, "shown_in_feed": 5000, "viewed_share_channel_median": 45, "unique_viewers": 900})
        t("a Short is judged by viewed vs. swiped away", gs["first_not_passed"] == 2)
        gk = gates.diagnose({"video_id": "K", "made_for_kids": True, "impressions": 5000, "ctr": 4.0, "unique_viewers": 400,
                             "more": {"videos_with_data": 8, "end_screen_shown": 100, "end_screen_clicks": 3, "channel_median_end_screen_rate": 5.0}})
        t("a made for kids video is not judged by end screens", gk["gates"]["6"]["status"] == "not measured")
        t("numbers in the owner's Studio language are read", audit.parse_number("3.428", "es") == 3428 and audit.parse_number("54,7", "lv") == 54.7)
        t("the time budget works", channel_profile.budget({"does": ["analysis"], "formats": ["long"], "hours_per_week": 2})["videos_per_week"] is not None)
        t("publishing refuses a video without the package and the owner's yes", not publish.check("SELFTEST001", ch)["ok"])
        t("the computer check runs", any(r[1].startswith("Python") for r in setup_check.computer(ch)))
    except Exception as e:      # a crash is a failed self-test, said plainly
        R.append(("the self-test ran to the end", False, "%s: %s" % (type(e).__name__, e)))
    finally:
        shutil.rmtree(tmp, ignore_errors=True)
    return R


if __name__ == "__main__":
    R = run()
    for name, ok, why in R:
        print("[%s] %s%s" % ("ok" if ok else "FAIL", name, "" if ok else ": " + why))
    passed = sum(1 for _, ok, _ in R if ok)
    print("\nSelf-test: %d of %d passed." % (passed, len(R)))
    sys.exit(0 if passed == len(R) else 1)
