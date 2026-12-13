#!/usr/bin/env bash
# Symlink every skill in skills/ into each agent's skills folder.
# Usage: ./install.sh [dir ...]   (default: ~/.claude/skills)
# Re-run after adding a skill. Edits to the repo take effect immediately (they're symlinks).
set -euo pipefail

repo="$(cd "$(dirname "$0")" && pwd)"
[ $# -gt 0 ] || set -- "$HOME/.claude/skills"

for dest in "$@"; do
  mkdir -p "$dest"
  for skill_md in "$repo"/skills/*/SKILL.md; do
    [ -e "$skill_md" ] || continue
    dir="$(dirname "$skill_md")"
    name="$(basename "$dir")"
    target="$dest/$name"
    if [ -e "$target" ] && [ ! -L "$target" ]; then
      echo "skip  $target: a real folder, not a link (move it aside first)"
      continue
    fi
    ln -sfn "$dir" "$target"
    echo "link  $target  ->  ${dir#"$repo"/}"
  done
done
