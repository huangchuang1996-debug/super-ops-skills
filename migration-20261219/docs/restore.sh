#!/usr/bin/env bash
# Kavi migration restore: verify -> backup -> extract V01..V03 into $HOME -> counts
# Usage: bash restore.sh /path/to/kavi-migration-20261216
set -euo pipefail
PACK="${1:?usage: restore.sh /path/to/pack-dir}"
cd "$PACK"
echo "== 1. SHA256 verify =="
sha256sum -c SHA256SUMS.txt
echo "== 2. backup existing core files =="
BK="$HOME/pre-migration-backup-$(date +%Y%m%d-%H%M%S)"
mkdir -p "$BK"
for f in AGENTS.md SOUL.md IDENTITY.md USER.md MEMORY.md TOOLS.md memory; do
  [ -e "$HOME/$f" ] && cp -a "$HOME/$f" "$BK/" || true
done
echo "backup at $BK"
echo "== 3. extract volumes in order =="
for v in V01-core-identity-memory V02-all-custom-skills-connectors V03-super-brain-canonical; do
  echo "-- $v"
  cat "$v".tar.zst.part-* | zstd -dc -q | tar -xf - -C "$HOME"
done
echo "== 4. counts =="
echo "custom-skills dirs: $(find "$HOME/workspace/custom-skills" -mindepth 1 -maxdepth 1 -type d | wc -l)"
echo "SKILL.md files:     $(find "$HOME/workspace/custom-skills" -name SKILL.md | wc -l)"
echo "GOAL.md files:      $(find "$HOME/workspace/goals" -name GOAL.md | wc -l)"
echo "memory md files:    $(find "$HOME/memory" -name '*.md' | wc -l)"
ls -lh "$HOME/workspace/brain/index/brain.db" 2>/dev/null || true
echo "DONE. Next: read ~/MEMORY.md + docs/01 step 3-5 (reconnect accounts, do NOT auto-enable cron)."
