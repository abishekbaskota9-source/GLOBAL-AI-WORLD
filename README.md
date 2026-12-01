# GLOBAL AI WORLD

**Tagline:** UNDERSTAND AI. USE AI. BUILD THE FUTURE.

This repository contains the production workspace for GLOBAL AI WORLD video episodes. Episode 06 is planned as a 5-minute, 9:16 vertical Nepali-language AI news and intelligence video.

## Episode 06 production status

- Editorial brief and storyboard: included
- Nepali narration draft: included
- Asset checklist and render pipeline: included
- Real footage, final voice recording, and final MP4: not yet supplied/rendered

## Build the MP4

1. Add nine vertical scene clips named `scene_01.mp4` through `scene_09.mp4` in `assets/scenes/`.
2. Add the final narration audio as `assets/narration.wav`.
3. Add the synchronized subtitle file as `assets/subtitles.srt`.
4. Run **Actions → Render Episode 06 → Run workflow**.
5. Download the generated MP4 from the workflow artifacts.

Scene clips should be 1080x1920, H.264 video, 30 fps, and prepared in the intended order. The workflow does not fabricate footage or voice audio; it renders supplied production assets.

## Editorial integrity

Episode scripts must distinguish confirmed facts, analysis, and opinion. Add a source URL and publication date for every time-sensitive factual claim in `production/episode-06-source-ledger.csv`. Do not publish unverified figures or breaking-news claims.

## Brand rules

- Brand: GLOBAL AI WORLD
- Tagline: UNDERSTAND AI. USE AI. BUILD THE FUTURE.
- Language: Nepali (Devanagari), with standard English AI terminology where useful
- Format: 9:16 vertical, target duration 300 seconds
- Narration: professional male documentary / professor-style voice
- Do not add other channel or agency branding.
