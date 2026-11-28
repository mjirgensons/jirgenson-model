# AN: Answers, reminders and permissions

Answers the owner's questions within the model, reminds about unanswered ones, records changes of permissions and shows the control panel and the help.

Entries: AN1 (guaranteed: INIT, MC); AN2 (guaranteed: INIT, MC); AN3 (guaranteed: INIT, MC); AN4 (guaranteed: INIT, MC).

## AN1 (system) Answers a question
Answers within the model: only facts with a source, arithmetic shown, assumptions marked; platform facts only from dated skills or as something to check. If there is no passport yet, answers only from what has been read and says what is not measured. If the question is about a small thing (tags, hashtags, publishing time, settings), the answer is short and returns to the gate that stops the video.
Reads: owner_command, G?, S?, zone_state?, channel_gates?, readings, rules, skills, language. Writes: output.
Next: answered → RETURN.
Canon: §15.2, §15.3, §17.7

## AN2 (system) Reminds
Reminds about an unanswered question and schedules the next reminder; after the third reminder the question stays parked and is shown in the weekly report.
Reads: waiting_owner, clock. Writes: waiting_owner, output, event_queue.
Next: reminded → RETURN.
Canon: §15.3

## AN3 (system) Change of permissions
Handles the owner's answer to a permission question or their command to change permissions, the autonomy level, the access path, the language or the production profile (core/scripts/channel_profile.py): records the decision; after a yes puts the original event back in the queue; after a no the event is dropped.
Reads: owner_answer, owner_command, waiting_owner. Writes: permissions, autonomy_level, access_path, language, profile, waiting_owner, decisions, journal, event_queue, output.
Next: written → RETURN.
Canon: §15.3, §15.6

## AN4 (script) Panel and help
Script `core/scripts/panel.py`: the control panel (the system in order, readiness, every goal with now, target, error, zone and path, where the videos stop, skill by gate, who writes, what waits for the owner, the calendar, the last entries), or the help (what the owner can write, what the system does by itself, what is not in this version), or only the questions that wait. Shown in the owner's language with every number unchanged.
Reads: owner_command, G?, S?, E?, zone_state?, readiness?, waiting_owner, event_queue, journal, roles. Writes: output.
Next: shown → RETURN.
Canon: §14, §13
