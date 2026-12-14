#!/bin/sh
set -eu

SKILL_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
SKILL_NAME="vlog-edit"
MODE="${1:-global}"

link_skill() {
  target_parent="$1"
  mkdir -p "$target_parent"
  ln -sfn "$SKILL_DIR" "$target_parent/$SKILL_NAME"
  echo "  [OK] $target_parent/$SKILL_NAME"
}

if [ "$MODE" = "--local" ] || [ "$MODE" = "-l" ]; then
  echo "Installing $SKILL_NAME skill into current project ($(pwd))..."
  link_skill "$(pwd)/.agents/skills"
  link_skill "$(pwd)/.claude/skills"
  link_skill "$(pwd)/.opencode/skills"
  link_skill "$(pwd)/.codex/skills"
  link_skill "$(pwd)/.gemini/skills"
  echo "Done! Project-local skill links created."
  exit 0
fi

echo "Installing $SKILL_NAME skill globally for all supported AI agents..."
# Antigravity & Universal Agent Skills
link_skill "$HOME/.agents/skills"
# Claude Code
link_skill "$HOME/.claude/skills"
# OpenCode (both XDG config and legacy dotdir)
link_skill "$HOME/.config/opencode/skills"
link_skill "$HOME/.opencode/skills"
# OpenAI Codex CLI
link_skill "$HOME/.codex/skills"
# Gemini CLI
link_skill "$HOME/.gemini/skills"

echo ""
echo "Installed $SKILL_NAME across Antigravity, Claude Code, OpenCode, Codex, and Gemini CLI."
echo "Tip: Run './install.sh --local' inside any project repo to link it locally as well."
