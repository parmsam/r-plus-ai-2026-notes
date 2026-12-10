#!/usr/bin/env python3
"""Convert a YouTube auto-caption WebVTT file into a timestamped markdown transcript.

YouTube auto-captions are "rolling": each cue repeats the previous line and adds
a few words, with inline <00:00:01.234><c>word</c> timing tags. This script
strips the tags, drops the repeated lines, and emits one paragraph per ~30s
chunk prefixed with a [mm:ss] marker, so note-takers can find frame timestamps.

Usage: python3 scripts/vtt_to_md.py <in.vtt> <out.md> "<Heading>" [video_id]
"""
import html
import re
import sys

src, dst, heading = sys.argv[1], sys.argv[2], sys.argv[3]
video_id = sys.argv[4] if len(sys.argv) > 4 else None
CHUNK = 30  # seconds per paragraph

def secs(ts):
    h, m, s = ts.split(":")
    return int(h) * 3600 + int(m) * 60 + float(s)

def stamp(t):
    t = int(t)
    h, m, s = t // 3600, (t % 3600) // 60, t % 60
    return f"{h}:{m:02d}:{s:02d}" if h else f"{m:02d}:{s:02d}"

cues, cur_start = [], None
for line in open(src, encoding="utf-8").read().splitlines():
    line = line.strip()
    m = re.match(r"^(\d+:\d\d:\d\d\.\d+)\s+-->", line)
    if m:
        cur_start = secs(m.group(1))
        continue
    if not line or cur_start is None or line.startswith(("WEBVTT", "Kind:", "Language:", "NOTE")):
        continue
    text = html.unescape(re.sub(r"<[^>]+>", "", line)).replace("\xa0", " ").strip()
    if text:
        cues.append((cur_start, text))

# drop rolling duplicates: keep a line only if it differs from the last kept line
kept = []
for t, text in cues:
    if kept and kept[-1][1] == text:
        continue
    kept.append((t, text))

paras, buf, buf_start = [], [], None
for t, text in kept:
    if buf_start is None:
        buf_start = t
    if t - buf_start >= CHUNK and buf:
        paras.append((buf_start, " ".join(buf)))
        buf, buf_start = [], t
    buf.append(text)
if buf:
    paras.append((buf_start, " ".join(buf)))

with open(dst, "w", encoding="utf-8") as f:
    f.write(f"# {heading} Transcript\n\n")
    if video_id:
        f.write(f"Source: https://www.youtube.com/watch?v={video_id}\n\n")
    for t, text in paras:
        f.write(f"[{stamp(t)}] {text}\n\n")
words = sum(len(p[1].split()) for p in paras)
print(f"{dst}: {len(paras)} paragraphs, ~{words} words")
