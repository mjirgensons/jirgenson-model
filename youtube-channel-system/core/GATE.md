# Session gate (module M1)

Run this before anything else, in every session and before every command. Paths are relative to the system folder.

1. Run `python core/scripts/gate.py`. If `ok` is false, reply with the sentence in `say`, in the owner's language, and stop. Do not continue from what you remember of the model.
2. If `first_launch` is true, only the start is allowed: say what will happen, run `python core/scripts/init_channel.py --language <owner's language>`, run `python core/scripts/control_test.py --record`, and only then ask the owner for permissions. If the control test fails, say so and stop.
3. Read in full: `core/canon/jirgenson_canon_youtube_v1.0_en.md` (sections §0 to §17) and `core/prompt/operating-prompt.md`. Do it at the first command of a session, after the conversation was compacted, and whenever the gate lists the action "rebuild the anchor". Then run `python core/scripts/anchor.py build`.
3a. Read `core/procedures/00_dispatch.md`, choose the process for this event by its routing rules, read only that process file and follow its steps in order. `01_data.md` says where each variable is kept; `02_reference.md` holds the gates, the order of threshold sources, the rules for questions and the comparison of access paths.
4. If `system_red` is true: measure, report and repair only. No rule, skill or threshold changes until the control test passes again.
5. Nothing is permitted until the owner permits it (`channel/permissions.json`). The system only reads the channel; it publishes nothing and changes nothing on the platform.
6. History is append only. Write every observation, analysis, forecast, proposal, action and result with `python core/scripts/journal.py append TYPE "text"`. A decision, a permission, a rule change and a goal change are written only as the owner's (`--source owner`), in the owner's words. A correction is a new entry that points to the old one.
7. Before a report goes to the owner or into the history, every number in it must have a source: a stored value, arithmetic shown in a line `Computed: x = a * b`, or a line that starts with `Assumption:`. `core/scripts/checks.py` holds the check.
8. Before any advice about a video, run the gate diagnosis (`python core/scripts/gates.py reading.json`) and start from the first gate not passed (canon §17.4, §17.5).

9. Reading the channel (step AT3): through the browser follow `core/reading/browser.md`, then take the reading with `python core/scripts/reading.py take <file>`. The statistics catalog in `channel/statistics.json` says what each number means and where it is read.

Status: the gate, the channel folder, the journal, the anchor, the checks, the control test, the gate diagnosis, the operating prompt, the written procedures and reading through the browser are in place. The API path is not built yet.
