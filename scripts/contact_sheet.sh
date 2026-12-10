#!/usr/bin/env bash
# Tile a talk's frames into one labeled contact sheet for quick visual review.
# Usage: scripts/contact_sheet.sh images/<slug> <out.jpg>
set -euo pipefail
dir="$1"; out="$2"; n=$(ls "$dir"/*.jpg | wc -l | tr -d ' ')
cols=3; rows=$(( (n + cols - 1) / cols ))
ffmpeg -nostdin -loglevel error -y -pattern_type glob -i "$dir/*.jpg" \
  -vf "scale=640:-1,tile=${cols}x${rows}:padding=6:color=white" -frames:v 1 "$out"
ls "$dir"/*.jpg | xargs -n1 basename | nl
