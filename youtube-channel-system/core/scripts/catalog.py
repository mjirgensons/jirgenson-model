"""Statistics catalog (variable statistikas_katalogs, file statistics.json; steps FB3, EC4, SL1).

Every indicator the system reads: what it means, where it is read in each access path, the period,
the precision, which gate it serves. A field read from the channel that is not in the catalog is kept
raw and queued for learning (event E_UNKNOWN_INDICATOR); it is never interpreted from memory.

Platform facts here were checked on YouTube Help on the date in "checked". They change: the learning
process re-checks them on its schedule.
"""

CHECKED = "2026-11-26"
SOURCES = {
    "views": "https://support.google.com/youtube/answer/2991785",
    "engagement": "https://support.google.com/youtube/answer/9313698",
    "unique": "https://support.google.com/youtube/answer/7577916",
    "impressions": "https://support.google.com/youtube/answer/7628154",
    "reach": "https://support.google.com/youtube/answer/9314355",
    "kids": "https://support.google.com/youtube/answer/9632097",
}

# id, definition, browser (YouTube Studio), api (YouTube Analytics or Reporting API), unit, precision, gates, source key
INDICATORS = [
    ("impressions", "Thumbnail impressions: times the thumbnail was shown on YouTube", "Advanced mode > Traffic source: Thumbnail impressions (row Total)", "Reporting API channel_reach_basic_a1: video_thumbnail_impressions", "count", "exact as shown; '3.4k' style values must be read from the table, not the card", [1, 2], "impressions"),
    ("ctr", "Thumbnail click-through rate: views from impressions / impressions", "Advanced mode > Traffic source: Thumbnail click-through rate (row Total)", "Reporting API channel_reach_basic_a1: video_thumbnail_impressions_ctr", "percent", "one decimal as shown; uncertainty from impressions (Wilson range)", [2], "impressions"),
    ("traffic", "Impressions, click-through rate, views and average view duration per traffic source", "Advanced mode > Report 'Traffic source', period Since published", "Reporting API channel_reach_combined_a1 (by traffic source)", "table", "rows must add up to the total", [2], "impressions"),
    ("suggesting_videos", "Videos next to which this video was suggested, share of suggested views", "Insights > Reach > 'Content suggesting this video'", "Analytics API dimension insightTrafficSourceDetail with insightTrafficSourceType=RELATED_VIDEO", "list", "only the top rows are shown", [2], "impressions"),
    ("views", "Views: counted the moment playback starts (all formats, since August 2026)", "Advanced mode > Traffic source: Views (row Total)", "Analytics API views", "count", "exact", [2], "views"),
    ("engaged_views", "Engaged views: viewers who stayed past the first seconds; average view duration is computed from these", "not shown as a total in Studio; do not use 'Engaged views from impressions' here", "Analytics API engagedViews", "count", "exact", [3], "engagement"),
    ("engaged_views_from_impressions", "Engaged views that came from a thumbnail impression (a part of engaged views)", "Insights > Reach > 'How impressions lead to watch time'", "not checked yet", "count", "exact", [2, 3], "engagement"),
    ("unique_viewers", "Estimated individual viewers in the period (up to 90 days)", "Insights > Audience: Unique viewers", "Analytics API uniqueViewers (not for every report)", "count", "estimate", [3, 4, 5], "unique"),
    ("avg_view_duration_s", "Average view duration, from engaged views", "Advanced mode > Traffic source: Average view duration (row Total)", "Analytics API averageViewDuration", "seconds", "one second", [4], "engagement"),
    ("avg_percent_viewed", "Average percentage of the video viewed", "Advanced mode > Audience retention: Average percentage viewed", "Analytics API averageViewPercentage", "percent", "one decimal", [4], "engagement"),
    ("watch_hours", "Watch time in hours", "Advanced mode > Traffic source: Watch time (hours) (row Total)", "Analytics API estimatedMinutesWatched / 60", "hours", "one decimal as shown", [4], "engagement"),
    ("retention", "Share of viewers still watching at each moment", "Advanced mode > Report 'Audience retention' (hover the chart; procedure reading/browser.md step 6)", "Analytics API audienceWatchRatio by elapsedVideoTimeRatio", "percent by second", "about +-1 point read from the chart; sample = unique viewers", [3, 4, 5], "engagement"),
    ("likes", "Likes", "Insights > Engagement: Likes", "Analytics API likes", "count", "exact", [5], "views"),
    ("comments", "Comments", "Insights > Engagement: Comments", "Analytics API comments", "count", "exact", [5], "views"),
    ("shares", "Shares", "Insights > Engagement: Shares", "Analytics API shares", "count", "exact", [5, 6], "views"),
    ("subscribers", "Subscribers gained minus lost from this video", "Insights > Audience: Subscribers", "Analytics API subscribersGained - subscribersLost", "count", "exact", [6], "views"),
    ("end_screen_clicks", "End-screen element clicks", "Advanced mode > metric 'End screen element clicks'", "Reporting API channel_end_screens_a2", "count", "exact", [6], "views"),
    ("returning_viewers", "Returning viewers", "Insights > Audience > Watch behaviour", "not available in the API", "share", "'Not enough data' below the platform's minimum", [6], "unique"),
    ("first_24h", "Each video's views, impressions and click-through rate in its first 24 hours, 7 or 28 days", "Advanced mode > Report 'Video performance in first 24 hours'", "Analytics API with a day filter per video", "table", "compare only videos of the same format (long videos with long videos, Shorts with Shorts)", [1], "impressions"),
    ("shown_in_feed", "Shorts: times the Short was shown in the Shorts feed", "Insights > Reach (Shorts): Shown in feed", "not checked yet", "count", "exact", [2], "reach"),
    ("viewed_share", "Shorts: viewed (vs. swiped away), the percentage of times viewers viewed the Short instead of swiping away", "Insights > Reach (Shorts): How many chose to view / Viewed (vs. swiped away)", "not checked yet", "percent", "one decimal", [2], "reach"),
    ("made_for_kids", "Set as made for kids: comments, notifications, cards and end screens, save to playlist and autoplay on home are not available", "Video details > Audience", "Data API status.madeForKids", "label", "exact", [5, 6], "kids"),
    ("format", "Long video or Short", "Content > tab 'Videos' or 'Shorts'", "Data API contentDetails.duration (Shorts are vertical and at most 3 minutes)", "label", "exact", [1, 2], "views"),
]


def catalog():
    return {"checked": CHECKED, "sources": SOURCES,
            "indicators": [{"id": i, "definition": d, "browser": b, "api": a, "unit": u, "precision": p, "gates": g, "source": SOURCES[k]}
                           for i, d, b, a, u, p, g, k in INDICATORS]}


def known_ids():
    return {i[0] for i in INDICATORS}
