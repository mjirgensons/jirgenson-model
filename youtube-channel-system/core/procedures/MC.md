# MC: Main cycle

Takes events, runs the frame, routes, calls the process, checks the output, records, answers.

Entries: MC1 (guaranteed: nothing).

## MC1 (system) Waits for an event
Waits for an event: an owner command, a deadline from the schedule or a data event. At the start of a session first: if the previous process was left unfinished (the session broke off), its event is taken again; then the missed deadlines. Sets the failure counter to zero.
Bound: the cycle is endless on purpose: the step waits for the next event.
Reads: event_queue?, active_process?, owner_command, clock. Writes: event, failure_count.
Next: stop command → MC9; any other event → MC2.
Canon: §0.2

## MC2 (system) Command frame
Runs the command frame (gate, checksums, anchor, permissions, system zone).
Calls: CF.
Reads: event, cf_ok. Writes: nothing.
Next: frame done, the channel folder exists → MC3 [guarantees: INIT]; frame done, there is no channel folder yet → MC3a; the frame stopped the work → MC8 [guarantees: output].
Canon: §15.4

## MC3 (system) Routing
Routes: which goal the event belongs to, which zone the parameter is in, whether it matters more than the work in progress; chooses the process by the routing rules and records it as started. If what was said answers a parked question, restores its event and call chain, and the route is the parked step. If it is not clear whether it is an answer or a new command, asks again.
Reads: event, G?, zone_state?, system_zone, frozen, learning_paused, passport_version, waiting_owner. Writes: route, event, active_process, journal.
Next: route chosen → MC4.
Canon: §0.2, §3.5

## MC3a (system) First launch
No channel folder yet: the route is Start (ST1); other commands are not accepted for now.
Reads: event. Writes: route.
Next: the route is Start → MC4.
Canon: §11

## MC4 (system) Runs the process
Runs the chosen process from its entry step or resumes the parked step. The process returns when it is finished or when it parks a question for the owner.
Calls: ST, EC, VC, VP, PB, FB, RR, SL, LN, CC, SC, AN, AN:AN4.
Reads: route. Writes: output.
Next: the process returned or waits for the owner → MC5 [guarantees: INIT].
Canon: §0.1

## MC5 (script) Output check
Checks the output: the prompt's self-check list; a script compares every number and date with the data files. For rule changes, goal changes and the red protocol an independent check happens in the process itself (RR7, EC21b, CC2c1).
Bound: after the second failure in a row the work goes to MC6b, not back to MC6.
Reads: output, readings, forecast_log, G?, rules, journal, failure_count. Writes: output_ok, failure_count.
Next: in order → MC7; error, first time → MC6; error, second time in a row → MC6b.
Canon: §15.2, §15.4

## MC6 (system) Repairs the output
Diagnosis in order: data, calculation, rules version, canon; corrects the output.
Reads: output, readings, rules. Writes: output, journal.
Next: repaired → MC5.
Canon: §15.4

## MC6b (system) Incident
Records an incident; the system zone turns red; learning is paused; the repair is queued; the owner is told only what has been checked.
Reads: output. Writes: system_zone, learning_paused, event_queue, active_process, journal, output.
Next: recorded → MC8.
Canon: §15.4

## MC7 (system) Record
Writes the event to the control journal, rebuilds the anchor, records costs, removes the mark of the started process. Changes that need the owner's yes have already received it in the process.
Reads: output, output_ok, clock. Writes: journal, anchor, anchor_time, costs, active_process.
Next: written → MC8.
Canon: §15.6

## MC8 (system) Answer
Answers the owner in their language: the result in the first sentence; a question if the process waits.
Reads: output, language?. Writes: nothing.
Next: answered → MC1.
Canon: §15.3, §15.7

## MC9 (system) Stopped
Stop: all readings and learning on the schedule switched off; an entry in the journal if the channel folder exists; the system answers only the resume command.
Reads: clock. Writes: journal, event_queue.
Next: the owner resumes → MC1.
Canon: §15.6
