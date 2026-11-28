# Publishing through the owner's browser (process PB)

> YouTube's Terms of Service forbid accessing the service by automated means without YouTube's prior written permission. Uploading through the owner's browser is therefore the owner's choice and risk; say so before the first upload. The alternative that does not drive the site: the owner uploads the package by hand, and `publish.py record` is run afterwards.

1. `python core/scripts/publish.py check --video <id>` must pass. It checks the package (video file, thumbnail 1280x720 under 2 MB, title up to 100 characters, description up to 5000 characters without < or >, chapters, tags, audience, altered or synthetic content, visibility, content rules) and that the journal holds the owner's DECISION in their own words to publish this video. If it does not pass, nothing is uploaded.
2. Open YouTube Studio for the right channel (reading/browser.md step 1) and choose Create > Upload videos. Upload the video file from `videos/<id>/` with the browser's file upload.
3. Fill in, exactly from `publish.json`: title, description, thumbnail, playlist, audience (made for kids or not), altered or synthetic content, tags, language, category, captions. Add the end screen and the cards named in the package.
4. Set the visibility or the time from the package. Before the last click (Publish or Schedule), run `publish.py check` again: it passes only with the owner's DECISION in their own words for this video (step PB3). Say in one sentence what is being published and when. Without that decision the click is never made.
5. Read the video's address, then run `python core/scripts/publish.py record --video <id> --url <address>`. It writes the publishing record, the journal entry and queues the readings (VC14 to VC16).
