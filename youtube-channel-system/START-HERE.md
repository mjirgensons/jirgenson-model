# Start here: the YouTube channel system (Jirgenson Model)

This folder turns Claude into a controller for your YouTube channel. You set the goals. It reads your numbers, tells you how far the channel is from each goal, writes a forecast before every video and checks it after, and tells you which of six gates your videos stop at. It never publishes or changes anything without your "yes" for that exact thing.

Read DISCLAIMER.md before you start. You will be asked to agree to it.

## What you need (about 20 minutes the first time)

1. **A Claude plan that includes Claude Code**: Pro, Max, Team or Enterprise. The free plan does not include it.
2. **The Claude desktop app** for Windows or Mac, from claude.ai/download. It includes Claude Code in its **Code** tab; you do not need a terminal.
3. **Python 3** on your computer. The system checks this itself in step 6 and tells you exactly what to do if it is missing (core/setup.md).
4. Your YouTube channel, and about 20 minutes for the first conversation.

You do not need a GitHub account (see "Where your data lives" below).

## Install, step by step

1. **Download** the zip file and **unzip** it into a folder of your own, for example `Documents/youtube-system`. Do not run it from inside the zip or from the Downloads folder you clean up.
2. **Open the Claude desktop app** and sign in.
3. Click the **Code** tab at the top of the sidebar.
4. Under the prompt box, choose the environment **Local**, then the folder control, **Open folder…**, and pick the `youtube-system` folder you unzipped.
5. Set the permission mode under the prompt box to **Manual** for the first session, so you see and approve every step the system takes.
6. Type **start** (in your own language) and press Enter.

## What happens in the first session

1. The system checks itself: the kit files, Python, its own control test with eight planted errors, and a self-test of the whole chain on a throw-away folder. You see one line: "Self-test: N of N passed". If anything fails, it tells you in one sentence what to do and stops.
2. It shows the terms in a few plain sentences and asks whether you agree. Nothing else happens before your yes.
3. It asks what it may do (read your channel, analyse, advise, write scripts) and how it reads your numbers:
   - **files you send** (the safest start: you export the table from YouTube Studio and give it the file),
   - **the YouTube API** (you create the access yourself; needed for runs while your computer is off),
   - **your browser** (Claude drives your own YouTube Studio; YouTube's Terms of Service forbid automated access without YouTube's permission, so this choice and its risk are yours).
4. It reads your channel and shows where it stands: every number with its source.
5. It asks only what only you can decide: your goals and their order, what the channel will never do, where danger starts for each goal, who writes your scripts and makes your videos, your hours a week. Before every question you see how far the setting up is ("Readiness: 64%").
6. You approve the control passport. From then on, write in your own words: "results", "new script", "publish", "panel", "help", or any question.

**Stuck at any point?** Write **help**. Write **panel** to see everything on one screen. Write **self-test** to check the system again.

## Where your data lives

Everything stays in the `channel/` folder inside this folder, on your own computer: your goals, readings, forecasts, decisions and the journal of everything the system did. Nothing is sent anywhere except what Claude and YouTube themselves process when you use them.

**Why a local folder:** nothing to set up, nobody else can see it, and it works on the first day.

**When GitHub (or another git service) helps, and only then:**
- you work from two computers or in several Claude sessions at once, and want one shared history;
- you want the weekly report while your computer is off (this also needs the API path, see core/reading/cloud.md);
- you want a backup with full history.

Then put the folder in a **private** repository. The system checks the shared history before every command and stops if two copies went apart.

## What is in this folder

| Path | What it is |
|---|---|
| START-HERE.md | this page |
| DISCLAIMER.md | the terms you agree to |
| README.md | what the system does, in more detail |
| CLAUDE.md | the entry point Claude reads first; do not edit |
| core/ | the system: the canon, the operating prompt, the procedures, the scripts, the content rules; do not edit (it checks itself against a manifest) |
| channel/ | your channel's data; created at the first start |

## Updating, stopping, removing

- **Update:** download the new zip, replace the `core/` folder and the files next to it, keep your `channel/` folder. Then write "self-test".
- **Stop:** write "stop". The system stops all work until you write "resume".
- **Remove:** delete the folder. Nothing else was installed except the Claude app and Python.
