#!/usr/bin/env bash
set -euo pipefail
tmp="$(mktemp -d)"
trap 'rm -rf "$tmp"' EXIT
git clone --quiet --depth 1 https://github.com/dimokayt-ai/codex-website-skills.git "$tmp/skills"
python3 "$tmp/skills/setup.py"