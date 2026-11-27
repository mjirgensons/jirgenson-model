# CF: Command frame

Before every command makes sure that the model is loaded, the unchangeable layer is not changed, the context is not lost and the action is permitted.

Entries: CF1 (guaranteed: event).

## CF1 (system) Reads the model
Reads in full the canon for YouTube channels (§0 to §17) and the operating prompt: at the first command of a session, after context compaction and after the anchor's deadline. For other commands a mark that this was done in this session is enough; checksums are always checked.
Reads: kit_files. Writes: canon_ok.
Next: read → CF2.
Canon: §15.4

## CF2 (script) Checksums
Compares the checksums of the unchangeable layer's files with the recorded ones.
Reads: kit_files, canon_ok. Writes: checksums_ok.
Next: everything is there and matches, the channel folder exists → CF4 [guarantees: INIT]; everything is there and matches, no channel folder yet → CF8a; a file is missing, cut short or does not match → CF3.
Canon: §15.6

## CF3 (system) Stops
One sentence to the owner; the work does not go on. If the channel folder exists: an incident in the journal, the system zone red, the repair queued.
Reads: nothing. Writes: cf_ok, journal, system_zone, learning_paused, event_queue, output.
Next: stopped → RETURN.
Canon: §15.4

## CF4 (system) Anchor check
Reads the anchor, the passport version and the last journal entry; checks that they match and that the anchor is not older than the set time.
Reads: anchor, anchor_time, passport_version, journal, clock. Writes: nothing.
Next: match and not stale → CF6; do not match or stale → CF5.
Canon: §15.4

## CF5 (system) Rebuilds the anchor
Rebuilds the anchor from the files (passport, rules, zones, journal, parked questions).
Reads: passport_version, rules, system_zone, zone_state?, journal, waiting_owner, clock. Writes: anchor, anchor_time, journal.
Next: the files agree with each other → CF6; the files do not agree → CF3.
Canon: §15.4

## CF6 (system) Permission check
Checks whether the action the event needs is permitted at this autonomy level.
Reads: event, permissions, autonomy_level. Writes: nothing.
Next: permitted → CF8; not permitted → CF7.
Canon: §15.6

## CF7 (system) Permission question
Parks a question for the owner together with the original event; the action is not taken for now. AN3 handles the answer, and only after a yes does the event return to the queue.
Reads: event. Writes: waiting_owner, cf_ok, event_queue, journal, output.
Next: question parked → RETURN.
Canon: §15.3

## CF8 (system) System zone
Checks the system zone; if red, allows only measuring, reporting and repair.
Reads: system_zone, checksums_ok. Writes: learning_paused, cf_ok.
Next: frame done → RETURN.
Canon: §15.4

## CF8a (system) First launch
No channel folder yet: frame done; only the process Start is allowed.
Reads: checksums_ok. Writes: cf_ok.
Next: frame done → RETURN.
Canon: §15.6
