#!/usr/bin/env bash
set -euo pipefail
ROOT="$(cd "$(dirname "$0")/.." && pwd)"
if [ "${1:-}" != "" ]; then
  mkdir -p "$1/.agents/skills"
  cp -R "$ROOT/.agents/skills/"* "$1/.agents/skills/"
  echo "Copied all skills to $1/.agents/skills"
else
  mkdir -p "$HOME/.gemini/config/skills"
  cp -R "$ROOT/.agents/skills/"* "$HOME/.gemini/config/skills/"
  echo "Synced all skills to $HOME/.gemini/config/skills"
fi
