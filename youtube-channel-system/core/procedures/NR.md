# NR: Niche research

Finds the niche's outlier videos, measures their structure and packaging, assesses the niche's direction, builds the norm pack and topic candidates.

Entries: NR1 (guaranteed: from the caller).

## NR1 (system) Competitor set
Draws up the competitor set: given by the owner or found by niche and audience.
Reads: claims, public_data, channel_level, language. Writes: competitors.
Next: drawn up → NR1a.
Canon: §11 (step 5)

## NR1a (owner) Approves the set
The owner approves or adds to the list of competitors.
Reads: competitors, owner_answer. Writes: competitors, decisions, waiting_owner, output, event_queue.
Next: approves or adds → NR2; rejects the whole set: niche research is not done → NR8; no answer → WAIT.
Canon: §15.3

## NR2 (script) Outlier videos
Selects videos that stand out: views against their own channel's median and against age.
Reads: competitors, public_data. Writes: niche_videos.
Next: found → NR3; none found → NR8.
Canon: §4.4, §11 (step 5)

## NR3 (script) Video data
For each: title, thumbnail, tags, length, views; transcript if available.
Reads: niche_videos, public_data. Writes: niche_measurements.
Next: collected → NR4.
Canon: §2.5

## NR4 (system) Structure measurement
For each: type of the first sentence and when it ends; time of the first promise; number of open loops in the first minute; order of line types; pace; form of the ending. The text is not copied.
Reads: niche_measurements. Writes: niche_measurements.
Next: measured → NR5.
Canon: §2.2

## NR5 (system) Packaging comparison
Twenty thumbnails and titles side by side: what they share and how to stand apart.
Reads: niche_measurements. Writes: niche_measurements.
Next: compared → NR6.
Canon: §16.4

## NR6 (script) Niche direction
Whether the niche grows or shrinks over several periods; whether strong channels leave.
Reads: public_data, competitors. Writes: niche_direction.
Next: assessed → NR7.
Canon: §10.1

## NR7 (system) Norm pack
Each rule with its basis (how many of how many videos) as a borrowed norm; topic candidates from the outliers and the empty places.
Reads: niche_measurements, niche_pack. Writes: niche_pack, topic_candidates.
Next: built → NR9.
Canon: §4.1, §16.3

## NR8 (system) No outliers
Marks: no outlier videos found; the niche is not measured.
Reads: nothing. Writes: niche_direction, topic_candidates, journal.
Next: marked → NR9.
Canon: §3.2

## NR9 (system) Record
Writes to the learning log and the skills register (niche norms zone, date, next check); the pack's rules are accepted in the rules review.
Reads: niche_pack, clock. Writes: learning_log, skills_register, journal, event_queue.
Next: written → RETURN.
Canon: §15.6
