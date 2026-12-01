# Google Flow ↔ GLOBAL AI WORLD (GitHub)

## Connection type

Google Flow currently has no official public API / API key for direct programmatic generation. This integration is therefore an **export → local import → GitHub code/versioning** workflow, not a live API connection.

Official Google help:
- Flow data export with Google Takeout: https://support.google.com/labs/answer/17571126
- Download individual Flow assets: https://support.google.com/flow/answer/16935308

## One-time setup

1. Sign in to the Google Account used for Flow at https://takeout.google.com/.
2. Choose **Deselect all**, then select **Flow**.
3. Create a ZIP export and download it.
4. On the Windows laptop, open PowerShell in the GLOBAL-AI-WORLD repository folder.
5. Run:

```powershell
python scripts/init_studio_db.py
python scripts/import_google_flow_export.py "$env:USERPROFILE\Downloads\takeout-*.zip"
```

If PowerShell does not expand the wildcard to one file, replace the path with the exact ZIP filename. Alternatively, extract the ZIP and pass the extracted Takeout folder path.

## What the importer does

- Imports supported video, image and audio files into `studio/imports/google-flow/`.
- Reads paired Flow metadata JSON files when present.
- Records file hashes, media type, model name and prompt/attribution notes in `studio/global_ai_world.db`.
- Skips duplicate media by SHA-256.
- Keeps large media files on the laptop instead of committing them to GitHub.

## Important

- This is a one-way import. Generating a video still happens inside Google Flow.
- The user must download/export Flow data; this repository cannot access a private Google account by itself.
- Do not place Google passwords, session cookies, browser profiles, or access tokens in GitHub.
- Review Google Flow's terms and the applicable model/asset terms before commercial reuse.
- Push code changes to GitHub normally. Keep large generated media in local storage or a separately approved media store.
