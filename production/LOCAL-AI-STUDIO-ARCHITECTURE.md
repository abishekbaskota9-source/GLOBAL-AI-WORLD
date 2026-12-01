# GLOBAL AI WORLD — Local AI Production Studio

## Operating model
The Windows NVIDIA laptop is the compute host. GitHub stores source code, workflow definitions, prompt/storyboard specifications and release artifacts. GitHub-hosted runners are not used for heavy diffusion/video inference.

## Open-source stack
- **ComfyUI** — local node-based image/video generation server and workflow API.
- **Image models** — SDXL or another locally runnable model selected after GPU VRAM detection; use model weights only under their actual license.
- **Video models** — LTX-Video / supported ComfyUI video workflows, selected only if the GPU has sufficient VRAM. Low-VRAM mode or short clips may be required.
- **Voice** — Piper local TTS with a Nepali voice model where a compatible, properly licensed model is available. Voice model license and attribution are tracked separately.
- **Editing** — FFmpeg for assembly, crop, subtitles, audio mix and H.264/AAC export.
- **Orchestration** — Python.
- **Production database** — SQLite locally; no cloud database or paid account required for the single-user studio.
- **Website** — GitHub Pages dashboard as the control surface; local generation runs on the laptop.

## Production stages
1. Brief and episode plan.
2. Storyboard and scene prompts.
3. Generate stills and/or moving clips through ComfyUI.
4. Generate narration locally.
5. Edit and synchronize video/audio/subtitles with FFmpeg.
6. Validate resolution, duration, codecs, audio and asset provenance.
7. Export final MP4 and production manifest.

## Important constraints
- "Open source" code does not mean every model checkpoint, voice, music track, dataset or generated asset is unrestricted. Check the individual model and asset license before commercial use.
- GitHub Actions free hosted runners are not a free GPU farm. A self-hosted runner only works while the owner's own compatible computer is powered on and connected.
- An NVIDIA GPU is not enough information to promise video generation: exact GPU model and VRAM determine which model and resolution are practical.
- This system does not claim a video exists until a rendered MP4 passes validation.
- SQLite is the local project/asset ledger, not a source of AI compute.

## First-run checklist
- Windows 10/11, Git, Python 3.10+ and FFmpeg.
- NVIDIA driver installed and `nvidia-smi` works.
- Confirm GPU name and VRAM before choosing model weights.
- Install and launch ComfyUI locally; verify its API at `http://127.0.0.1:8188`.
- Import a tested workflow compatible with the installed ComfyUI nodes and chosen model.
- Run a single 512px image test before attempting video.
- Run a short video test before a full episode.
