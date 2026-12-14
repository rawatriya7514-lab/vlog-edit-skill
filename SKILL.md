---
name: ves-master
description: VES Master — Viral Vlog Editor & YouTube SEO Expert. Universal AI video editing skill with permanent FFmpeg technical standards, smart audio ducking, silent-gap-only meme SFX rules, Hindi Devanagari captioning, standalone 20-22s reel constraints, continuous learnings log, creator voice profile, and mandatory pre-publish SEO gate. Compatible with Antigravity, Claude Code, OpenCode, Codex, and Gemini CLI.
license: MIT
compatibility: Universal Agent Skill (Antigravity, Claude Code, OpenCode, OpenAI Codex CLI, Gemini CLI, Cursor, Windsurf). Requires ffmpeg/ffprobe for video rendering.
metadata:
  author: rawatriya7514-lab
  version: "1.2.0"
  tag: "Viral Vlog Editor & YouTube SEO Expert"
  category: video-editing
---

# VES Master (`ves-master`)
> **Viral Vlog Editor & YouTube SEO Expert**

Universal editing skill for **vlogs, YouTube Shorts, Instagram Reels, and long-form YouTube videos**. Designed to work identically across **Antigravity, Claude Code, OpenCode, Codex, and Gemini CLI**.

---

## 1. Mandatory Pre-Edit Check (Read First)

Before writing a script, slicing clips, placing meme SFX, generating TTS, adding subtitles, or rendering any video, **read and enforce**:

1. **[references/video-rules.md](references/video-rules.md)** — Permanent FFmpeg, framing, audio, caption, reel, and SEO gate specifications.
2. **[references/LEARNINGS.md](references/LEARNINGS.md)** — Continuous learning log of real user corrections, root-cause analyses, and permanent fixes.
3. **[references/voice.md](references/voice.md)** — Creator voice persona, Hinglish/Hindi tone, and storytelling style.
4. **[references/AGENTS.md](references/AGENTS.md)** & **[references/GEMINI.md](references/GEMINI.md)** — Rule-persistence guarantees (never silently override or regress on saved rules).

---

## 2. How the Pipeline Works

```mermaid
flowchart TD
    A["User Request (Vlog / Reel / Short)"] --> B["1. Pre-Edit Rule Gate\nRead video-rules.md + LEARNINGS.md + voice.md"]
    B --> C["2. Visual Scene Analysis\nExtract frames via ffmpeg & inspect actual objects/setting"]
    C --> D{"Format?"}

    D -- "Vlog / Long-Form" --> E1["3A. Script & Gemini TTS\n(Puck voice, multi-key rotation)"]
    E1 --> F1["4A. Audio Mix & Smart Ducking\nRaw 145% | VO 140% | BGM 4-6%\nDuck raw to 20-25% during VO"]
    F1 --> G1["5A. Meme SFX Placement\nSTRICTLY in silent gaps (khali jagah)\nNEVER over speech or VO"]

    D -- "Standalone Reel (20-22s)" --> E2["3B. Tight 15-16s VO Script\nVisuals continue cleanly to 20-22s"]
    E2 --> F2["4B. Clean Audio Track\nONLY Voiceover + Captions\nZERO BGM | ZERO SFX"]

    G1 --> H["6. Render & Typography\n1080x1920 9:16 | 30fps CFR | libx264 yuv420p\nNotoSansDevanagari captions in safe zone"]
    F2 --> H

    H --> I["7. Pre-Publish SEO Gate\nyt-seo + yt-package + yt-chapters + money-seo\nYouTube Auto-Suggest + title.py + link check"]
    I --> J{"User Feedback?"}
    J -- "Correction" --> K["8. Continuous Learning Loop\nUpdate video-rules.md + append LEARNINGS.md"]
    K --> B
    J -- "Approved" --> L["Ready to Publish"]
```

---

## 3. Core Non-Negotiable Rules Summary

| Area | Permanent Rule |
|---|---|
| **Video Spec** | `1080x1920` (9:16), `30fps` CFR, `libx264`, `yuv420p`, `setsar=1`, `setpts=PTS-STARTPTS` |
| **Face Hook** | Show creator face cleanly for `2.5s - 3.5s` at start; cut **before** any face/chin scratching |
| **Scene Context** | Always extract & inspect frames before narrating (never guess props/setting) |
| **Captions** | `NotoSansDevanagari` (zero tofu `□`), safe zone above bottom `400px` & below top `300px` |
| **Vlog Audio** | Raw `145%`, Voiceover `140%`, BGM `4-6%`, duck raw to `20-25%` only during VO |
| **Meme SFX** | **ONLY** in silent gaps (`khali jagah`). **NEVER** over speech or voiceover |
| **Standalone Reel** | `20-22s` total, `15-16s` VO + zero-overlap captions, visuals to `20-22s`, **ZERO BGM / ZERO SFX** |
| **Pre-Publish Gate** | Auto-run `yt-seo`, `yt-package`, `yt-chapters` (long-form), `money-seo`, Auto-Suggest, `title.py` |

---

## 4. YouTube Upload & Pre-Publish SEO Automation (`scripts/`)

Before uploading or scheduling any video, always run the **Pre-Publish SEO Gate** and use the bundled scripts in `scripts/`:

1. **Install dependencies (one-time):** `pip install -r scripts/requirements.txt`
2. **Authenticate YouTube Data API v3:** `python3 scripts/auth.py` (uses `~/youtube_manager/client_secret.json` → saves `token.json`)
3. **Lint Title & Thumbnail Pairing:**
   ```bash
   python3 scripts/title_lint.py --title "Your Video Title" --thumb "THUMB TEXT"
   ```
4. **Resumable Upload + Custom Thumbnail:**
   ```bash
   python3 scripts/upload_video.py \
     --file output.mp4 \
     --title "Your SEO Title" \
     --desc "SEO description with chapters & tags" \
     --tags "vlog,hindi vlog,village vlog" \
     --privacy public \
     --thumb thumbnail.jpg
   ```
5. **Update Metadata on Existing Video:**
   ```bash
   python3 scripts/update_video.py --id VIDEO_ID --title "New Title" --desc "..." --tags "..."
   ```

## 5. Custom Styles

- **[styles/viral-village-25s/STYLE.md](styles/viral-village-25s/STYLE.md)** & **[styles/viral-village-25s/style.json](styles/viral-village-25s/style.json)** — Measured fast-paced 25s village vlog/short style.

---

## 6. Continuous Learning Rule

Whenever the user corrects an edit or introduces a new constraint:
1. Never silently override an older rule if there is a conflict — confirm with the user first.
2. Immediately record technical parameters in `references/video-rules.md`.
3. Append the incident, root cause, and permanent fix to `references/LEARNINGS.md`.
