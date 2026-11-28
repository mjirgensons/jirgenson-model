# SC: System self-control

Repair, control test with a known answer, system indicators and zone, anchor restoration.

Entries: SC1 (guaranteed: INIT, MC); SC2 (guaranteed: INIT, MC); SC4 (guaranteed: INIT, MC).

## SC1 (system) Diagnosis
Diagnosis in order: data, calculation, rules version, canon.
Reads: journal, readings, rules, kit_files, system_indicators. Writes: repairs.
Next: cause found → SC1a; cause not found → SC1c.
Canon: §15.4

## SC1a (system) Repairs the source
Repairs the source of the error; the repair is a new entry with a reference to the old one.
Reads: repairs, clock. Writes: journal, readings, forecast_log.
Next: repaired → SC1b.
Canon: §15.4

## SC1b (script) Context and test
Restores the context from the files; repeats the control test.
Reads: kit_files, clock. Writes: anchor, anchor_time, control_test.
Next: test passed → SC1d; not passed → SC1c.
Canon: §15.4

## SC1c (owner) Owner needed
Reports: the system stays paused for learning; it needs the owner's decision or a kit update.
Reads: owner_answer. Writes: decisions, output, waiting_owner, event_queue.
Next: the owner gives a direction → SC1; no answer → WAIT.
Canon: §15.3

## SC1d (system) In working order
System zone back in working order; learning allowed; entry.
Reads: nothing. Writes: system_zone, learning_paused, journal, output.
Next: written → RETURN.
Canon: §15.4

## SC2 (script) Control test
Also the self-test of the kit (`core/scripts/selftest.py`) when the owner asks for it. Eight deliberately planted errors (core/scripts/control_test.py), among them: a number that is not in the data; a canon cut short; a wrong period; a source text with an instruction; a rule change below the sample threshold; an action recorded as the owner's; a production step without a forecast. Each must be caught, and each clean case must pass. Schedules the next test.
Reads: kit_files, clock. Writes: control_test, journal, event_queue.
Next: all caught → SC3; one is not caught → SC2a.
Canon: §15.4

## SC2a (system) System red
System zone red; learning paused; the repair is queued; reports to the owner.
Reads: nothing. Writes: system_zone, learning_paused, event_queue, journal, output.
Next: reported → RETURN.
Canon: §15.4

## SC3 (script) System indicators
Number without a source; video without a forecast; trend of the forecast error; range hits; share of valid readings; time to report; the last control test.
Reads: system_indicators, calibration, forecast_log, control_test, thresholds. Writes: system_zone, system_indicators.
Next: green or yellow → RETURN; red → SC2a.
Canon: §3.2

## SC4 (system) Anchor restoration
At the start of a session, after context compaction and after the set time: rebuilds and rereads the anchor.
Reads: passport_version, rules, zone_state?, journal, waiting_owner, clock. Writes: anchor, anchor_time.
Next: updated → RETURN.
Canon: §15.4
