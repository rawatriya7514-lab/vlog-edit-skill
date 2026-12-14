#!/bin/sh
set -eu

SKILL_DIR="$(CDPATH= cd -- "$(dirname -- "$0")" && pwd)"
SKILL_NAME="vlog-edit"

mkdir -p "$HOME/.agents/skills" "$HOME/.claude/skills"

ln -sfn "$SKILL_DIR" "$HOME/.agents/skills/$SKILL_NAME"
ln -sfn "$SKILL_DIR" "$HOME/.claude/skills/$SKILL_NAME"

echo "Installed $SKILL_NAME skill:"
echo "  -> $HOME/.agents/skills/$SKILL_NAME"
echo "  -> $HOME/.claude/skills/$SKILL_NAME"
