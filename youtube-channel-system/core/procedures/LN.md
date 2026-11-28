# LN: Learning a missing skill

Before the system does a piece of work, checks whether it has a measured skill for it, says the level plainly, offers to learn from measured sources and lets the learned rules in only with the owner's yes.

Entries: LN1 (guaranteed: PASE, MC).

## LN1 (script) Skill check
Script `core/scripts/readiness.py skills`: for the area of work (gates 1 to 6 or a production zone) the rules in force and the niche norms with their grades; the level is the best grade found (none, C test, C norm, B, A) with what it means for the quality and for the forecast range.
Reads: rules, niche_pack, skills_register. Writes: skill_level.
Next: C norm or higher: the level is said with the work → RETURN; none or only C test → LN2.
Canon: §4 (A4.4), §7.1

## LN2 (system) Says the level and offers
Says plainly: for this work I have no measured skill (or only advice from others); I can do it, but the quality is not proven and the forecast range will be wide. Offers the choices: (1) only the brief and advice from what I have; (2) I learn first: I measure the structure of the niche's outlier videos, about 10 with transcripts, make starting rules from them as borrowed norms and show them to you before I use them; (3) you give me material you trust (videos, a creator you follow) and I measure it the same way; (4) a separate writer session on the same channel folder writes, and I check it like any other writer; (5) while learning, start with the kit's starter tests (core/rules/starter.md, grade C test, not measured on any channel). Says how long learning takes. Says that videos with advice about the craft enter only as tests, while measured outlier videos enter as borrowed norms.
Reads: skill_level, permissions, roles. Writes: output.
Next: told → LN3.
Canon: §15.3, §4 (A4.4, A4.5, A4.6)

## LN3 (owner) Chooses
The owner chooses one of the four; the choice of a writer is kept.
Reads: owner_answer. Writes: roles, decisions, waiting_owner, output, event_queue.
Next: only the brief and advice → LN8; learn from the niche's outlier videos → LN4; learn from material the owner gives → LN4; a separate writer session → LN9; start with the kit's starter tests → LN7; no answer → WAIT.
Canon: §15.3

## LN4 (system) Learns
Calls the niche research for this area: the outlier videos, or the owner's material as the competitor set; their data and transcripts; the structure measurement; the norm pack. Only the structure is measured; no text is copied. If niche research is not permitted, the permission question comes first.
Calls: NR.
Reads: nothing. Writes: nothing.
Next: norms measured → LN5; nothing measured: no outliers or no transcripts → LN8.
Canon: §4 (A4.6), §11

## LN5 (system) Shows what was learned
Before anything is used: each new rule in plain words with its basis (how many of how many videos), its grade C norm, the gate it serves, what it will change in the next script, and what it does not prove (the form of a successful video, not its effect on this channel's viewers).
Reads: niche_pack. Writes: output.
Next: shown → LN6.
Canon: §4 (A4.6), §15.5

## LN6 (owner) Approves the rules
The owner approves, changes or rejects each rule.
Reads: niche_pack, owner_answer. Writes: decisions, waiting_owner, output, event_queue.
Next: approves some or all → LN7; rejects all → LN8; no answer → WAIT.
Canon: §15.3

## LN7 (system) Starting rules
The rules the owner approved (learned ones, or the kit's starter tests the owner chose). If the rules are at R0 and empty, they become R0 with the date; otherwise they go to the next rules review as a proposal, and its limits apply. The rules log and the skills register get the area, the date and the next check. Then the skill check runs again.
Reads: rules, decisions, niche_pack. Writes: rules, rules_log, skills_register, journal.
Next: written → LN1.
Canon: §4 (A4.5)

## LN8 (system) Back to the work
Returns to the step that called, with the level said in the output; the forecast range follows it.
Reads: skill_level. Writes: output.
Next: returned → RETURN.
Canon: §15.1, §7.6

## LN9 (system) Separate writer session
Prepares the start text for a writer session: it reads the same channel folder, takes the brief of the video, writes only the script of that video, records its own actions in the journal and never changes rules, goals, forecasts or the passport. The script it returns is checked like any other (VC7).
Reads: roles. Writes: output.
Next: prepared → RETURN.
Canon: §6, §15.6
