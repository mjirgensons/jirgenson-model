# EC: Entering control

The canon's seven steps: from the facts and the data audit to an approved control passport.

Entries: EC1 (guaranteed: INIT, MC); EC10 (guaranteed: PASE, MC).

## EC1 (owner) Listens
Listens to the owner: what the channel is, in which language, what is happening, what they want; splits what was said into facts and assumptions to test. Asks concretely and one at a time.
Reads: owner_answer. Writes: claims, language, journal, waiting_owner, output, event_queue.
Next: answered → EC2; no answer → WAIT.
Canon: §11 (step 1)

## EC2 (script) Data audit
For each catalog indicator finds one main source, the precision and the delay (if both paths are connected, the other serves for comparison); cross-checks (watch time against engaged views and average duration; clicks against impressions and click-through rate; rows by source against the total).
Reads: statistics_catalog, channel_data, access_ok, access_path. Writes: data_sources, journal.
Next: every needed indicator has a source → EC3; some indicator has no source → EC2a.
Canon: §2.2, §2.4, §2.5

## EC2a (system) Minimal measurement
Plans a minimal measurement for what is missing (for example links with UTM); until then the indicator is not measured.
Reads: data_sources. Writes: data_sources, hypotheses.
Next: planned → EC3.
Canon: §2.6

## EC3 (script) Video inventory
Makes the list of all the channel's videos.
Reads: channel_data. Writes: video_list.
Next: there is at least one video → EC4; there are no videos → EC5.
Canon: §11 (step 2)

## EC4 (script) Video data
For the next video: metadata, title, tags, description, thumbnail, transcript, all catalog indicators, the curve. An unknown field is kept raw and queued for learning.
Reads: video_list, channel_data, statistics_catalog, access_path. Writes: video_data, readings, event_queue.
Next: read → EC4b.
Canon: §2.5

## EC4b (system) Lines and types
Splits the transcript into lines and chapters and gives them types; if there is no transcript, marks it.
Reads: video_data, rules. Writes: video_data.
Next: split or marked → EC4c.
Canon: §11 (step 2)

## EC4c (script) Losses
Validity check; loss per 10 s by line and chapter; phase backgrounds.
Bound: the video list is finite; each video is processed once.
Reads: video_data. Writes: video_data, curve_by_line.
Next: there are videos not yet processed → EC4; all videos processed → EC5.
Canon: §2.3

## EC5 (script) Channel level
Formats, rhythm, tone and mood, audience, traffic sources; whether the audience is named and clear from the videos and from the channel. If there are no videos: records what is known about the channel, the rest is not measured.
Reads: channel_data, video_list. Writes: channel_level.
Next: read → EC6.
Canon: §2.1

## EC6 (script) Trajectory
Time series of the main indicators over the channel's life: speed and acceleration, not a point. If there are no data: not measured.
Reads: video_list, readings, channel_level. Writes: trajectories.
Next: computed → EC7.
Canon: §11 (step 3)

## EC7 (system) Breakdown
Splits by format, topic, period, source: what improves, what gets worse; best against worst videos; hypotheses.
Reads: video_list, trajectories, channel_level. Writes: breakdown, hypotheses.
Next: split → EC7a.
Canon: §11 (step 4)

## EC7a (system) Gate diagnosis
For each video with a sufficient sample: how far it got through the six gates (passed, not passed, not measured) and, if the click is not passed, packaging or audience. For the channel as a whole: at which gate videos stop most often. If there are no videos or the data are not enough: not measured. The audit uses the starting thresholds; the report says the owner has not approved them yet.
Reads: video_list, video_data?, readings, breakdown, statistics_catalog, thresholds. Writes: channel_gates, hypotheses.
Next: set → EC8.
Canon: §17.4, §17.6, §4.3

## EC8 (system) Research report
The first report and conversation. First: at which gates the channel's videos stop. Then: what the data show, what is not measured, which assumptions still need testing. Small things (tags, hashtags, publishing time) are not offered as a solution.
Reads: claims, data_sources, video_list, channel_level, trajectories, breakdown, channel_gates. Writes: report, output, journal.
Next: handed over → EC9.
Canon: §2.3

## EC9 (system) Niche permitted?
Checks whether niche research is permitted.
Reads: permissions. Writes: nothing.
Next: permitted → EC9a; not permitted → EC9b.
Canon: §15.6

## EC9a (system) Niche research
Calls the niche research.
Calls: NR.
Reads: nothing. Writes: nothing.
Next: niche research finished or parked → EC10.
Canon: §11 (step 5)

## EC9b (system) Niche not measured
Marks the niche as not measured; the norm pack stays empty, so every craft rule is a test or the owner's own until a niche research or learning (LN) is done.
Reads: niche_pack. Writes: niche_direction, topic_candidates, journal.
Next: marked → EC10.
Canon: §3.2

## EC10 (system) Goal candidates
Six-area scan from the owner's words and the data: result, viewers, retention, packaging, production, owner.
Reads: claims, channel_level, trajectories. Writes: goal_candidates.
Next: drawn up → EC11.
Canon: §1.4

## EC11 (system) Goal table
Writes into the passport draft. Separates goals from methods; for each goal six fields with the current value from the readings; four layers (constraints, minimum, improvements, distribution of the remainder). A goal on the channel's subscriber count starts from today's count (metric subscribers, period now: the number on the Studio dashboard, from the owner with audit.py now or from a browser reading of the dashboard). The subscribers in a Studio table are subscribers gained in the period chosen there: never present them as today's count. If today's count is not known, the gap is not measured and you ask for it.
Reads: goal_candidates, data_sources, readings, channel_level. Writes: G, S.
Next: drawn up → EC12.
Canon: §1.5, §1.6, §1.10

## EC12 (owner) Order of giving up
The system proposes an order; the owner approves or changes it.
Reads: G, owner_answer. Writes: G, order_approved, decisions, waiting_owner, output, event_queue.
Next: approved → EC13; the owner changes it → EC12; no answer → WAIT.
Canon: §1.2

## EC13 (system) Five defects
Checks: goals that cannot go together, a lost mandatory requirement, unstable goals, a broken order, duplicates.
Reads: G, order_approved. Writes: journal.
Next: no defects → EC14; there is a defect → EC11.
Canon: §1.7

## EC14 (system) Indicator chain
A leading indicator for each result goal; the chain to the levers runs through the six gates (idea, click, promise, attention, result, next); guard indicator pairs.
Reads: G, statistics_catalog, data_sources, channel_gates. Writes: indicator_chain.
Next: drawn up → EC15.
Canon: §4.3, §2.7

## EC15 (script) Proposal of zones and thresholds
For each parameter green, yellow, red with the reason; checks that the tolerance is not smaller than the measurement uncertainty; different entry and exit thresholds. Gate thresholds by the threshold order: canon, official guide, own data, niche norm, marked assumption. Each threshold with source, date and status.
Reads: G, data_sources, readings, thresholds, niche_pack, channel_gates. Writes: zones, thresholds.
Next: proposal ready → EC15a.
Canon: §3.2, §3.3, §2.4, §17.9

## EC15a (owner) Approval of zones and thresholds
The system shows each threshold with its source and reason in plain words; the owner approves or changes it. If they do not know, the proposal stays, marked as the system's assumption.
Reads: zones, thresholds, owner_answer. Writes: zones, thresholds, decisions, waiting_owner, output, event_queue.
Next: approves → EC16; changes → EC15; no answer → WAIT.
Canon: §3.3, §15.3

## EC16 (system) Levers and conditions
Levers with the test (can be moved today, delay, reversibility); conditions separately; free parameters.
Reads: G, indicator_chain, claims. Writes: levers, conditions.
Next: drawn up → EC17.
Canon: §4.1, §4.2, §4.5

## EC17 (system) Factors
Environment factors for each goal: direction, strength, recognised or suspected, instrument.
Reads: niche_direction, channel_level, claims, breakdown, G. Writes: factors.
Next: drawn up → EC18.
Canon: §16.1, §16.4, §16.7

## EC18 (system) Three offsets
Checks: (a) whether the goals can be reached together; (b) whether the numbers match the source; (c) whether the environment grows or dies. If there are several offsets: first (b), then (a), then (c).
Reads: G, data_sources, niche_direction, factors. Writes: journal.
Next: no offsets → EC19; (a) goals cannot go together → EC12; (b) numbers do not match the source → EC2; (c) the environment is dying → EC18a.
Canon: §10

## EC18a (owner) Dying environment
Reports: the environment is dying; the owner chooses to change the environment or the goal, or to go on knowing the risk.
Reads: owner_answer. Writes: decisions, factors, waiting_owner, output, event_queue.
Next: changes the goal or the environment → EC10; goes on, knowing the risk → EC19; no answer → WAIT.
Canon: §10.1, §16.6

## EC19 (system) State and forecasts
Error and zones now, from `core/scripts/control.py state`; two forecasts with numbers and dates (the one if nothing changes starts from the script's value at the deadline); decision points; the most dangerous event; how predictable the channel is.
Reads: G, S, zones, trajectories, factors, calibration, state_history?. Writes: E, zone_state, channel_forecasts, most_dangerous_event.
Next: drawn up → EC20.
Canon: §3.1, §7.1, §7.7, §11 (step 6)

## EC20 (system) Concept
A plan for each goal (five questions); check of the plan pairs; backward table; reserve; mode; calendar of reviews.
Reads: G, levers, conditions, factors, indicator_chain, channel_forecasts. Writes: plans, reserve, mode, calendar.
Next: drawn up → EC20a.
Canon: §5.1, §5.2, §12.5, §3.6, §9.1, §9.6

## EC20a (owner) Who does the work
Builds the production profile with the owner (core/scripts/channel_profile.py): what the system does (analysis, brief, script, thumbnail and title, voice, pictures, montage, publishing) and what the owner or their own agent does; the formats (long, Shorts, recorded material, animation); free tools only or paid (with free tools the system recommends from core/rules/tools.md and makes what it can itself); face or not; hours a week (the budget shows how many videos a week fit; a rhythm that does not fit is a goal defect); whether the content is about money, health or for children (then core/rules/content.md applies, and content for children is set as made for kids); the language of the owner's YouTube Studio. Who writes the scripts follows from it: the owner; the owner's own agent or tool; the system; a separate writer session on the same channel folder; nobody, only the brief and advice. In every case the system gives the brief, checks the script against it before the forecast and measures the fact; if the system is to write, it first checks its skill and tells the level (LN). The profile can be changed at any time.
Reads: owner_answer, roles, profile, channel_gates. Writes: roles, profile, decisions, waiting_owner, output, event_queue.
Next: chosen → EC21; no answer → WAIT.
Canon: §6, §5.2

## EC21 (script) Completeness test
Script `core/scripts/readiness.py`: the nine categories (goals, state, error, levers, concept, structures, forecast with factors, scheme, mode) with the start and the passport; each part filled, partly filled or empty, whose it is, and the percent. A rough line in each category is enough to start; an empty category is not.
Reads: G, S, E, levers, plans, permissions, channel_forecasts, factors, mode, roles, rules. Writes: readiness, journal.
Next: no category empty → EC21b; one is empty → EC21a.
Canon: §13

## EC21a (owner) Asks for what is missing
Shows the readiness line and asks the owner for the first missing part that is theirs, with the reason it is needed; a missing part that is the system's is filled by the system from the data.
Reads: readiness, owner_answer. Writes: claims, waiting_owner, output, event_queue.
Next: received → EC10; no answer → WAIT.
Canon: §13

## EC21b (verifier) Independent verifier
An agent with a clean context checks the passport draft against the data and the canon; the verdict goes to the owner together with the passport.
Reads: G, zones, plans, channel_forecasts, readings, kit_files. Writes: verifier_verdict.
Next: verdict added → EC22.
Canon: §2.7

## EC22 (owner) Passport approval
The owner approves the control passport and the first actions. The draft becomes the passport in force; the previous version stays in the history.
Reads: G, zones, plans, verifier_verdict, owner_answer. Writes: passport_version, decisions, journal, waiting_owner, output, event_queue.
Next: approves → EC23; wants to correct → EC10; no answer → WAIT.
Canon: §11 (step 7)

## EC23 (system) Schedule
Schedules: the weekly report, learning deadlines by zone, the control test, the quarterly and goal reviews.
Reads: calendar, skills_register, clock. Writes: event_queue, journal, output.
Next: planned → RETURN.
Canon: §9.6
