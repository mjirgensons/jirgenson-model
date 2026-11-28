# Where each variable is stored

The files are in the channel folder (`channel/`). `session`: lives only while one event is handled.

| Variable | Meaning | Stored in | Created at the start |
|---|---|---|---|
| event_queue | waiting events with a deadline and a kind | `schedule.json` | yes |
| event | the event being handled now | `session` |  |
| route | process and entry step chosen by the routing | `session` |  |
| canon_ok | canon, annex and prompt read in full | `session` |  |
| checksums_ok | checksums of the unchangeable layer match | `session` |  |
| cf_ok | command frame done; work may go on | `session` |  |
| anchor | short control summary: versions, mode, red parameters, open decisions, last journal entry | `anchor.json` | yes |
| anchor_time | when the anchor was last rebuilt and reread | `anchor.json` | yes |
| permissions | what the owner has permitted: read, analyse, research the niche, advise, write, automatic readings, automatic source checks; at the start nothing is permitted | `permissions.json` | yes |
| autonomy_level | observer, adviser or operator; observer at the start | `permissions.json` | yes |
| access_path | how the system reads the channel's data: browser, API, both or manual mode; not chosen at the start | `permissions.json` | yes |
| terms | the version of DISCLAIMER.md and when the owner agreed to it, in their own words; nothing is asked or done before it | `channel.json` | yes |
| roles | who writes the scripts (the owner, the owner's agent or tool, the system, a separate writer session, or nobody: the system gives only the brief and advice) and who makes the videos; not chosen at the start | `channel.json` | yes |
| profile | the production profile: what the system does (analysis, brief, script, packaging, voice, pictures, montage, publishing), the formats (long, Shorts, recorded, animation), free or paid tools, face, hours a week, content areas (finance, health, children) and made for kids, the language of the owner's YouTube Studio; empty at the start | `channel.json` | yes |
| publish_package | the publishing package of one video: files, title, description, tags, playlist, audience, altered or synthetic content, visibility, end screen, cards | `videos/<id>/` |  |
| readiness | how complete the control function is: each part of the canon's nine categories with the start and the passport filled, partly filled or empty, whose it is, the percent, the next question to the owner; from core/scripts/readiness.py | `system.json` |  |
| language | the owner's language (in which the system speaks with them) and the channel's language (in which scripts are written); at the start the language of the owner's first message | `channel.json` | yes |
| thresholds | all gate and system zone thresholds with source, date and status; at the start the kit's defaults | `thresholds.json` | yes |
| access_ok | read access to the channel works; no means manual mode | `permissions.json` | yes |
| active_process | a process that was started and is not finished yet: event, route, start time; empty when nothing is started | `schedule.json` | yes |
| waiting_owner | questions parked for the owner: question, step, call chain, original event, number of reminders | `schedule.json` | yes |
| output | draft of an answer or a report before the check | `session` |  |
| output_ok | the output passed the check | `session` |  |
| failure_count | how many times in a row the output has failed the check | `session` |  |
| journal | control journal: every event with time and reference; only grows | `journal.jsonl` | yes |
| decisions | the owner's decisions with date and their words; only grows | `decisions.md` | yes |
| costs | tokens and time per command | `system.json` | yes |
| system_indicators | the system's own indicators: number without a source, video without a forecast, trend of the forecast error, range hits, share of valid readings | `system.json` | yes |
| system_zone | state of the system: in working order or red | `system.json` | yes |
| control_test | result and date of the last control test | `system.json` | yes |
| learning_paused | yes while the system is red: rules and skills are not changed | `system.json` | yes |
| repairs | diagnosis and description of the repair for an incident | `system.json` |  |
| frozen | yes while the red protocol runs: secondary work stopped | `state.json` | yes |
| statistics_catalog | full list of the indicators the system reads: definition, source, breakdowns, delay, precision, what it serves | `statistics.json` | yes |
| data_sources | register of data sources for this channel: which source for which indicator, precision, delay | `statistics.json` |  |
| claims | what the owner said, split into facts and assumptions to test | `passport.md` |  |
| video_list | inventory of the channel's videos | `videos/` |  |
| video_data | for each video: metadata, packaging, transcript, lines with types, chapters, statistics, curve, losses | `videos/<id>/` |  |
| channel_level | channel level facts: formats, rhythm, tone, audience, traffic sources; whether the audience is named and clear | `passport.md` |  |
| trajectories | time series of the main indicators with speed and acceleration | `reports/` |  |
| breakdown | what improves and what gets worse by format, topic, period, source | `reports/` |  |
| hypotheses | hypotheses with the test that would confirm them and a status; only grows | `hypotheses.md` | yes |
| tests | register of tests: what is compared, needed sample, stopping rule, status | `tests.md` | yes |
| readings | time series: every number read, with source, period and time of reading; only grows | `readings.csv` | yes |
| reading | the current raw reading | `session` |  |
| reading_valid | the reading passed the validity check | `session` |  |
| sample_class | what may be concluded from the number of unique viewers | `session` |  |
| curve_by_line | retention curve by line and chapter: loss per 10 s, background, problem lines | `videos/<id>/` |  |
| disturbances | disturbances: views not from impressions, sources, test, TV share | `videos/<id>/` |  |
| gates | gate state of this video: each of the six gates passed, not passed or not measured; the first gate not passed; for gate 2: packaging, audience or not separated | `videos/<id>/` |  |
| channel_gates | gate state for each video and the channel as a whole: at which gate videos stop most often; the channel's first gate not passed | `state.json` |  |
| S | state vector: measured values of the goal parameters now | `state.json` |  |
| state_history | every computed value of every goal with the moment of its readings; only grows; the speed and the path to the deadline come from it | `state-history.jsonl` | yes |
| E | error vector: state against the goal for each parameter | `state.json` |  |
| zone_state | zone of each parameter now: green, yellow, red, not measured | `state.json` |  |
| goal_candidates | goal candidates from the six-area scan | `passport-draft.md` |  |
| G | goal vector: parameters with six fields, four layers, order; a draft until approved | `passport.md` |  |
| order_approved | the owner approved the order of giving up | `passport.md` |  |
| zones | zone boundaries of each parameter with the reason, entry and exit thresholds | `passport.md` |  |
| levers | list of levers with the test: can be moved today, delay, reversibility | `passport.md` |  |
| conditions | conditions that cannot be changed; nothing is planned on them | `passport.md` |  |
| factors | environment factors: direction, strength, recognised or suspected, instrument | `passport.md` |  |
| indicator_chain | chain from the result to the levers through the six gates, with leading and guard indicators | `passport.md` |  |
| channel_forecasts | two forecasts for the channel: if nothing changes; if the plan works | `forecasts.jsonl` |  |
| most_dangerous_event | an event with a date that threatens the nearest irreversible loss | `passport.md` |  |
| plans | one plan for each goal (five questions) and a backward table | `passport.md` |  |
| reserve | stability reserve: ready scripts, the owner's time | `passport.md` |  |
| mode | equilibrium mode or maneuver | `channel.json` |  |
| maneuver | maneuver launch conditions, corridor, checkpoints; empty at the start | `passport.md` | yes |
| calendar | rhythm of reviews: week, quarter, goal review | `schedule.json` |  |
| passport_version | version of the control passport; 0 means the passport is not approved | `channel.json` | yes |
| red_plan | proposal for action on a red parameter | `reports/` |  |
| competitors | the niche's competitor set | `niche/` |  |
| niche_videos | selected outlier videos | `niche/` |  |
| niche_measurements | measurements of the outliers' structure and packaging | `niche/` |  |
| niche_direction | the niche grows, shrinks or is not measured | `niche/` |  |
| niche_pack | niche norm pack with a version; empty at the start (the kit brings no norms of its own) | `niche/` | yes |
| topic_candidates | topic candidates with the reasoning | `niche/` |  |
| topic | the chosen topic with the goal it moves | `videos/<id>/` |  |
| author_inputs | the owner's own example, opinion and a fact with a source | `videos/<id>/` |  |
| script | script: lines with types, chapters, what to show, version line | `videos/<id>/` |  |
| test_plan | the test of this video: what is compared, sample, stopping rule; or no test | `videos/<id>/` |  |
| check_result | result of the script check | `session` |  |
| packaging | title and thumbnail concept | `videos/<id>/` |  |
| video_forecast | forecast in three parts with ranges and conditions | `videos/<id>/` |  |
| compliance | compliance list against the rules and constraints | `videos/<id>/` |  |
| video_register | video register with status; only grows | `videos/registry.csv` | yes |
| publishing_record | what was really published and when | `videos/<id>/` |  |
| line_timings | start time of each line in the published video | `videos/<id>/` |  |
| reading_schedule | reading deadlines for this video and the number of attempts | `schedule.json` |  |
| video_decisions | every decision of the owner for one video, in the owner's words with the date: voice and spare, music, thumbnail, title, reading times, what must not change; every production step reads it | `videos/<id>/` |  |
| visual_plan | for every line: what is on screen, its kind, the words on screen, the caption of a real person, the planned time | `videos/<id>/` |  |
| production_checks | result of each production check of one video: what was measured, passed or not, attempts | `videos/<id>/` |  |
| packaging_assets | thumbnail and title candidates with the reasoning and the small-size comparison | `videos/<id>/` |  |
| voice_samples | voice samples on the same text | `videos/<id>/` |  |
| voice | the full voice recording with its length and words per minute | `videos/<id>/` |  |
| music | the music track, licence, credit line and the mixing settings used | `videos/<id>/` |  |
| pictures | pictures and clips of the visual plan | `videos/<id>/` |  |
| animation_comparisons | for each clip: first and last frame next to the original picture, forbidden motions | `videos/<id>/` |  |
| montage | montage timeline (every item with start, end, kind, words, caption), sample and full render | `videos/<id>/` |  |
| production_record | where every file of the produced video is kept | `videos/<id>/` |  |
| forecast_log | forecast, fact, error, range hit; only grows | `forecasts.jsonl` | yes |
| forecast_error | fact minus forecast in three parts; line hits | `videos/<id>/` |  |
| new_problems | new problems after sorting | `session` |  |
| report | the finished report | `reports/` |  |
| owner_comment | the owner's comment on the report | `reports/` |  |
| rules | the rules version in force (script, packaging, topics) with grades | `rules.md` | yes |
| rules_log | what changed, why with numbers, the verdict later; only grows | `rules-log.md` | yes |
| cohorts | cohort table by rules version; loss by line type | `reports/` |  |
| evidence | evidence for each rule and the verdict on the previous version | `reports/` |  |
| change_proposal | proposal for rule changes | `reports/` |  |
| verifier_verdict | the independent verifier's verdict | `reports/` |  |
| calibration | base values of the forecasts, range width, share of range hits | `calibration.json` | yes |
| skills | skill content by zone with version, date and source; earlier versions stay | `skills/` | yes |
| skills_register | for each zone: version, last learning, last check, next check | `skills.json` | yes |
| learning_log | every source entry looked at, with the outcome; only grows | `learning-log.jsonl` | yes |
| source_list | defined learning sources by zone | `skills.json` | yes |
| skill_level | for one area of work (a gate 1 to 6 or a production zone): the best evidence grade of the rules and niche norms written for it: none, C test, C norm, B or A; from core/scripts/readiness.py skills | `skills.json` |  |
| new_entries | source entries newer than the last seen, with sorting | `learning-pending.json` |  |
| learning_summary | short summary for the owner | `reports/` |  |
| learning_decisions | the owner's decision on each point | `session` |  |

## External inputs

| Input | What it is |
|---|---|
| owner_command | what the owner writes to the system |
| owner_answer | the owner's answer to a question of the system (yes, no, corrections, a choice) |
| clock | system time (source: the computer); used for deadlines and the time of entries |
| channel_data | data from the owner's YouTube channel, read with their permission (API or browser); reading only, except publishing after the owner's yes |
| public_data | publicly visible data about other channels and videos |
| source_content | content of the defined official sources (section 15 of document 10) |
| kit_files | the unchangeable layer: the canon for YouTube channels (JMC-1-YT, §0 to §17), prompt, gate, scripts, with checksums |
| publisher_version | the kit publisher's latest version |
