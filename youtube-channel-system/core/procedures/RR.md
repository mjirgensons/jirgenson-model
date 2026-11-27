# RR: Rules review

Changes lever settings only after a measurement: promotes, removes, adds, reverts; new version; refining the forecasts.

Entries: RR1 (guaranteed: PASE, MC).

## RR1 (system) Learning paused?
Checks whether learning is paused.
Reads: learning_paused. Writes: nothing.
Next: not paused → RR2; paused → RR1a.
Canon: §15.4

## RR1a (system) Postponed
Reports: the review is postponed until the system is repaired; puts the review back in the queue.
Reads: nothing. Writes: output, event_queue.
Next: reported → RETURN.
Canon: §15.4

## RR2 (script) Drift check
Rereads the canon; checks the history against the writing gate: a source for every number; a forecast before publishing for every published video; all fields for the goals.
Reads: kit_files, readings, forecast_log, video_register, G. Writes: journal, system_indicators.
Next: no defects → RR3; there are defects → RR2a.
Canon: §15.4

## RR2a (system) To repair
Hands the defects to repair: system zone red, learning paused; puts the review back in the queue after the repair.
Reads: nothing. Writes: system_zone, learning_paused, event_queue, journal, output.
Next: handed over → RETURN.
Canon: §15.4

## RR3 (script) Cohort table
One row for each rules version, weighted by unique viewers; loss by line type; packaging and topic indicators.
Reads: readings, video_register, rules, forecast_log. Writes: cohorts.
Next: drawn up → RR4.
Canon: §2.4, §2.5

## RR4 (system) Verdict on the previous one
If the previous version's cohort has 300 unique viewers: helped, did not help or unclear.
Reads: cohorts, rules_log. Writes: rules_log, evidence.
Next: judged or not enough data → RR5.
Canon: §4.7

## RR5 (system) Proposal
For each rule the evidence and one proposal: promote, keep, remove, add; revert the version if it did not help. Below the sample threshold: not enough data, no change. Change places are first taken by rules that act on the channel's first gate not passed.
Reads: cohorts, evidence, rules, niche_pack, hypotheses, tests, channel_gates. Writes: change_proposal.
Next: prepared → RR6.
Canon: §4.7, §9.2

## RR6 (script) Limits
No more than 3 changes; no more than 12 active rules of the craft; changes only for new scripts.
Reads: change_proposal, rules. Writes: change_proposal.
Next: there are change proposals → RR7; no changes → RR10.
Canon: §4.7

## RR7 (verifier) Independent verifier
An agent with a clean context checks the proposal against the data and the canon.
Bound: after the second disagreement the proposal is no longer reworked; the owner decides.
Reads: change_proposal, cohorts, kit_files. Writes: verifier_verdict.
Next: agrees → RR8; disagrees the first time → RR5; disagrees a second time: both views go to the owner → RR8.
Canon: §2.7

## RR8 (owner) Owner's decision
The owner decides on each change.
Reads: change_proposal, verifier_verdict, owner_answer. Writes: decisions, waiting_owner, output, event_queue.
Next: at least one accepted → RR9; all rejected → RR10; no answer → WAIT.
Canon: §15.3

## RR9 (system) New version
A new rules version with a date; journal line: what changed, why with numbers, cohort numbers before. If a gate threshold was changed in the review, it is written with the new source and date.
Reads: change_proposal, decisions, rules, thresholds, cohorts, clock. Writes: rules, thresholds, rules_log, journal.
Next: written → RR10.
Canon: §9.2

## RR10 (script) Refining the forecasts
Base values from the channel's own cohorts; range width from the errors so far; how often the fact hits the range.
Reads: forecast_log, cohorts. Writes: calibration, system_indicators.
Next: refined → RR11.
Canon: §7.6

## RR11 (system) Review report
Report: cohorts, evidence, changes or not enough data, the next review.
Reads: cohorts, change_proposal, rules, calibration. Writes: report, output, journal.
Next: prepared → RETURN.
Canon: §14
