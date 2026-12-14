---
name: vlog-edit
description: Complete vlog, short-form reel, and YouTube video editing skill with permanent FFmpeg technical standards, audio ducking, meme SFX placement rules, Hindi Devanagari captioning, standalone reel constraints, continuous learnings log, creator voice profile, and pre-publish SEO gate.
---

# Vlog & Video Editing Skill (`vlog-edit`)

This skill encodes the permanent video editing rules, production standards, continuous learnings, creator voice profile, and custom editing styles for vlogs, YouTube Shorts, Instagram Reels, and long-form YouTube videos.

## Mandatory Pre-Edit Check (Read Before Any Edit)

Before generating scripts, slicing clips, placing meme SFX, adding subtitles, or rendering any video, **always read**:

1. **[references/video-rules.md](references/video-rules.md)** — Complete permanent technical and creative rules:
   - Resolution & aspect ratio (`1080x1920` 9:16 CFR `30fps`, `libx264`, `yuv420p`, timestamp hygiene)
   - Cuts, silence trimming, and creator face-hook framing (no chin/face scratching)
   - Hindi Devanagari (`NotoSansDevanagari`) & English captioning with safe-zone placement
   - Audio mixing & dynamic ducking (Vlog/Long-form: Raw `145%`, Voiceover `140%`, BGM `4-6%`, smart ducking to `20-25%` during VO)
   - Strict Meme SFX placement rules (ONLY in silent gaps / `khali jagah`, NEVER over speech or voiceover)
   - Standalone Reels Permanent Rule (`20-22s` total, `15-16s` active Voiceover + zero-overlap captions, visuals continuing to `20-22s`, ONLY Voiceover + Captions — ZERO BGM, ZERO SFX)
   - Visual scene context inspection before narration
   - Gemini TTS (`gemini-2.5-flash-preview-tts`, voice `Puck`) with multi-key rotation
   - Automatic Pre-Publish SEO Gate (`yt-seo`, `yt-package`, `yt-chapters`, `money-seo`, live YouTube Auto-Suggest, `title.py` linter, live public-link check)
2. **[references/LEARNINGS.md](references/LEARNINGS.md)** — Continuous learning log of past corrections, root-cause analyses, and permanent fixes.
3. **[references/voice.md](references/voice.md)** — Creator voice, tone, and storytelling persona.
4. **[references/AGENTS.md](references/AGENTS.md)** & **[references/GEMINI.md](references/GEMINI.md)** — Workspace operating rules and persistence guarantees.

## Custom Styles

- **[styles/viral-village-25s/STYLE.md](styles/viral-village-25s/STYLE.md)** & **[styles/viral-village-25s/style.json](styles/viral-village-25s/style.json)** — Custom measured editing style for fast-paced 25s village vlogs/shorts.

## Rule Persistence & Continuous Learning

- Never ignore or silently override saved rules in `references/video-rules.md` or `references/LEARNINGS.md`.
- Whenever the user gives new editing feedback or corrects an output, immediately update `video-rules.md` with exact technical parameters and append an incident record to `LEARNINGS.md`.
