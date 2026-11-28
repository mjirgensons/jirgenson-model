# How to carry out the procedures

These procedures are generated from the algorithm source; corrections are made in the source, not here.

- Every event is handled by the main cycle: `MC.md`. It first runs the command frame (`CF.md`; the mechanical part is done by `core/scripts/gate.py`), then chooses the process by the routing rules and reads only that process's file.
- Step: the actor in brackets. The system is Claude within the canon and the prompt; a script is code from `core/scripts/`; the owner is a decision or an answer; the verifier is a separate agent with a clean context.
- RETURN: the process ends and control goes back to the caller. WAIT: the question, the step id, the call chain and the original event are written to `schedule.json` (waiting_owner); when the owner answers, the process resumes at this step.
- Reads with a question mark: the step must also work when the variable does not exist yet. Where each variable is stored: `01_data.md`.
- Every step can be repeated: before adding an entry to a file that only grows, check whether it is already there.
- Gates, the threshold order, the question rules and the comparison of access paths: `02_reference.md`.

## Events

| Event | What raises it | Where it goes |
|---|---|---|
| E_COMMAND: start | owner | ST1 if there is no channel folder; otherwise EC1 |
| E_COMMAND: new script | owner | VC0 |
| E_COMMAND: produce | owner (a video whose script was approved earlier) | VP1 |
| E_COMMAND: published / E_PUBLISHED | owner; CC1 and FB3 (notice a new video in the channel), PB5 (publishing record) | VC14 |
| E_COMMAND: results / E_READING | owner; VC16 (schedule), FB1a (moved), FB1c (no access) | FB1 |
| E_COMMAND: review / E_REVIEW | owner; FB15 (cohort reached the thresholds), RR1a and RR2a (postponed), SL8 (rule marked) | RR1 |
| E_COMMAND: learn / E_LEARNING_DUE | owner; EC23, SL9, SL1a, NR9 (deadline) | SL1 |
| E_COMMAND: publish | owner (a produced video, or one the owner made) | PB1 |
| E_COMMAND: learn a skill | owner (a missing skill for an area of work) | LN1 |
| E_UNKNOWN_INDICATOR | EC4, FB3 (a field in the data that is not in the catalog) | SL1 |
| E_WEEK | EC23, CC1 (next week), CC6a (the new rhythm) | CC1 |
| E_RED | FB6 (a parameter entered the red zone) | CC2 |
| E_RED_CHECK | CC2e, CC2f (after each next reading) | CC2f |
| E_QUARTER | EC23, CC3c | CC3 |
| E_MANEUVER_POINT | CC4a, CC4b (date of a maneuver checkpoint) | CC4b |
| E_GOAL_REVIEW | owner; EC23 (deadline), SL8 (goal marked) | CC5 |
| E_COMMAND: finish or maintain | owner | CC6 |
| E_CONTROL_TEST | EC23, SC2 (next deadline); owner ("self-test") | SC2 |
| E_SYSTEM_RED | MC6b, CF3, ST9, RR2a, SC2a, FB15 | SC1 |
| E_ANCHOR | start of a session, context compaction, clock (set time) | SC4 |
| E_REMINDER | any step with WAIT; CF7; AN2 (next reminder) | AN2 |
| E_ANSWER | the owner answers a parked question | the parked step (the process resumes there) |
| E_ANSWER to a permission question / E_COMMAND: permissions / E_COMMAND: profile | owner | AN3 |
| E_COMMAND: question | owner | AN1 |
| E_COMMAND: panel / help / questions | owner ("panel", "status", "help", "what can you do", "what do you wait for") | AN4 |
| A postponed event (any of the above) | AN3 (after the owner's yes puts the original event back in the queue) | the same handler as for the original event |
| E_STOP / E_RESUME | owner | MC9 / MC1 (in the main cycle) |

## Routing (step MC3), by priority

1. Stop command: MC9 at once.
2. No channel folder: only the process Start (ST) is allowed.
3. The control passport is not approved (passport_version is 0): only ST, EC with NR, SC and AN are allowed. New videos go to the audit (EC3, EC4), not to the video cycle; other events wait in the queue.
4. The system is red (system_zone): only SC (repair), AN (answers), FB (measuring) and CC1 (reporting) may run. Everything else is postponed. If a goal parameter turns red in this time, the owner sees it at once in the report, but the action proposal (CC2) is made only after the repair.
5. A goal parameter is red and the protocol has not started: CC2 before anything else (canon §3.4).
6. The red protocol is running (frozen): VC accepts only topics that act on the red parameter.
7. Other events by the table; when several wait, first the one that belongs to the higher ranked goal and the worse zone (canon §0.2, §3.5).

## Processes

| Code | Process | Entries | File |
|---|---|---|---|
| MC | Main cycle | MC1 | `MC.md` |
| CF | Command frame | CF1 | `CF.md` |
| ST | Start | ST1 | `ST.md` |
| EC | Entering control | EC1, EC10 | `EC.md` |
| NR | Niche research | NR1 | `NR.md` |
| LN | Learning a missing skill | LN1 | `LN.md` |
| VC | Video cycle | VC0, VC14 | `VC.md` |
| VP | Video production | VP1 | `VP.md` |
| PB | Publishing | PB1 | `PB.md` |
| FB | Feedback | FB1 | `FB.md` |
| RR | Rules review | RR1 | `RR.md` |
| SL | Self-learning | SL1 | `SL.md` |
| CC | Channel control | CC1, CC2, CC2f, CC3, CC4b, CC5, CC6 | `CC.md` |
| SC | System self-control | SC1, SC2, SC4 | `SC.md` |
| AN | Answers, reminders and permissions | AN1, AN2, AN3, AN4 | `AN.md` |
