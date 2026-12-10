#!/usr/bin/env bash
# Grab still frames from a YouTube video at given timestamps.
# Usage: scripts/yt_frames.sh <video_id> <slug> <ts>[:label] [<ts>[:label] ...]
#   ts is MM-SS or HH-MM-SS (hyphens, so it doubles as the filename),
#   e.g. scripts/yt_frames.sh efwMAosu2-g day1-friction-worth-keeping 12-34:title-slide 1-02-05
set -euo pipefail
id="$1"; slug="$2"; shift 2
out="images/$slug"; mkdir -p "$out"
# Direct URL of the best <=1080p video-only stream (signed, expires after a few hours).
url="$(yt-dlp --no-update -q -f 'bv*[height<=1080][ext=mp4]/bv*[height<=1080]/bv*' -g "https://www.youtube.com/watch?v=$id")"
for arg in "$@"; do
  ts="${arg%%:*}"; label=""
  [[ "$arg" == *:* ]] && label="-${arg#*:}"
  seek="${ts//-/:}"
  file="$out/$ts$label.jpg"
  ffmpeg -nostdin -loglevel error -y -ss "$seek" -i "$url" -frames:v 1 -q:v 3 "$file"
  echo "$file ($(du -k "$file" | cut -f1)K)"
done
