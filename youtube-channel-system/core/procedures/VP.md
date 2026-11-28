# VP: Video production

From the approved script to a finished video the owner has approved: video decisions, visual plan, thumbnail and title, voice, music, pictures and animation, montage. Before every step the step gate prints what must be read; nothing is shown to the owner before the production checks pass.

Entries: VP1 (guaranteed: PASE, MC).

## VP1 (script) Step gate and preconditions
Runs `core/scripts/step.py VP1 --video <id>`: the command gate, then the video must be approved in the video register and its forecast must be in the forecast log. The step gate prints the step, the video decisions and the channel skills for it, and writes an entry in the journal. This runs again before every VP step, so nothing depends on what the model remembers of the conversation.
Reads: video_register, forecast_log, script?, packaging?, video_forecast?, skills, decisions. Writes: journal.
Next: approved, recorded, forecast written: the system produces → VP2 [guarantees: script, packaging, video_forecast]; the owner produces the video outside the system → VP1b; not approved, not recorded or no forecast → VP1a.
Canon: §7.6, §15.4

## VP1a (system) Production refused
Says what is missing (approval, register entry, forecast) and that production does not start until the video cycle has written it.
Reads: video_register, forecast_log. Writes: output, journal.
Next: told → RETURN.
Canon: §7.6

## VP1b (system) Made outside the system
Records that the owner makes the video; the reading after publishing works the same.
Reads: decisions. Writes: video_register, journal, output.
Next: recorded → RETURN.
Canon: §15.3

## VP2 (system) Video decisions
Writes the video decisions file: every decision of the owner for this video in the owner's own words with the date (voice and spare voice, music, thumbnail, title, reading times, what must stay as in the original, what must not move). Every later step reads it before it starts; a decision that is not in this file does not exist for the next session.
Reads: decisions, script, packaging. Writes: video_decisions, journal.
Next: written → VP3.
Canon: §15.3, §15.4

## VP3 (system) Visual plan
For every line of the script: what is on screen, its kind (text, quote card, caricature, diagram, footage, a real person), the words that must be read on screen and the planned time. A real person on screen gets a caption with name and role. Times come from the reading time of what is on screen and the owner's decisions, not from the pauses in the voice. By the channel's visual skill.
Reads: script, video_decisions, skills, thresholds. Writes: visual_plan.
Next: planned → VP4.
Canon: §17.2, §17.8

## VP4 (script) Plan check
Runs `core/scripts/production.py plan`: each item is on screen at least as long as its words take to read plus a margin and not under the minimum; quote cards, key lines and jokes have their own minimum; a real person has a caption; the planned total fits the voice at the pace in force.
Bound: no more than 3 repair attempts; after that the owner sees the errors at step VP15.
Reads: visual_plan, thresholds, video_decisions. Writes: production_checks, journal.
Next: in order → VP5; something to fix, attempts left → VP3; something to fix after the last attempt: the errors go to the owner with the sample → VP5.
Canon: §2.3, §17.2

## VP5 (system) Thumbnail and title
Gate 2: by the channel's thumbnail skill. First the promise and 10 concepts with the reasoning, only then pictures. Each candidate is checked small (as on a phone) next to the competitors' thumbnails of the niche; title and picture do not repeat the same information.
Reads: packaging, script, skills, competitors?, niche_pack, video_decisions. Writes: packaging_assets, production_checks.
Next: candidates ready → VP6.
Canon: §17.2, §17.6, §16.4

## VP6 (owner) Chooses thumbnail and title
The owner chooses a thumbnail and a title, or asks for other candidates. The choice is written in the video decisions in the owner's words.
Reads: packaging_assets, owner_answer. Writes: decisions, video_decisions, waiting_owner, output, event_queue.
Next: chooses → VP7; other candidates → VP5; no answer → WAIT.
Canon: §15.3

## VP7 (system) Voice samples
By the channel's voice skill: 4 to 5 samples on the same text, in the style the owner asked for; a spare voice is named in the decisions.
Reads: script, skills, video_decisions. Writes: voice_samples.
Next: samples ready → VP8.
Canon: §15.3

## VP8 (owner) Chooses the voice
The owner chooses a voice and a spare. Written in the video decisions.
Reads: voice_samples, owner_answer. Writes: decisions, video_decisions, waiting_owner, output, event_queue.
Next: chooses → VP9; other samples → VP7; no answer → WAIT.
Canon: §15.3

## VP9 (script) Voice check
Records the full voice and runs `core/scripts/production.py voice`: words per minute and length against the pace in force and the visual plan; a recording faster or slower than the range is not used.
Bound: no more than 3 recordings; after that the owner sees the errors at step VP15.
Reads: script, thresholds, visual_plan, video_decisions. Writes: voice, production_checks, journal.
Next: in order → VP10; out of range, attempts left → VP7; out of range after the last attempt: the errors go to the owner with the sample → VP10.
Canon: §2.3

## VP10 (system) Music
By the channel's music skill: an allowed library track, checked to be instrumental, with the mixing settings of the skill (level under the voice, ducking, no audible loop seam). The licence and the credit line are written down.
Reads: skills, video_decisions, voice. Writes: music.
Next: chosen and mixed → VP11.
Canon: §17.2

## VP11 (script) Music check
Runs `core/scripts/production.py music`: the mixing settings used are the ones in the skill or the video decisions; a loop has no overlap; the credit line exists.
Bound: no more than 3 repair attempts; after that the owner sees the errors at step VP15.
Reads: music, skills, video_decisions. Writes: production_checks, journal.
Next: in order → VP12; something to fix, attempts left → VP10; something to fix after the last attempt: the errors go to the owner with the sample → VP12.
Canon: §2.3

## VP12 (system) Pictures and animation
Makes the pictures of the visual plan in the channel's style. For every animated clip: its first and last frame side by side with the original picture, and the list of motions the video decisions forbid. A clip that drifts from the original is replaced by the still picture.
Reads: visual_plan, skills, video_decisions. Writes: pictures, animation_comparisons.
Next: made → VP13.
Canon: §17.2

## VP13 (script) Animation check
Runs `core/scripts/production.py animation`: every clip has its comparison of first and last frame with the original and a line for each forbidden motion.
Bound: no more than 3 repair attempts; after that the owner sees the missing comparisons at step VP14.
Reads: animation_comparisons, visual_plan, video_decisions. Writes: production_checks, journal.
Next: in order → VP14; a comparison is missing → VP12.
Canon: §2.3, §2.7

## VP14 (owner) Approves the animation
The owner sees the comparisons, not only the clips, and keeps, redoes or replaces each clip with its still picture.
Reads: animation_comparisons, owner_answer. Writes: decisions, video_decisions, waiting_owner, output, event_queue.
Next: approves → VP15; redo some clips → VP12; no answer → WAIT.
Canon: §15.3

## VP15 (system) Montage and sample
Builds the montage from the visual plan's times (not from the voice pauses); captions for real persons; the end screen leaves its elements to the platform (nothing drawn as a button). Writes the timeline: every item with start, end, kind, words and caption. Renders a short sample first; the full render waits for the owner's yes on the sample.
Reads: visual_plan, voice, music, pictures, video_decisions, skills. Writes: montage.
Next: sample ready → VP16.
Canon: §17.2

## VP16 (script) Montage check
Runs `core/scripts/production.py montage`: every item's real screen time against the plan and the thresholds, the key line and the joke with their time, captions for real persons, total length against the voice, the music settings in the mix, no drawn end screen buttons.
Bound: no more than 3 repair attempts; after that the errors go to the owner with the sample.
Reads: montage, visual_plan, thresholds, video_decisions. Writes: production_checks, journal.
Next: in order → VP17; something to fix, attempts left → VP15; something to fix after the last attempt → VP17.
Canon: §2.3, §17.2

## VP17 (script) Show gate
Runs `core/scripts/production.py show`: shows the owner nothing until the plan, voice, music, animation and montage checks of this video are written and passed; the errors of a check that did not pass after its last attempt are shown with the sample, never hidden. Writes the result in the journal.
Bound: returns to the montage check once; a check that still does not exist is listed as missing.
Reads: production_checks, video_decisions. Writes: production_checks, journal, output.
Next: all passed, or the open errors are listed → VP18; a check is missing → VP16.
Canon: §2.3, §15.4

## VP18 (owner) Sample
The owner watches the sample with the list of checks: yes for the full render, or corrections. The full render does not start before this yes (audit 2026-11-28: the full render started before the owner answered).
Reads: montage, production_checks, owner_answer. Writes: decisions, video_decisions, waiting_owner, output, event_queue.
Next: yes → VP19; corrections to pictures or montage → VP15; corrections to the voice → VP7; no answer → WAIT.
Canon: §15.3

## VP19 (system) Full render
Renders the full video by the approved sample and runs the montage check on the full timeline.
Reads: montage, video_decisions. Writes: montage, production_checks, journal.
Next: rendered and checked → VP20.
Canon: §2.3

## VP20 (owner) Final approval
The owner approves the finished video for publishing, or asks for corrections.
Reads: montage, production_checks, owner_answer. Writes: decisions, video_decisions, waiting_owner, output, event_queue.
Next: approves → VP21; corrections → VP15; no answer → WAIT.
Canon: §15.3

## VP21 (system) Production record
Writes where every file of this video is (voice, music, pictures, clips, montage, render, thumbnail) and keeps them in the channel folder; marks the video as produced in the register. The publishing package goes to the publishing procedure, or to the owner while that procedure is not installed.
Reads: montage, packaging_assets, video_decisions, production_checks. Writes: production_record, video_register, journal, output.
Next: recorded → RETURN.
Canon: §15.6
