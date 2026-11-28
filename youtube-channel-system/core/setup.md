# Setting up, step by step (for an owner who has never used a terminal)

Every step ends with a check the system runs itself; you only do what the step says and tell it when you are done.

1. Install the Claude desktop app and sign in. Open a new conversation, choose "Add folder" and pick the unzipped kit folder. Write "start".
2. The system runs `python core/scripts/setup_check.py`. If Python is missing it says so. Then: on Windows, download Python from python.org, run the installer and tick "Add python.exe to PATH"; on a Mac, download it from python.org and open the installer. Tell the system "done"; it runs the check again. Nothing else needs to be installed.
3. The check says the kit files are unchanged and the folder can be written. Then the system creates your channel folder and runs its control test.
4. Only if the system will make your videos (production profile): it asks you to install ffmpeg and checks it the same way.
5. Choose how the system reads your channel: your browser (Claude in Chrome), the API (reading/api.md) or files you send (reading/manual.md).
6. Runs on a schedule while your computer is off are possible only with the API path and a channel folder in a private repository (reading/cloud.md). `python core/scripts/setup_check.py scheduled` says what is missing.
