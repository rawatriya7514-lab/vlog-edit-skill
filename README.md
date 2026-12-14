# vlog-edit-skill

Permanent vlog, short-form reel, and YouTube video editing skill, ruleset, continuous learnings log, creator voice profile, and custom styles — packaged as an installable Agent Skill for Antigravity, Claude Code, Gemini CLI, Codex, and OpenCode.

## What's Included

```text
vlog-edit-skill/
├── SKILL.md                          # Agent Skill entrypoint & mandatory pre-edit checklist
├── install.sh                        # Installs/links skill into ~/.agents/skills & ~/.claude/skills
├── references/
│   ├── video-rules.md                # Permanent FFmpeg, audio, caption, reel & SEO gate rules
│   ├── LEARNINGS.md                  # Continuous learning log of corrections & root causes
│   ├── AGENTS.md                     # Strict agent operating rules
│   ├── GEMINI.md                     # Gemini CLI operating rules
│   └── voice.md                      # Creator voice & storytelling persona
└── styles/
    └── viral-village-25s/
        ├── STYLE.md                  # Style breakdown
        └── style.json                # Machine-readable style parameters
```

## Quick Install

```bash
git clone https://github.com/rawatriya7514-lab/vlog-edit-skill.git
cd vlog-edit-skill
chmod +x install.sh
./install.sh
```

This links `vlog-edit` into `~/.agents/skills/vlog-edit` and `~/.claude/skills/vlog-edit` so any compatible AI coding/video agent automatically discovers and follows it.
