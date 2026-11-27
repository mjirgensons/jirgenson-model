# Jirgenson Model: YouTube channel system (v0.3, preview)

A ready folder that lets Claude (Claude Code) run one YouTube channel by the Jirgenson Model: goals with zones, a forecast before every video, a check of the forecast after it, and a diagnosis of where each video stopped. It is not a single prompt. It is a fixed core (canon, operating prompt, written procedures, Python checks) and a channel folder that becomes the system's memory.

Page with the plain-language description: https://sundeco.ca/steer-dont-guess/tools/youtube-channel-system/

## Read this first

- **Preview.** The system has been built and run on one channel. The canon and the operating prompt for YouTube channels have not yet been blind-tested with a model. It does not promise views, subscribers or income.
- **It only reads and suggests.** It publishes nothing, deletes nothing and changes nothing in YouTube Studio. You upload and publish yourself.
- **No passwords.** It never asks for or types passwords, codes or keys. You sign in yourself.
- **Your decisions stay yours.** Goals, their order, thresholds, rules and permissions are written only after your "yes", in your words.
- **Language.** The canon, the prompt, the scripts and the reading procedure are in English. The step-by-step procedures in `core/procedures/` are still in Latvian; an English translation will follow. The system talks to you and writes scripts in the language you use for your channel.
- **Use at your own risk.** Provided as is, without warranty of any kind. Not financial, legal or business advice.

## What you need

- A computer (Windows or Mac) with Python 3. The scripts use only the standard library; nothing else to install.
- A Claude account with Claude Code (install it from the official instructions at https://docs.claude.com).
- Google Chrome with the Claude in Chrome extension, if the system will read your channel through the browser.
- A YouTube channel, with you signed in to YouTube Studio yourself.

## Install

1. Unzip this folder somewhere on your computer, for example `Documents\youtube-system`.
2. Open the folder in Claude Code. `CLAUDE.md` tells Claude to run the session gate (`core/GATE.md`) before anything else.
3. Write "start" in your own language. The system checks itself, creates the channel folder and runs its control test. Only then does it ask you anything.
4. Choose what it may do (read the channel, analyse and advise, research the niche, write scripts), how it reads the channel (browser or by hand), and how much it does on its own (observer, adviser or operator).
5. The audit: the system reads the channel history, shows where the channel stands and asks only what it cannot read from the data.

Everyday commands, in your own words: "results", "new script", "published", "review", "learn", or any question about the channel.

## What is inside

- `CLAUDE.md`: the entry point for Claude Code.
- `core/GATE.md`: the session gate, run before every command.
- `core/canon/`: the canon for YouTube channels, JMC-1-YT v1.0 (sections §0 to §17, with the six gates in §17).
- `core/prompt/operating-prompt.md`: the operating prompt.
- `core/procedures/`: all 176 steps of the algorithm in 12 processes.
- `core/reading/browser.md`: how the channel is read through the owner's browser.
- `core/scripts/`: 12 Python scripts for everything that must be exact (gates, intervals, checks, the journal).
- `core/MANIFEST.sha256`: checksums of the core. The gate stops if a core file was changed.

The channel folder `channel/` is created by the first start. Keep it: an update replaces only `core/`.

## The book and the model

- Book: *Steer, Don't Guess* by Martin Jirgenson, https://www.amazon.com/dp/B0HPBR6BNX
- The general canon and the blind-tested operating prompt: https://github.com/mjirgensons/jirgenson-model
- Blind test E5 of the operating prompt: https://doi.org/10.5281/zenodo.23964934

## Licence

Copyright (c) 2026 Martin Jirgenson. Licensed under the Creative Commons Attribution-NoDerivatives 4.0 International License (CC BY-ND 4.0): you may copy and share it, including commercially, with credit to Martin Jirgenson, and you may not distribute modified versions. Full text: https://creativecommons.org/licenses/by-nd/4.0/
