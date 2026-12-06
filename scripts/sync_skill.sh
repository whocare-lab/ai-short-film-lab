#!/usr/bin/env bash
# sync_skill.sh — 由 DIRECTOR.md 產生 SKILL.md（加上 frontmatter），讓兩份內容保持一致。
# 修改 DIRECTOR.md 之後執行：  ./scripts/sync_skill.sh
set -euo pipefail
cd "$(dirname "$0")/.."
{
  cat <<'EOF'
---
name: ai-short-film-director
description: 當使用者想拍一支 AI 短片（60 秒、9:16 或 16:9，發 X／Threads），擔任導演＋編劇：確認需求 → 三個故事方向讓使用者選 → 六要素＋劇本醫生 → 10 秒分鏡 → 每段六要素英文 prompt → 10 秒接龍製作（或給可複製的 prompt）→ ffmpeg 串接 → 配樂與發佈文案。
---

EOF
  cat DIRECTOR.md
} > SKILL.md
echo "OK  SKILL.md regenerated from DIRECTOR.md"
