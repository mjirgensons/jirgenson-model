# Jirgenson Model: YouTube channel system

A ready folder that lets Claude (Claude Code) run one YouTube channel by the Jirgenson Model: goals with zones, a forecast before every video, a check of the forecast after it, and a diagnosis of where each video stopped. It is not a single prompt. It is a fixed core (canon, operating prompt, written procedures, Python checks) and a channel folder that becomes the system's memory.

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
- **Use at your own risk.** Provided as is, without warranty of any kind. Not financial, legal or business advice.

## What you need

- A computer (Windows or Mac) with Python 3. The scripts use only the standard library; nothing else to install. Optional: ffmpeg, so that the system can measure audio length and compare animated clips with their pictures.
- A Claude account with Claude Code (install it from the official instructions at https://docs.claude.com).
- Google Chrome with the Claude in Chrome extension, if the system will read your channel through the browser.
- A YouTube channel, with you signed in to YouTube Studio yourself.

## Install

1. Unzip this folder somewhere on your computer, for example `Documents\youtube-system`.
2. Open the folder in Claude Code. `CLAUDE.md` tells Claude to run the session gate (`core/GATE.md`) before anything else.
3. Write "start" in your own language. The system checks itself, creates the channel folder and runs its control test. Only then does it ask you anything.
4. Choose what it may do (read the channel, analyse and advise, research the niche, write scripts), how it reads the channel (browser or by hand), and how much it does on its own (observer, adviser or operator).
5. The audit: the system reads the channel history, shows where the channel stands and asks only what it cannot read from the data. The readiness line shows the percent as you go.
6. It asks who writes your scripts and who makes the videos: you, your own agent or tool, the system, a separate writer session, or nobody (only the brief and advice).

Everyday commands, in your own words: "panel" (goals, state, zones and what waits for you, on one screen), "help" (everything you can write, and what is not in this version), "results", "new script", "produce", "review", "learn a skill", or any question about the channel.

## What is inside

- `CLAUDE.md`: the entry point for Claude Code.
- `core/GATE.md`: the session gate, run before every command.
- `core/canon/`: the canon for YouTube channels, JMC-1-YT v1.0 (sections §0 to §17, with the six gates in §17).
- `core/prompt/operating-prompt.md`: the operating prompt.
- `core/procedures/`: all 220 steps of the algorithm in 15 processes: video production, publishing and learning a missing skill included.
- `core/reading/browser.md`: how the channel is read through the owner's browser.
- `core/scripts/`: 25 Python scripts for everything that must be exact: the gates before every command and every production step, the control function (state, error, zones, the path to the deadline, forecast against fact), the readiness of the control function and the skill level, the control panel and help, the production profile and time budget, content rules, Shorts and made-for-kids gates, the Studio table export, chapters and clips, the brief for another writer, publishing, the API reader, the set-up check, intervals, the production checks, the journal.
- `core/MANIFEST.sha256`: checksums of the core. The gate stops if a core file was changed.

The channel folder `channel/` is created by the first start. Keep it: an update replaces only `core/`. Your channel's own style (thumbnails, voice, music, pictures) goes into `channel/skills/` after your yes; the production steps read it every time.

## The book and the model

- Book: *Steer, Don't Guess* by Martin Jirgenson, https://www.amazon.com/dp/B0HPBR6BNX
- The general canon and the blind-tested operating prompt: https://github.com/mjirgensons/jirgenson-model
- Blind test E5 of the operating prompt: https://doi.org/10.5281/zenodo.23964934

## Licence

Copyright (c) 2026 Martin Jirgenson. Licensed under the Creative Commons Attribution-NoDerivatives 4.0 International License (CC BY-ND 4.0): you may copy and share it, including commercially, with credit to Martin Jirgenson, and you may not distribute modified versions. Full text: https://creativecommons.org/licenses/by-nd/4.0/
