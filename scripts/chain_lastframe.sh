#!/usr/bin/env bash
# chain_lastframe.sh — 抽出一段影片的「最後一格」，當作下一段的起始圖（接龍用）
# Extract the last frame of a clip to use as the next segment's start image.
#
# 用法 / Usage:
#   ./chain_lastframe.sh seg1.mp4            # -> last1.jpg   (依檔名數字命名；否則 <name>_last.jpg)
#   ./chain_lastframe.sh seg1.mp4 my.jpg     # 指定輸出檔名
#
# 原理：-sseof -0.1 從結尾前 0.1 秒開始讀，-update 1 讓它一直覆蓋同一個檔案，
#       最後留下的就是最後一格。
set -euo pipefail

if [[ $# -lt 1 || "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  sed -n '2,10p' "$0"; exit 1
fi
command -v ffmpeg >/dev/null || { echo "找不到 ffmpeg，請先安裝 (https://ffmpeg.org)" >&2; exit 2; }

in="$1"
[[ -f "$in" ]] || { echo "找不到檔案: $in" >&2; exit 2; }

if [[ $# -ge 2 ]]; then
  out="$2"
else
  base="$(basename "${in%.*}")"
  num="$(echo "$base" | grep -oE '[0-9]+' | head -1 || true)"
  dir="$(dirname "$in")"
  if [[ -n "$num" ]]; then out="$dir/last${num}.jpg"; else out="$dir/${base}_last.jpg"; fi
fi

ffmpeg -v error -y -sseof -0.1 -i "$in" -update 1 -frames:v 1 -q:v 2 "$out"
echo "OK  $in  ->  $out"
