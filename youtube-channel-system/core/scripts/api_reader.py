"""Reading through the YouTube Analytics API (access path "api"; procedure reading/api.md).

The owner creates the access themselves and keeps it: an OAuth access token with the read-only scope
https://www.googleapis.com/auth/yt-analytics.readonly, put in the environment variable YT_ACCESS_TOKEN (or in a
file the owner names in permissions.json "api_token_file"). The system never asks for it, never types it and
never writes it anywhere (prompt A3).

What the Analytics API gives per video: views, watch time, average view duration and percentage, likes,
comments, shares, subscribers gained and lost. Impressions and click-through rate are not in it: they come from
the Reporting API's reach report, or from the browser path; until then gate 2 is not measured on this path.

  python api_reader.py video ID --since 2026-11-20 [--channel DIR]    read one video and take the reading
  python api_reader.py check                                           is the API path ready (token present)
"""
import json
import os
import sys
import urllib.parse
import urllib.request

import common

ENDPOINT = "https://youtubeanalytics.googleapis.com/v2/reports"
METRICS = ["views", "estimatedMinutesWatched", "averageViewDuration", "averageViewPercentage", "likes", "comments",
           "shares", "subscribersGained", "subscribersLost"]


def token(channel=None):
    t = os.environ.get("YT_ACCESS_TOKEN")
    if t:
        return t.strip()
    perms = common.read_json(os.path.join(common.channel_dir(channel), "permissions.json"), {}) or {}
    f = perms.get("api_token_file")
    if f and os.path.exists(os.path.expanduser(f)):
        return open(os.path.expanduser(f), encoding="utf-8").read().strip()
    return None


def ready(channel=None):
    perms = common.read_json(os.path.join(common.channel_dir(channel), "permissions.json"), {}) or {}
    why = []
    if perms.get("access_path") not in ("api", "both"):
        why.append("the access path is not the API (permissions.json access_path)")
    if not token(channel):
        why.append("no access token: the owner puts it in YT_ACCESS_TOKEN or in the file named in api_token_file")
    return (not why), why


def query(video_id, start, end, tok, opener=urllib.request.urlopen):
    params = {"ids": "channel==MINE", "startDate": start, "endDate": end, "metrics": ",".join(METRICS),
              "filters": "video==%s" % video_id}
    req = urllib.request.Request(ENDPOINT + "?" + urllib.parse.urlencode(params), headers={"Authorization": "Bearer " + tok})
    with opener(req) as r:
        return json.loads(r.read().decode("utf-8"))


def to_video(resp, video_id):
    """One API response into the video shape of reading.py."""
    heads = [h["name"] for h in resp.get("columnHeaders") or []]
    rows = resp.get("rows") or []
    if not rows:
        return {"video_id": video_id, "format": "long"}
    row = dict(zip(heads, rows[0]))
    v = {"video_id": video_id, "format": "long"}
    if "views" in row: v["views"] = row["views"]
    if "estimatedMinutesWatched" in row: v["watch_hours"] = round(row["estimatedMinutesWatched"] / 60.0, 1)
    if "averageViewDuration" in row: v["avg_view_duration_s"] = row["averageViewDuration"]
    if "averageViewPercentage" in row: v["avg_percent_viewed"] = round(row["averageViewPercentage"], 1)
    for k in ("likes", "comments", "shares"):
        if k in row: v[k] = row[k]
    if "subscribersGained" in row and "subscribersLost" in row:
        v["subscribers"] = row["subscribersGained"] - row["subscribersLost"]
    return v


def read_video(video_id, start, end, channel=None, opener=urllib.request.urlopen, now=None):
    import reading
    ok, why = ready(channel)
    if not ok:
        return {"ok": False, "refused": "; ".join(why)}
    ch = common.channel_dir(channel)
    resp = query(video_id, start, end, token(channel), opener)
    chj = common.read_json(os.path.join(ch, "channel.json"), {}) or {}
    raw = {"channel_id": chj.get("channel_id"), "time_read": now or common.now_iso(), "path": "api", "period": "since published",
           "source_note": "YouTube Analytics API v2 reports (%s to %s)" % (start, end), "videos": [to_video(resp, video_id)]}
    return reading.take(raw, ch)


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a or a[0] == "check":
        ok, why = ready()
        print("API path ready." if ok else "API path not ready: " + "; ".join(why))
        sys.exit(0 if ok else 1)
    vid = a[1]
    since = a[a.index("--since") + 1]
    print(json.dumps(read_video(vid, since, common.now_iso()[:10], a[a.index("--channel") + 1] if "--channel" in a else None), ensure_ascii=False, indent=2))
