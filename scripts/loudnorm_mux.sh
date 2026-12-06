#!/usr/bin/env bash
# loudnorm_mux.sh — 兩段式響度標準化（目標 -14 LUFS / TP -1.5 dB）並把配樂合進影片
# Two-pass loudness normalisation + mux audio into the video (video stream copied).
#
# 用法 / Usage:
#   ./loudnorm_mux.sh film_silent.mp4 score.wav film_music.mp4
set -euo pipefail
if [[ $# -ne 3 ]]; then sed -n '2,6p' "$0"; exit 1; fi
command -v ffmpeg >/dev/null || { echo "找不到 ffmpeg" >&2; exit 2; }
vid="$1"; aud="$2"; out="$3"
I=-14; TP=-1.5; LRA=11

# pass 1: measure
stats="$(ffmpeg -hide_banner -nostats -i "$aud" -af "loudnorm=I=$I:TP=$TP:LRA=$LRA:print_format=json" -f null - 2>&1 | sed -n '/^{/,/^}/p')"
get() { echo "$stats" | grep "\"$1\"" | sed -E 's/.*: "([^"]+)".*/\1/'; }
mi="$(get input_i)"; mtp="$(get input_tp)"; mlra="$(get input_lra)"; mth="$(get input_thresh)"; moff="$(get target_offset)"

# pass 2: apply measured values, then mux
ffmpeg -v error -y -i "$vid" -i "$aud" \
  -filter_complex "[1:a]loudnorm=I=$I:TP=$TP:LRA=$LRA:measured_I=$mi:measured_TP=$mtp:measured_LRA=$mlra:measured_thresh=$mth:offset=$moff:linear=true,aresample=48000[a]" \
  -map 0:v -map "[a]" -c:v copy -c:a aac -b:a 192k -shortest -movflags +faststart "$out"

echo "measured input: I=$mi LUFS  TP=$mtp dBTP  LRA=$mlra"
ffmpeg -hide_banner -nostats -i "$out" -af ebur128=peak=true -f null - 2>&1 | grep -A12 "Summary" | grep -E "I:|LRA:|Peak:" | head -3
echo "OK -> $out"
