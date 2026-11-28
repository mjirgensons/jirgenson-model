# FB: Feedback

Reading, update of state and zones, curve by line, forecast against fact, report and conversation.

Entries: FB1 (guaranteed: PUBL, MC).

## FB1 (script) Data available?
Checks whether the data for this reading are available (for example whether the curve is ready).
Reads: event, channel_data, reading_schedule, access_path. Writes: nothing.
Next: available → FB2; not yet, attempts left → FB1a; not yet, attempts used up → FB1b; access is not available right now → FB1c.
Canon: §3.2

## FB1c (system) No access
The browser is not open or the API access has expired: the reading stays in the queue and the number of attempts does not change; the owner is told what to open or renew.
Reads: access_path, clock. Writes: event_queue, journal, output.
Next: told → RETURN.
Canon: §2.6, §15.3

## FB1a (system) Moves
Moves the reading by 24 h; records the reason.
Reads: clock. Writes: reading_schedule, event_queue, journal.
Next: moved → RETURN.
Canon: §3.2

## FB1b (system) Not measured
Writes the reading as not measured with the reason; reports to the owner.
Reads: clock. Writes: readings, journal, output.
Next: recorded → RETURN.
Canon: §3.2

## FB2 (system) Automation permitted?
Checks whether automatic analysis is permitted.
Reads: permissions, autonomy_level. Writes: nothing.
Next: permitted → FB3; not permitted → FB2a.
Canon: §15.6

## FB2a (owner) Analyse or not
Asks: the first data are available, analyse them?
Reads: owner_answer. Writes: decisions, waiting_owner, output, event_queue.
Next: yes → FB3; no → FB1b; no answer → WAIT.
Canon: §15.3

## FB3 (script) Reads
Reads all catalog indicators for this video by the procedure of the chosen path (browser: core/reading/browser.md; format, traffic sources, curve, engagement, the channel's norm from videos of the same format at the same age) and writes them into one reading file; an unknown field is kept raw and queued for learning. If the channel has a video that is not in the register, queues a publishing record. Every video that a goal adds up is read in the same pass, so that the goal's value belongs to one moment.
Reads: channel_data, statistics_catalog, video_register, access_path. Writes: reading, event_queue.
Next: read → FB4.
Canon: §2.5

## FB4 (script) Validity
Validity check (core/scripts/reading.py): the right channel, the right video, the period, cross-checks: rows by source add up to the total; engaged views times average duration against watch time (not views, because they count from the start of playback).
Reads: reading, publishing_record, reading_schedule. Writes: reading_valid, journal.
Next: valid → FB5; invalid, attempts left → FB1a; invalid, attempts used up → FB1b.
Canon: §10 (b)

## FB5 (script) Sample class
Decides what may be concluded from the number of unique viewers; writes the reading to the time series.
Reads: reading, clock. Writes: sample_class, readings.
Next: set → FB6.
Canon: §2.4

## FB6 (script) State and zones
Runs `core/scripts/control.py state`. For every goal: S from the stored readings, with the rows it came from; E = S ⊖ G with a sign and as a share of G; the zone with entry and exit thresholds (not set when the passport has none, not measured when S is not); the speed, the speed still needed and the value at the deadline if nothing changes. The speed uses only values whose videos were read at one moment. If a parameter enters the red zone, queues the red protocol.
Reads: readings, G, zones, sample_class, state_history, video_register. Writes: S, E, zone_state, state_history, event_queue, journal.
Next: updated → FB7.
Canon: §3.1, §3.3

## FB7 (script) Curve by line
Curve by line and chapter; phase backgrounds; problem lines, if the sample allows.
Reads: reading, line_timings, sample_class. Writes: curve_by_line.
Next: computed → FB8.
Canon: §2.3, §2.4

## FB8 (system) Disturbances and gate diagnosis
Disturbances. Then the gate diagnosis: how far the video got (each gate passed, not passed, not measured) and which is the first not passed. If the click is not passed: packaging or audience, by traffic source. Later gates with a small sample are not measured, not good or bad. If the video was barely shown (impressions far below the channel's earlier videos of the same format at the same age), no gate can be judged: the system says so, compares at the same age and keeps the causes as hypotheses (interest in the topic; how viewers answered earlier videos; season); it does not fix the script or the packaging of a video that was not shown.
Reads: reading, indicator_chain, curve_by_line, sample_class, statistics_catalog, thresholds. Writes: disturbances, gates.
Next: set → FB9.
Canon: §17.4, §17.6, §17.11, §3.0, §16.5

## FB9 (script) Forecast against fact
Runs `core/scripts/control.py forecasts`: for every range in a forecast written before the video, the fact from the readings at the forecast's age, the error and whether the fact is in the range; whether the forecast lines dropped. A fact entry in the forecast log and the share of ranges hit in the system indicators. If this video has no forecast, only the fact is written and no error is computed.
Reads: forecast_log, reading, curve_by_line, readings, video_register. Writes: forecast_error, forecast_log, system_indicators, journal.
Next: computed → FB10.
Canon: §7.6, §3.8

## FB10 (system) Sorts problems
For each new problem: which gate it belongs to; which goal; which zone the parameter is in; whether it matters more than the work in progress. A problem at a later gate is written down, but it is not a priority while the earlier ones are not passed.
Reads: gates, curve_by_line, zone_state, G, disturbances. Writes: new_problems.
Next: sorted → FB11.
Canon: §17.5, §3.5

## FB11 (system) Hypotheses and test
Up to 4 hypotheses, each with a test, first about the first gate not passed; if the video was a test, updates the test record (whether the sample is reached, whether the stopping rule is met).
Reads: new_problems, gates, forecast_error, tests, sample_class. Writes: hypotheses, tests.
Next: recorded → FB12.
Canon: §17.5, §4.7

## FB12 (system) Report
First: whether the forecast was reached and how far the video got (which gate stops it and why). Then: what was right and what was not; loss by chapter; a proposal for the next video only for the first gate not passed; what is not measured. Small things are not offered as a solution.
Reads: forecast_error, gates, curve_by_line, disturbances, hypotheses, sample_class, zone_state. Writes: report, output.
Next: prepared → FB13.
Canon: §17.4, §17.5, §17.7, §4.4

## FB13 (owner) Conversation
Conversation with the owner about the report.
Reads: report, owner_answer. Writes: owner_comment, decisions.
Next: comments or accepts → FB14; no answer: the report stays in force → FB14.
Canon: §15.3

## FB14 (system) Record
Entry in the journals; video status; the channel's gate state with this video; system indicators (trend of the forecast error, share of valid readings).
Reads: forecast_error, reading_valid, owner_comment, gates, channel_gates, clock. Writes: journal, system_indicators, video_register, channel_gates.
Next: written → FB15.
Canon: §15.6

## FB15 (script) Condition check
Whether the cohort has reached 3 videos with results or 300 unique viewers: queues the rules review. Whether any system indicator is red: the system zone.
Reads: readings, rules, video_register, system_indicators, thresholds. Writes: event_queue, system_zone.
Next: checked → RETURN.
Canon: §9.6
