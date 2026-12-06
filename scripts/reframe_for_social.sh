#!/usr/bin/env bash
# reframe_for_social.sh — 把 16:9 橫式成片轉成適合 X / Threads 的版本
# Reframe a 16:9 film for social platforms.
#
# 用法 / Usage:
#   ./reframe_for_social.sh in.mp4 [mode] [out.mp4]
#
# mode:
#   16x9      (預設) 保持橫式，縮放/補黑邊成 1280x720（保留原本幀率，H.264+AAC）
#   9x16-blur 直式 1080x1920：原片置中，上下用「放大模糊版」自己當背景（不裁切畫面，最保險）
#   9x16-crop 直式 1080x1920：置中裁切（畫面主體在中央時才用，兩側會被切掉）
#   1x1       方形 1080x1080：置中裁切
#   1x1-blur  方形 1080x1080：模糊背景，不裁切
#
# 範例 / Examples:
#   ./reframe_for_social.sh film.mp4 9x16-blur film_9x16.mp4
#   ./reframe_for_social.sh film.mp4 1x1-blur  film_square.mp4
#
# 環境變數 W / H 可改輸出尺寸（直式/方形模式）。X 網頁版直式上限約 1200x1900，
#   所以發 X 建議： W=720 H=1280 ./reframe_for_social.sh film.mp4 9x16-blur
#   發 Threads 建議用預設 1080x1920。
# 環境變數 CRF 可調畫質（預設 22，數字越小越清楚、檔案越大）。
# 輸出皆為 H.264 / yuv420p / faststart；若來源有音訊則轉 AAC 128k 48kHz。
set -euo pipefail

if [[ $# -lt 1 || "${1:-}" == "-h" || "${1:-}" == "--help" ]]; then
  sed -n '2,22p' "$0"; exit 1
fi
command -v ffmpeg >/dev/null || { echo "找不到 ffmpeg" >&2; exit 2; }

in="$1"; mode="${2:-16x9}"
[[ -f "$in" ]] || { echo "找不到檔案: $in" >&2; exit 2; }
base="${in%.*}"
out="${3:-${base}_${mode}.mp4}"

has_audio="$(ffprobe -v error -select_streams a -show_entries stream=codec_type -of csv=p=0 "$in" | head -1 || true)"
if [[ -n "$has_audio" ]]; then audio=(-c:a aac -b:a 128k -ar 48000); else audio=(-an); fi

blur() { # $1=W $2=H
  echo "[0:v]split[bg][fg];[bg]scale=$1:$2:force_original_aspect_ratio=increase,crop=$1:$2,boxblur=30:5,eq=brightness=-0.08[b];[fg]scale=$1:$2:force_original_aspect_ratio=decrease[f];[b][f]overlay=(W-w)/2:(H-h)/2,format=yuv420p"
}

case "$mode" in
  9x16*) W="${W:-1080}"; H="${H:-1920}" ;;
  1x1*)  W="${W:-1080}"; H="${H:-1080}" ;;
esac

case "$mode" in
  16x9)      vf="scale=1280:720:force_original_aspect_ratio=decrease,pad=1280:720:(ow-iw)/2:(oh-ih)/2,format=yuv420p"; fc="" ;;
  9x16-crop) vf="scale=-2:$H,crop=$W:$H,format=yuv420p"; fc="" ;;
  1x1)       vf="scale=-2:$H,crop=$W:$H,format=yuv420p"; fc="" ;;
  9x16-blur) fc="$(blur "$W" "$H")"; vf="" ;;
  1x1-blur)  fc="$(blur "$W" "$H")"; vf="" ;;
  *) echo "不認得的 mode: $mode（見 --help）" >&2; exit 2 ;;
esac

if [[ -n "$fc" ]]; then
  ffmpeg -v error -y -i "$in" -filter_complex "$fc" -c:v libx264 -preset slow -crf "${CRF:-22}" -movflags +faststart "${audio[@]}" "$out"
else
  ffmpeg -v error -y -i "$in" -vf "$vf" -c:v libx264 -preset slow -crf "${CRF:-22}" -movflags +faststart "${audio[@]}" "$out"
fi
echo "OK  $in  [$mode]  ->  $out  ($(du -h "$out" | cut -f1))"
