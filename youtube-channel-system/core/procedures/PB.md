# PB: Publishing

From a finished video to a published one. The package and its check always; the upload only when the production profile gives publishing to the system, after the owner's yes for this video, private first. Otherwise the checked package goes to the owner, who uploads it.

Entries: PB1 (guaranteed: PASE, MC).

## PB1 (system) Package
Prepares videos/<id>/publish.json: the final video file and thumbnail, the title and description from the approved packaging, chapters from the line timings (or chapters.py for recorded material), credits, tags, playlist, audience by the profile (made for kids), altered or synthetic content, visibility (private unless the owner says otherwise) or the time, end screen and cards.
Reads: video_register, packaging?, line_timings?, profile, music?, video_decisions?. Writes: publish_package.
Next: prepared → PB2.
Canon: §15.6, §17.8

## PB2 (script) Package check
Script `core/scripts/publish.py check`: files, thumbnail size, title and description limits, no < or >, chapters, tags, audience against the profile, altered or synthetic content answered, visibility, content rules; and the owner's DECISION to publish this video in their own words.
Bound: no more than 3 repair attempts; after that the owner sees the problems at step PB3.
Reads: publish_package, profile, journal. Writes: check_result.
Next: everything holds → PB4; only the owner's yes is missing → PB3; the package holds and the profile gives publishing to the owner: the package is handed over → PB6; something to fix, attempts left → PB1; something to fix after the last attempt → PB3.
Canon: §2.3, §15.6

## PB3 (owner) Yes to publish
Shows the package in one screen (title, thumbnail, time, audience, what is still wrong) and asks for the owner's yes for this video. The yes is written as a DECISION with their words.
Reads: publish_package, owner_answer. Writes: decisions, journal, waiting_owner, output, event_queue.
Next: yes → PB2; changes → PB1; no answer → WAIT.
Canon: §15.3, §15.6

## PB4 (system) Upload
By core/publishing/browser.md: uploads as private unless the owner's decision names another visibility, and fills everything exactly from the package; before the last click runs the package check again, which passes only with the owner's DECISION for this video, and says in one sentence what is being published and when.
Reads: publish_package, access_path, journal. Writes: output.
Next: published or scheduled → PB5; the owner stops it → RETURN.
Canon: §15.6

## PB6 (owner) The owner uploads
Hands over the checked package (files and every field to paste) and waits until the owner says it is published, with the address.
Reads: publish_package, owner_answer. Writes: output, waiting_owner, event_queue.
Next: published by the owner → PB5; no answer → WAIT.
Canon: §15.6

## PB5 (script) Record
Script `core/scripts/publish.py record` (with `--by-owner` when the owner uploaded): the publishing record, the journal entry and the event that plans the readings (VC14 to VC16).
Reads: publish_package, journal. Writes: publishing_record, event_queue, journal.
Next: written → RETURN.
Canon: §2.5
