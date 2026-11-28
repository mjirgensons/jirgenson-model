# Jirgenson Model: YouTube channel system

A ready folder that lets Claude (Claude Code, also in the Claude desktop app) run one YouTube channel by the Jirgenson Model: goals with zones, a forecast before every video, a check of the forecast after it, and a diagnosis of where each video stopped. It is not a single prompt. It is a fixed core (canon, operating prompt, written procedures, Python checks) and a channel folder that becomes the system's memory.

Page with the plain-language description: https://sundeco.ca/steer-dont-guess/tools/youtube-channel-system/

## Read this first

- **No promises.** It does not promise views, subscribers or income.
- **It prepares, you approve.** It prepares the whole publication (script, title, thumbnail, description, chapters, playlist, end screen, cards, settings) and publishes only after your "yes" for that video. It never deletes anything. It checks the package and publishes through your browser only after your recorded yes for that video; this upload has not yet been tried on a real channel.
- **It makes the video step by step, and checks each step.** After the script: a visual plan, thumbnail and title, voice, music, pictures and animation, montage. Before every step a script prints the step, your decisions for this video and your channel's skills, so nothing depends on what the model remembers. The checks measure (how long each picture stays on screen, the speech pace, the music settings, whether an animated clip still looks like the original picture), and nothing is shown to you before they pass. You approve a short sample before the full video is rendered.
- **It shows how far the setting up is.** Until your control passport is approved, every question starts with one line: how many percent of the control function are in place and what is needed next from you. It asks only what only you can decide (goals, their order, zones, constraints, who writes); everything else it reads from the data.
- **It says when it has no skill.** The kit brings no ready craft rules. Before it writes anything for which it has no measured rule, it tells you so and offers a choice: only the brief and advice, learning first from the structure of your niche's outlier videos (shown to you before it is used), learning from material you give, or a separate writer session. Whoever writes, the script is checked against the brief before the forecast. The brief is a file (videos/<id>/brief.md) and the writer puts the script into the video's inbox folder.
- **It works the way you work.** A production profile says what the system does for you and what stays yours (only analysis, scripts, thumbnail and title, or the whole video), your formats (long, Shorts, recorded episodes, animation), free or paid tools, your hours a week, and content rules for money, health or children (made for kids).
- **Built, not yet tried on a real channel:** reading through the YouTube API, the upload itself, runs on a schedule while your computer is off. `help` lists them.
- **No passwords.** It never asks for or types passwords, codes or keys. You sign in yourself.
- **Your decisions stay yours.** Goals, their order, thresholds, rules and permissions are written only after your "yes", in your words.
- **Language.** All files are in English. The system talks to you and writes scripts in the language you use for your channel.
- **Use at your own risk.** Provided as is, without warranty of any kind. Not financial, legal, medical or business advice. Read DISCLAIMER.md; the first session asks you to agree to it.

## What you need and how to install

Follow **START-HERE.md**: it is written for someone who has never used a terminal. In short:

- A Claude plan that includes Claude Code (Pro, Max, Team or Enterprise) and the Claude desktop app (its **Code** tab), or Claude Code in a terminal.
- Python 3 on your computer (the system checks this itself and tells you what to do). Optional: ffmpeg, only when the system makes your videos.
- Your YouTube channel. You choose how the system reads it: files you export from YouTube Studio, the YouTube API, or your browser with the Claude in Chrome extension (YouTube's Terms of Service forbid automated access without YouTube's permission, so that choice and its risk are yours; see DISCLAIMER.md).
- No GitHub account is needed; a private repository helps only for several computers, scheduled runs or backup.

The first session: the system tests itself ("Self-test: N of N passed"), asks you to agree to DISCLAIMER.md, then asks only what only you can decide, with the readiness shown before every question.

Everyday commands, in your own words: "panel", "help", "results", "new script", "produce", "publish", "review", "learn a skill", "self-test", or any question about the channel.

## What is inside

- `CLAUDE.md`: the entry point for Claude Code.
- `core/GATE.md`: the session gate, run before every command.
- `core/canon/`: the canon for YouTube channels, JMC-1-YT v1.0 (sections §0 to §17, with the six gates in §17).
- `core/prompt/operating-prompt.md`: the operating prompt.
- `START-HERE.md`, `DISCLAIMER.md`: how to start, and the terms you agree to.
- `core/procedures/`: all 221 steps of the algorithm in 15 processes: video production, publishing and learning a missing skill included.
- `core/reading/`: how the channel is read: by hand (`manual.md`), through the API (`api.md`, `cloud.md`) or through the owner's browser (`browser.md`).
- `core/rules/`: content rules (money, health, children), starter tests, free tools. `core/publishing/`: the upload procedure. `core/setup.md`: setting up step by step.
- `core/scripts/`: 24 Python scripts for everything that must be exact: the gates before every command and every production step, the control function (state, error, zones, the path to the deadline, forecast against fact), the readiness of the control function and the skill level, the control panel and help, the production profile and time budget, content rules, Shorts and made-for-kids gates, the Studio table export, chapters and clips, the brief for another writer, publishing, the API reader, the set-up check, intervals, the production checks, the journal.
- `core/MANIFEST.sha256`: checksums of the core. The gate stops if a core file was changed.

The channel folder `channel/` is created by the first start. Keep it: an update replaces only `core/`. Your channel's own style (thumbnails, voice, music, pictures) goes into `channel/skills/` after your yes; the production steps read it every time.

## The book and the model

- Book: *Steer, Don't Guess* by Martin Jirgenson, https://www.amazon.com/dp/B0HPBR6BNX
- The general canon and the blind-tested operating prompt: https://github.com/mjirgensons/jirgenson-model
- Blind test E5 of the operating prompt: https://doi.org/10.5281/zenodo.23964934

## Licence

Copyright (c) 2026 Martin Jirgenson. Licensed under the Creative Commons Attribution-NoDerivatives 4.0 International License (CC BY-ND 4.0): you may copy and share it, including commercially, with credit to Martin Jirgenson, and you may not distribute modified versions. Full text: https://creativecommons.org/licenses/by-nd/4.0/
