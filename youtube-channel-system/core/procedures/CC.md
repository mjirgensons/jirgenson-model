# CC: Channel control

Weekly control report, red protocol, quarterly review, maneuver, goal review, finishing or maintaining.

Entries: CC1 (guaranteed: PASE, MC); CC2 (guaranteed: PASE, MC); CC2f (guaranteed: PASE, MC); CC3 (guaranteed: PASE, MC); CC4b (guaranteed: PASE, MC); CC5 (guaranteed: PASE, MC); CC6 (guaranteed: PASE, MC).

## CC1 (script) Control report
Dashboard (parameter, goal, now, error, trend, zone); how many parameters in each zone; at which gates the channel's videos stop; plan against fact; two forecasts; the most dangerous event with a date; unanswered questions; reserve; costs. Order by information rank. If the channel has a video that is not in the register, queues a publishing record. Schedules the next week.
Reads: G, S, E, zone_state, plans, readings, channel_forecasts, waiting_owner, reserve, calibration, costs, mode, system_zone, channel_data, video_register, channel_gates, access_path, clock, state_history. Writes: channel_forecasts, most_dangerous_event, report, output, journal, event_queue.
Next: prepared → RETURN.
Canon: §14, §4.4, §3.7, §7.7

## CC2 (system) Immediate danger?
Red protocol, step 1: is there an immediate danger (platform warning, law, mandatory obligations).
Reads: event, zone_state, channel_data. Writes: journal.
Next: yes → CC2a; no → CC2b.
Canon: §3.4

## CC2a (owner) Reports at once
Reports to the owner at once; the protective action is in their hands.
Reads: owner_answer. Writes: decisions, output.
Next: taken note of → CC2b; no answer: the protocol goes on → CC2b.
Canon: §3.4

## CC2b (system) Freezes secondary work
Freezes secondary work; if there are several red ones, first the one that threatens the nearest irreversible loss, then by goal rank.
Reads: zone_state, G, most_dangerous_event. Writes: frozen, journal.
Next: frozen → CC2c.
Canon: §3.4

## CC2c (system) Action proposal
Levers that act on the red parameter, first at the first gate not passed; a package of actions is allowed; checks how the levers interact.
Reads: levers, indicator_chain, rules, hypotheses, zone_state, channel_gates. Writes: red_plan, output.
Next: prepared → CC2c1.
Canon: §3.4, §4.7

## CC2c1 (verifier) Independent verifier
An agent with a clean context checks the action proposal against the data and the canon; the verdict goes to the owner together with the proposal.
Reads: red_plan, readings, zones, kit_files. Writes: verifier_verdict.
Next: verdict added → CC2d.
Canon: §2.7

## CC2d (owner) Approves the action
The owner approves or changes the action.
Reads: red_plan, verifier_verdict, owner_answer. Writes: decisions, plans, waiting_owner, output, event_queue.
Next: approves → CC2e; changes → CC2c; no answer → WAIT.
Canon: §15.3

## CC2e (system) Incident report
Incident report; exit condition: the parameter is back in at least yellow by the exit threshold; check after each next reading.
Reads: red_plan, zones, clock. Writes: report, journal, event_queue, output.
Next: prepared → RETURN.
Canon: §3.3, §3.4

## CC2f (script) Exit check
Checks the exit condition; if met, unfreezes the work and records it; if not, schedules the next check.
Reads: zone_state, zones, readings. Writes: frozen, journal, output, event_queue.
Next: met: unfrozen → RETURN; not met: the protocol goes on → RETURN; not met after the set number of readings: the action must be reviewed → CC2c.
Canon: §3.3, §3.4

## CC3 (system) Quarterly review
Questions of stages 1 to 4 of the cycle; three offsets; plan against fact; whether to change the plan or the mode.
Reads: G, S, E, plans, factors, niche_direction, channel_forecasts, rules_log, system_indicators. Writes: report, output.
Next: prepared → CC3a.
Canon: §6, §9.6, §10

## CC3a (owner) Plan or maneuver
Owner: keep the plan, change the plan or start a maneuver.
Reads: report, owner_answer. Writes: decisions, waiting_owner, output, event_queue.
Next: keep → CC3c; change the plan → CC3b; maneuver → CC4; no answer → WAIT.
Canon: §9.2

## CC3b (system) Reworks the plans
Five questions for each plan, check of pairs, backward table; passport version plus one.
Reads: G, levers, conditions, factors, decisions. Writes: plans, passport_version.
Next: reworked → CC3c.
Canon: §5.2, §12.5, §9.2

## CC3c (system) Record and deadline
Entry in the journal; next review deadline.
Reads: clock. Writes: journal, event_queue.
Next: written → RETURN.
Canon: §9.6

## CC4 (system) Maneuver project
Launch conditions as measurable events; a corridor of allowed errors with checkpoints; a growth maneuver only when there are no red parameters.
Reads: G, zone_state, decisions, channel_forecasts. Writes: maneuver.
Next: no red ones, or it is a recovery maneuver → CC4a; there are red ones and it is a growth maneuver: postponed → CC3c.
Canon: §9.4, §9.5

## CC4a (owner) Approves the maneuver
The owner approves or rejects the maneuver; on approval the goals' trajectory and the mode change.
Reads: maneuver, owner_answer. Writes: decisions, mode, G, passport_version, event_queue, waiting_owner, output.
Next: approves → CC3c; rejects → CC3c; no answer → WAIT.
Canon: §1.8, §9.5

## CC4b (script) Maneuver checkpoint
Fact against the maneuver's corridor at this checkpoint; schedules the next checkpoint.
Reads: maneuver, readings, G, clock. Writes: journal, report, output, event_queue.
Next: in the corridor → RETURN; outside the corridor: an extra review → CC3; last checkpoint reached → CC4c.
Canon: §9.4

## CC4c (system) Maneuver finished
Entry into the new mode as approved in the maneuver plan: the mode is equilibrium again; entry.
Reads: maneuver. Writes: mode, journal, output.
Next: written → RETURN.
Canon: §9.4

## CC5 (system) Goal review
Once in 6 to 12 months, or when the conditions or priorities have changed.
Reads: G, decisions, factors. Writes: output.
Next: prepared → CC5a.
Canon: §9.2, §9.6

## CC5a (owner) Do the goals change
Owner: whether the goals or their order change.
Reads: owner_answer. Writes: decisions, waiting_owner, output, event_queue.
Next: they change → CC5b; does not change → CC3c; no answer → WAIT.
Canon: §1.2

## CC5b (system) Change of goals
Calls the goal part of entering control (from the goal candidates to the passport approval); records the change of goals.
Calls: EC:EC10.
Reads: nothing. Writes: nothing.
Next: goal part finished or parked → CC3c.
Canon: §1.8, §9.2

## CC6 (system) Finish or maintain
End of a series or project: what keeps the result; a slower rhythm.
Reads: G, plans, calendar. Writes: calendar, output.
Next: prepared → CC6a.
Canon: §6 (stage 8)

## CC6a (owner) Approves
The owner approves the new rhythm; the schedule is replanned.
Reads: owner_answer. Writes: decisions, journal, event_queue, waiting_owner, output.
Next: approves → RETURN; rejects: the rhythm stays as before → RETURN; no answer → WAIT.
Canon: §15.3
