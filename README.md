<p align="center">
  <img src="assets/banner.png" alt="VES Master — Viral Vlog Editor &amp; YouTube SEO Expert" width="100%" />
</p>

# 🎬 VES Master (`ves-master`)
**Viral Vlog Editor & YouTube SEO Expert**

> **Live Website:** https://rawatriya7514-lab.github.io/vlog-edit-skill/

Universal **Vlog, Reels & YouTube Video Editing Agent Skill** — built to work seamlessly across **Antigravity, Claude Code, OpenCode, OpenAI Codex CLI, Gemini CLI**, and any Agent-Skills-compatible assistant.

It packages all permanent FFmpeg technical standards, audio ducking rules, silent-gap-only meme SFX placement, Hindi Devanagari captioning, standalone 20–22s reel rules, continuous learnings, creator voice profile, and custom editing styles into a single portable skill repository.

---

## 🌐 Universal Multi-Agent Architecture

Every major AI coding agent discovers the exact same `SKILL.md`, `references/`, and `styles/` via a single `install.sh` command:

```mermaid
flowchart LR
    Repo["📦 vlog-edit-skill\n(SKILL.md + references/ + styles/)"] --> Installer["⚙️ install.sh"]

    Installer --> AG["Antigravity\n~/.agents/skills/vlog-edit"]
    Installer --> CC["Claude Code\n~/.claude/skills/vlog-edit"]
    Installer --> OC["OpenCode\n~/.config/opencode/skills/vlog-edit\n~/.opencode/skills/vlog-edit"]
    Installer --> CX["OpenAI Codex CLI\n~/.codex/skills/vlog-edit"]
    Installer --> GC["Gemini CLI\n~/.gemini/skills/vlog-edit"]

    AG & CC & OC & CX & GC --> Enforce["Strict Pre-Edit Rule Gate\nvideo-rules.md + LEARNINGS.md + voice.md"]
```

---

## 🔄 How the Editing Pipeline Works (Workflow Graph)

```mermaid
flowchart TD
    Start(["🎥 Raw Vlog / Clips"]) --> Gate["1. Mandatory Pre-Edit Check\nRead video-rules.md, LEARNINGS.md, voice.md"]
    Gate --> Vision["2. Visual Scene Context Analysis\nExtract frames with ffmpeg & inspect real setting/props"]
    Vision --> Branch{"3. Output Format?"}

    Branch -- "Vlog / Long-Form Edit" --> ScriptVO["4A. Script + Gemini TTS (Puck)\nMulti-key rotation + Hinglish persona"]
    ScriptVO --> AudioMix["5A. Smart Audio Ducking\nRaw 145% | VO 140% | BGM 4-6%\nDuck raw to 20-25% ONLY during VO"]
    AudioMix --> SFX["6A. Meme SFX Placement\nSTRICTLY in silent gaps (khali jagah)\nNEVER over dialogue or VO"]

    Branch -- "Standalone Reel (20-22s)" --> ReelScript["4B. Tight 15-16s Active VO\nVisuals continue cleanly to 20-22s"]
    ReelScript --> ReelAudio["5B. Pure Audio Spec\nONLY Voiceover + Captions\nZERO BGM | ZERO SFX"]

    SFX --> Render["7. Render & Hindi Captions\n1080x1920 (9:16) | 30fps CFR | libx264 yuv420p\nNotoSansDevanagari (no tofu □) in UI safe zone"]
    ReelAudio --> Render

    Render --> SEO["8. Automatic Pre-Publish SEO Gate\nyt-seo + yt-package + yt-chapters + money-seo\nLive YouTube Auto-Suggest + title.py + link check"]
    SEO --> Review{"9. User Review"}
    Review -- "Needs Fix / New Rule" --> Learn["10. Continuous Learning Loop\nUpdate video-rules.md + append LEARNINGS.md"]
    Learn --> Gate
    Review -- "Approved" --> Done(["🚀 Ready to Publish"])
```

---

## 🤖 Supported AI Agents

| Agent / CLI | Global Skill Path | Project-Local Path (`--local`) | Status |
|---|---|---|---|
| **Antigravity** | `~/.agents/skills/vlog-edit` | `./.agents/skills/vlog-edit` | ✅ Supported |
| **Claude Code** | `~/.claude/skills/vlog-edit` | `./.claude/skills/vlog-edit` | ✅ Supported |
| **OpenCode** | `~/.config/opencode/skills/vlog-edit`<br>`~/.opencode/skills/vlog-edit` | `./.opencode/skills/vlog-edit` | ✅ Supported |
| **OpenAI Codex CLI** | `~/.codex/skills/vlog-edit` | `./.codex/skills/vlog-edit` | ✅ Supported |
| **Gemini CLI** | `~/.gemini/skills/vlog-edit` | `./.gemini/skills/vlog-edit` | ✅ Supported |

---

## ⚡ Quick Install

### Global Install (Recommended — works across all projects & agents)

```bash
git clone https://github.com/rawatriya7514-lab/vlog-edit-skill.git
cd vlog-edit-skill
chmod +x install.sh
./install.sh
```

### Project-Local Install (Inside a specific video workspace)

```bash
/path/to/vlog-edit-skill/install.sh --local
```

> **Note:** Also copies/works alongside `AGENTS.md` and `GEMINI.md` in `references/` if your agent reads root-level workspace instructions.

---

## 📁 Repository Structure

```text
vlog-edit-skill/
├── SKILL.md                          # Universal Agent Skill definition & workflow
├── README.md                         # Documentation, architecture & Mermaid graphs
├── install.sh                        # Cross-agent installer (global & --local)
├── scripts/
│   ├── auth.py                       # YouTube Data API v3 OAuth2 setup
│   ├── yt_client.py                  # Auto-refreshing YouTube API client
│   ├── upload_video.py               # 10MB chunk resumable uploader + thumbnail setter
│   ├── update_video.py               # Update title, description & tags on live videos
│   ├── title_lint.py                 # Title + thumbnail pairing SEO linter
│   └── requirements.txt              # Python API dependencies
├── references/
│   ├── video-rules.md                # Permanent FFmpeg, audio, caption, reel & SEO rules
│   ├── LEARNINGS.md                  # Continuous learning log (incidents & root causes)
│   ├── AGENTS.md                     # Strict operating & rule-persistence rules
│   ├── GEMINI.md                     # Gemini CLI operating rules
│   └── voice.md                      # Creator voice & Hinglish storytelling persona
└── styles/
    └── viral-village-25s/
        ├── STYLE.md                  # Measured fast-paced 25s village vlog style guide
        └── style.json                # Machine-readable style parameters
```

---

## 🚀 YouTube Upload & SEO Automation

`ves-master` includes production-ready YouTube Data API v3 upload & SEO scripts in [`scripts/`](scripts/):

```bash
# 1. Install dependencies
pip install -r scripts/requirements.txt

# 2. Authenticate once (reads client_secret.json -> saves token.json)
python3 scripts/auth.py

# 3. Lint title & thumbnail pairing before publishing
python3 scripts/title_lint.py --title "Gaon Ka Desi Vlog 2026" --thumb "GAON VLOG"

# 4. Upload video with resumable 10MB chunks + custom thumbnail
python3 scripts/upload_video.py \
  --file final_reel.mp4 \
  --title "Gaon Ka Desi Vlog 2026" \
  --desc "Full story + chapters..." \
  --tags "hindi vlog,gaon vlog,village life" \
  --privacy public \
  --thumb thumb.jpg
```

---

## 🧠 Continuous Learning & Rule Persistence

This skill is designed to **never regress** on past mistakes:
- Every user correction is logged in [references/LEARNINGS.md](references/LEARNINGS.md) with the **User Correction**, **Root Cause**, and **Permanent Solution**.
- Technical parameters (FFmpeg filters, audio dB/volumes, font paths, caption safe zones, TTS fallbacks) are codified in [references/video-rules.md](references/video-rules.md).
- Old rules are **never** silently overridden — any conflicting new preference requires explicit user confirmation.
