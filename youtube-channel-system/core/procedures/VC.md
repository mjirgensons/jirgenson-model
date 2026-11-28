# VC: Video cycle

From the topic to an approved script with a forecast; the publishing record and the reading schedule.

Entries: VC0 (guaranteed: INIT, MC); VC14 (guaranteed: PASE, MC).

## VC0 (system) Preconditions
Checks whether the control passport is approved.
Reads: passport_version. Writes: nothing.
Next: passport approved → VC1 [guarantees: PASE]; no passport → VC0a.
Canon: §1.9

## VC0a (system) Passport first
Says: entering control must be done first.
Reads: nothing. Writes: output.
Next: told → RETURN.
Canon: §13

## VC1 (owner) Is there an idea
Finds out whether the owner has a topic idea.
Reads: owner_command, owner_answer. Writes: topic, waiting_owner, output, event_queue.
Next: there is an idea → VC3; no idea → VC2; no answer → WAIT.
Canon: §15.3

## VC2 (system) Topic proposal
Proposes topics from the niche candidates, the channel's data and the goals, each with the reasoning and a proof of demand (gate 1). Preference for topics that help pass the channel's first gate not passed. If the red protocol is running, only topics that act on the red parameter.
Reads: topic_candidates, breakdown, G, zone_state, frozen, hypotheses, channel_gates. Writes: output.
Next: proposed → VC2a.
Canon: §4.4, §4.7, §17.5

## VC2a (owner) Chooses a topic
The owner chooses a topic.
Reads: owner_answer. Writes: topic, decisions, waiting_owner, output, event_queue.
Next: chooses → VC3; none fits → VC2; no answer → WAIT.
Canon: §15.2

## VC3 (system) Topic assessment
Gate 1: does this topic have a viewer. Which goal the topic moves; what is known about it from the data; proof of demand (the niche's outliers, what the channel's audience watches, questions in comments).
Reads: topic, G, breakdown, topic_candidates, indicator_chain. Writes: topic.
Next: demand has proof → VC4; no proof → VC3a.
Canon: §17.2, §3.5, §4.4

## VC3a (owner) Topic without proof
Says: this topic has no proof of demand, so the first gate may stay closed. The owner chooses.
Reads: topic, owner_answer. Writes: topic, decisions, waiting_owner, output, event_queue.
Next: another topic → VC2; goes on with this topic as a test, knowing the risk → VC4; no answer → WAIT.
Canon: §17.2, §15.2, §15.3

## VC4 (owner) Author inputs
Asks for three things for this video: their own example or experience, their own opinion, one fact with a source. Asks concretely, one at a time and with an example, so that the owner can answer.
Reads: owner_answer, topic. Writes: author_inputs, waiting_owner, output, event_queue.
Next: all three given → VC4d; one of the three not given → VC4a; no answer → WAIT.
Canon: §15.2, §15.3, §15.8

## VC4a (owner) Without inputs
Says clearly: without your inputs I cannot write a video that is yours, and I cannot give a quality analysis. Gives a choice: I propose options and you approve or correct them; or we wait until you can answer.
Reads: owner_answer. Writes: author_inputs, decisions, waiting_owner, output, event_queue.
Next: let the system propose → VC4b; the owner gives the missing inputs → VC4d; we wait or no answer → WAIT.
Canon: §15.8, §15.3

## VC4b (system) Proposes inputs
Proposes candidates for the missing inputs: from what the owner has already said or published, from the channel's data, a fact with a source. Each is marked as a proposal; an example that is not the owner's is marked as an illustration. The system does not invent the owner's experience.
Reads: claims, channel_level, video_data?, niche_pack, topic. Writes: author_inputs, output.
Next: proposed → VC4c.
Canon: §15.8, §15.2

## VC4c (owner) Approves the inputs
The owner approves, corrects or rejects each proposal. What is approved becomes their input; a fact without approval stays to be checked.
Reads: author_inputs, owner_answer. Writes: author_inputs, decisions, waiting_owner, output, event_queue.
Next: approves or corrects → VC4d; rejects all → VC4; no answer → WAIT.
Canon: §15.3, §15.2

## VC4d (system) Who writes
Reads who writes the scripts (roles). Whoever writes, the skill is checked first: the brief for another writer carries the rules too, and without them it says only where and which lever, not how.
Reads: roles. Writes: nothing.
Next: chosen → VC4e; not chosen yet → VC4f.
Canon: §6, §5.2

## VC4e (system) Skill check
Calls the skill check for the gates the script must open (LN); the level goes into the output, into the brief and into the forecast range. Then the system writes, or the brief goes to the writer.
Calls: LN.
Reads: roles. Writes: nothing.
Next: returned, the system writes → VC5; returned, another writes or nobody, or a separate writer session was chosen → VC5a.
Canon: §4.4, §7.6

## VC4f (owner) Chooses who writes
Asks the same choice as EC20a for this channel; the choice is kept for the next videos.
Reads: owner_answer. Writes: roles, decisions, waiting_owner, output, event_queue.
Next: chosen → VC4d; no answer → WAIT.
Canon: §6

## VC5 (system) Script
Writes in the channel's language by the rules version in force: lines with types, chapters, what to show; versions on the first line. By gate: the first seconds confirm the title's promise (3); every line holds (4); the promised answer is really given (5); the ending leads to one next video (6).
Reads: topic, author_inputs, rules, niche_pack, G, language, skill_level?. Writes: script.
Next: written → VC6.
Canon: §4.1, §5.2, §15.7, §17.2

## VC5a (owner) Script from the writer
Gives the brief and waits for the script: the first gate not passed and the place where viewers leave; the lever; the rules in force with their grades; the constraints; what must be true in the script so that it can be checked. The owner hands over the script written by them, by their agent or by the writer session; if nobody writes, the brief and the advice are the output and the cycle waits. For recorded material (profile format: recorded) the owner hands over the transcript with times instead: the system proposes chapters and clips, and `core/scripts/chapters.py check` holds them to the transcript. The brief is written by `core/scripts/brief.py make` to videos/<id>/brief.md, and the writer puts the script into videos/<id>/inbox/ (`brief.py inbox`).
Reads: topic, author_inputs, rules, channel_gates, roles, owner_answer. Writes: script, output, waiting_owner, event_queue.
Next: script handed over → VC6; no answer → WAIT.
Canon: §5.2, §17.5

## VC6 (system) Test
If this video has a test: up to 3 opening variants and a test plan (what is compared, the needed sample, the stopping rule). In the red zone a rules package is allowed, outside it one lever.
Reads: tests, hypotheses, rules, zone_state, script. Writes: test_plan, script.
Next: set → VC7.
Canon: §4.7

## VC7 (script) Script check
Script check: words, length, sentences, types, what to show, the version line; the content rules of the profile's areas (`core/scripts/checks.py content`).
Bound: no more than 3 repair attempts; after that the owner sees the errors at step VC11.
Reads: script, profile. Writes: check_result.
Next: in order → VC8; something to fix, attempts left → VC5; something to fix and another wrote it: the list goes back to the writer → VC5a; something to fix after the last attempt: the errors stay in the compliance list → VC8.
Canon: §2.3

## VC8 (system) Packaging
Gate 2: title and thumbnail concept by the 20 competitors method and the packaging rules; a promise that the opening of the script really keeps.
Reads: script, niche_pack, rules. Writes: packaging.
Next: prepared → VC9.
Canon: §4.1, §16.4

## VC9 (system) Forecast
Three parts with a range and conditions, by gate: click-through rate (2); retention at the checkpoints and the three lines with the largest expected loss (3 and 4); impressions on day 14 (1). The forecast is of the script that was checked, whoever wrote it, not of the advice. The range of each part follows the skill level of its gate: none or C test, a marked assumption with a wide range; C norm, wide and marked as borrowed; B narrower; A the narrowest; the calibration narrows it further.
Reads: script, packaging, calibration, readings, niche_pack, test_plan, skill_level?. Writes: video_forecast.
Next: written down → VC10.
Canon: §7.6

## VC10 (system) Compliance
Compliance list: yes or no for each rule and constraint; the script check result; which inputs are the owner's own, which are system proposals with their approval and which are illustrations; by gate: whether the opening keeps the title's promise, whether the answer is given, which video the ending leads to.
Reads: script, packaging, rules, G, check_result, author_inputs. Writes: compliance, output.
Next: prepared → VC11.
Canon: §1.10

## VC11 (owner) Approval
Owner: yes, corrections or rejects.
Reads: script, video_forecast, compliance, owner_answer. Writes: decisions, waiting_owner, output, event_queue.
Next: yes → VC12; repairs → VC5; repairs, another wrote it → VC5a; rejects the topic → VC1; no answer → WAIT.
Canon: §15.3

## VC12 (system) Record before production
In the video register: approved; the forecast in the forecast log before production and publishing; the test in the test register. Nothing is produced before these three are written (audit 2026-11-28: a script went into production with its forecast only in the script file).
Reads: script, video_forecast, test_plan, clock. Writes: video_register, forecast_log, tests, journal, output.
Next: written → VC13.
Canon: §7.6

## VC13 (system) Production
Starts the production process (VP) for this video. When the owner makes the video outside the system, VP records that and returns; the reading after publishing works either way.
Calls: VP.
Reads: video_register. Writes: output.
Next: production finished, handed over or parked → RETURN.
Canon: §17.2

## VC14 (system) Publishing record
What was really published and when; differences from what was approved. How the video was made does not matter.
Reads: channel_data, owner_command, video_register, forecast_log, production_record?. Writes: publishing_record, video_register, journal.
Next: the forecast was written before publishing → VC15; no forecast → VC14a.
Canon: §2.5

## VC14a (system) Video without a forecast
If the system wrote the script, this is a breach by the system and is recorded in the system indicators. If the video was made outside the system, it is only a note. In both cases the video is analysed without a forecast error.
Reads: nothing. Writes: system_indicators, journal.
Next: recorded → VC15.
Canon: §15.4

## VC15 (script) Line timings
Line start times from the published video's transcript with times; if there is none, an estimate with a note.
Reads: channel_data, video_register. Writes: line_timings.
Next: set → VC16.
Canon: §2.4

## VC16 (system) Reading schedule
Schedules by access path: first data check after 24 to 48 h (browser) or after 72 h (API), then days 7, 14 and 28.
Reads: publishing_record, access_path, clock. Writes: reading_schedule, event_queue, output.
Next: planned → RETURN.
Canon: §9.6
