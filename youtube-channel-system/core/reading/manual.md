# Reading the channel by hand (manual mode, step ST6; access path "manual")

For an owner who does not connect the browser or the API. The owner sends files; the system checks them exactly as it checks a browser reading. Never ask for a password, a code or access to the account.

## 1. The whole channel at once: the Studio table export (audit, quarterly review, a long history)
1. Ask the owner to open YouTube Studio > Analytics > Advanced mode, choose the period "Lifetime" (or the period you need), keep the table by "Content" (one row per video), and use "Export current view" > ".csv". The file is usually called "Table data.csv". Ask them to send it. Ask them also which period they chose: the file does not say.
1a. Ask for today's subscriber count, the number on the Studio dashboard, and record it: `python core/scripts/audit.py now subscribers <number> --quote "<their words>"`. The table's subscriber total is subscribers gained in the chosen period, not today's count; never say "you have N subscribers" from the table.
2. Run `python core/scripts/audit.py export "<file>" --lang <language of their Studio> --period "<the period they chose>"`. Without `--period` the period is "not stated", and the report says so. One file gives every video; 300 videos take no longer than 3.
3. If their Studio is not in English, the column names differ. Show the English names from `EXPORT_HEADERS` in `core/scripts/audit.py`, ask once which column is which, write the answer to `channel/export-headers.json`, and pass it as the header map. Numbers are read for the Studio's language (3.428 is three thousand four hundred and twenty-eight in Spanish and Latvian; 54,7 is fifty-four point seven).
4. The audit refuses a file whose videos do not add up to its Total row and says why. Ask for a new export; do not repair numbers by hand. When the click-through rate of the Total row and of the videos together differ, the report says so: ask whether rows are missing.

## 2. One video after publishing (48 hours, 7, 14, 28 days)
5. Ask for four screenshots of the video's analytics, period "Since published", with the date and time visible: Reach (impressions, click-through rate, and the traffic source table), Engagement (the retention chart with average view duration and average percentage viewed), Audience (unique viewers, returning viewers), Overview. For a Short: Reach with "Shown in feed" and "Viewed (vs. swiped away)".
6. Read the numbers into the JSON shape at the top of `core/scripts/reading.py` with `"path": "manual"`, then run `python core/scripts/reading.py take <file>`. A screenshot without the period, the video or the date is refused with the reason, and you ask for that screenshot again.
7. The retention chart in a screenshot is read at the marked points only (0:30, 1:00, 2:00 and the end); write them as [seconds, percent] with the note "read from a screenshot, +-2 points".

## 3. What the manual path cannot do
- No reading while the owner is away; every reading waits for their files (the reading is moved, not lost, FB1a).
- Retention by line is coarser than in the browser path, so problem lines are found only when the loss is large.
