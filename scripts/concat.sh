#!/usr/bin/env bash
# concat.sh — 把接龍的多段影片接成一支成片（H.264 / yuv420p / faststart）
# Concatenate chained segments into one film.
#
# 用法 / Usage:
#   ./concat.sh out.mp4 seg1.mp4 seg2.mp4 seg3.mp4 ...
#   CRF=17 ./concat.sh out.mp4 seg*.mp4          # CRF 越小畫質越好、檔案越大 (預設 17)
#   KEEP_FIRST=1 ./concat.sh ...                 # 不要丟掉第 2 段之後的第一格
#
# 為什麼要丟掉第一格？
#   接龍時，第 N+1 段的第一格 ≈ 第 N 段的最後一格 (同一張圖當起始圖)，
#   直接接會「卡一格」。所以第 2 段起，各丟掉第一格。
# 所有片段必須同解析度、同幀率（同一個模型出的通常沒問題）。
set -euo pipefail

if [[ $# -lt 2 || "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  sed -n '2,14p' "$0"; exit 1
fi
command -v ffmpeg >/dev/null || { echo "找不到 ffmpeg" >&2; exit 2; }

out="$1"; shift
CRF="${CRF:-17}"
n=$#
inputs=(); filter=""; i=0
for f in "$@"; do
  [[ -f "$f" ]] || { echo "找不到檔案: $f" >&2; exit 2; }
  inputs+=(-i "$f")
  if [[ $i -gt 0 && -z "${KEEP_FIRST:-}" ]]; then
    filter+="[$i:v]trim=start_frame=1,setpts=PTS-STARTPTS[v$i];"
  else
    filter+="[$i:v]setpts=PTS-STARTPTS[v$i];"
  fi
  i=$((i+1))
done
for ((j=0;j<n;j++)); do filter+="[v$j]"; done
filter+="concat=n=$n:v=1:a=0[v]"

ffmpeg -v error -y "${inputs[@]}" -filter_complex "$filter" -map "[v]" \
  -c:v libx264 -preset slow -crf "$CRF" -pix_fmt yuv420p -movflags +faststart -an "$out"

dur="$(ffprobe -v error -show_entries format=duration -of csv=p=0 "$out")"
echo "OK  $n segments -> $out  (duration ${dur}s)"
