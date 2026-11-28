# Runs on a schedule without the owner's computer

1. The channel folder lives in a private git repository (GitHub or similar) with `shared_history` set in `channel.json`; every session pulls before it works and pushes after (GATE step 1).
2. The access path is the API (reading/api.md), because the browser path needs the owner's computer and Chrome.
3. A scheduled task in the Claude app runs in the cloud once a week with the instruction "results, then the weekly control report", and sends the report to the owner.
4. `python core/scripts/setup_check.py scheduled` must show every line as ok before the schedule is created. Until then the weekly report waits for the owner's computer, and the panel says so.
