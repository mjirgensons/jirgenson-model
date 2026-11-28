# Reading through the YouTube Analytics API (access path "api")

1. The owner creates the access themselves: a Google Cloud project with the "YouTube Analytics API" turned on, an OAuth client, and an access token with the read-only scope `https://www.googleapis.com/auth/yt-analytics.readonly` (for example from Google's OAuth 2.0 Playground). The system explains the steps and never asks for the token, never types it and never writes it anywhere.
2. The owner puts the token in the environment variable `YT_ACCESS_TOKEN`, or in a file of their own and names that file in `permissions.json` ("api_token_file"). A token expires; when a reading is refused for it, the owner renews it.
3. `python core/scripts/api_reader.py check` says whether the path is ready. `python core/scripts/api_reader.py video <id> --since <publishing date>` reads one video and takes the reading through the same checks as the browser path.
4. The Analytics API has no impressions and no click-through rate. Until the Reporting API's reach report or the browser fills them, gate 2 is not measured on this path, and the report says so.
