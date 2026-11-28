# ST: Start

First launch: channel folder, control test, permissions, access, autonomy level.

Entries: ST1 (guaranteed: MC).

## ST1 (system) Explains
Tells the owner what the system will do and in which order.
Reads: owner_command. Writes: output.
Next: told → ST2.
Canon: §15.3

## ST2 (system) Channel folder
Creates the channel folder on the owner's computer: empty passport, registers, journals, schedule; from the kit puts in the statistics catalog, the source list, the starting thresholds, and empty rules (R0) and niche norms: the kit brings no craft rules of its own; they are learned from measured sources with the owner's yes (LN) or given by the owner. Permissions at the start: nothing is permitted; autonomy level: observer; no access; who writes: not chosen; the language is the one of the owner's first message.
Reads: kit_files, owner_command, clock. Writes: passport_version, state_history, rules, rules_log, statistics_catalog, source_list, skills, skills_register, learning_log, niche_pack, calibration, video_register, forecast_log, readings, hypotheses, tests, decisions, journal, event_queue, waiting_owner, system_indicators, system_zone, control_test, frozen, learning_paused, anchor, anchor_time, costs, maneuver, active_process, access_path, language, thresholds, permissions, autonomy_level, access_ok, roles, profile, terms.
Next: created → ST3.
Canon: §14

## ST3 (script) Control test
Runs the control test with a known answer (eight deliberately planted errors) and the self-test of the kit (`core/scripts/selftest.py`) before the owner is asked anything.
Reads: kit_files, clock. Writes: control_test, system_zone.
Next: all caught → ST3a; one is not caught → ST9.
Canon: §15.4

## ST3a (owner) Terms
Before anything else, shows the terms in a few plain sentences (DISCLAIMER.md: provided as is, without warranty; no promise of views, subscribers or income; not financial, legal, medical or business advice; the owner decides and approves everything and is responsible for the channel and for following YouTube's terms, including its rule on automated access) and asks whether the owner agrees. The agreement is written in their own words (`init_channel.py --accept-terms`). Without it nothing else is asked or done.
Reads: owner_answer. Writes: terms, decisions, journal, waiting_owner, output, event_queue.
Next: agrees → ST4; does not agree: nothing more is done → RETURN; no answer → WAIT.
Canon: §15.1, §15.2, §15.6

## ST4 (owner) Permissions
Asks for permissions, only after the terms are agreed: read the channel's data, analyse, research the niche, give advice, write scripts; separately: automatic readings and automatic source checks.
Reads: owner_answer, terms. Writes: permissions, journal, waiting_owner, output, event_queue.
Next: reading permitted → ST4a; reading not permitted → ST6; no answer → WAIT.
Canon: §15.6

## ST4a (system) Comparison of access paths
Shows three paths (browser: reading/browser.md; API: reading/api.md, the only one that can run on a schedule without the owner's computer, reading/cloud.md; manual mode: reading/manual.md): what each can and cannot do, what needs to be set up, how fresh the data are; recommends a path for the owner's situation and asks which suits them. Says plainly that YouTube's Terms of Service forbid accessing the service by automated means without YouTube's prior written permission, so the browser path (an AI driving the owner's own Studio) is the owner's risk; the API path (YouTube's authorized means, under the YouTube API Services Terms) and the manual path (the owner's own exports) do not drive the site. `core/scripts/setup_check.py` checks the computer first.
Reads: permissions. Writes: output.
Next: shown → ST4b.
Canon: §15.6, §15.8

## ST4b (owner) Chooses the access path
The owner chooses: browser, API, both or manual mode. The choice can be changed later.
Reads: owner_answer. Writes: access_path, decisions, journal, waiting_owner, output, event_queue.
Next: browser, API or both → ST5a; manual mode → ST6; no answer → WAIT.
Canon: §15.3, §15.6

## ST5a (owner) Connecting
The system leads the owner step by step through connecting the chosen path. Browser: extension, sign-in, choosing the right channel. API: project, switching the API on, consent. Passwords and consent are entered only by the owner; the system neither sees nor asks for them.
Reads: access_path, owner_answer. Writes: journal, waiting_owner, output, event_queue.
Next: connected → ST5; fails or the owner changes their mind → ST4b; no answer → WAIT.
Canon: §15.6, §15.8

## ST5 (script) Access test
Tries the chosen path with one read request and checks that the open channel is the one the owner speaks about; nothing on the platform is changed.
Reads: channel_data, permissions, access_path. Writes: access_ok, journal.
Next: succeeds → ST7; fails: the owner chooses another path → ST4b.
Canon: §15.6

## ST6 (system) Manual mode
Manual mode by core/reading/manual.md: the Studio table export for the whole channel (`audit.py export`, numbers read in the Studio's language) and four screenshots per video after publishing; says what this limits.
Reads: nothing. Writes: access_ok, access_path, journal, output.
Next: recorded → ST7.
Canon: §15.3

## ST7 (owner) Autonomy level
The owner chooses: observer, adviser or operator.
Reads: owner_answer. Writes: autonomy_level, journal.
Next: chosen → ST8; no answer: stays observer → ST8.
Canon: §15.6

## ST8 (system) To entering control
Moves on to entering control.
Calls: EC.
Reads: nothing. Writes: nothing.
Next: entering control finished → RETURN.
Canon: §11

## ST9 (system) System red
Reports to the owner; work does not start until the checks are repaired; the repair is queued.
Reads: nothing. Writes: system_zone, learning_paused, event_queue, journal, output.
Next: reported → RETURN.
Canon: §15.4
