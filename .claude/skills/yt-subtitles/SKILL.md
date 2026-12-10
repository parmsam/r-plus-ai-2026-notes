---
name: yt-subtitles
description: Download a session recording's YouTube captions with yt-dlp into subtitles/vtt/<slug>.vtt and convert them into a timestamped markdown transcript at subtitles/markdown/<slug>.md. Use when the user asks to "get the subs for this talk", "pull the transcript from YouTube", "fetch captions for the playlist", or similar.
allowed-tools: Bash
---

# YouTube → Subtitles → Transcript

$ARGUMENTS: optional slug(s), video id(s), or `all`. Default: every row of `knowledge/sessions.tsv` that has no `subtitles/markdown/<slug>.md` yet.

## Steps

1. **Resolve sessions** from `knowledge/sessions.tsv` (tab-separated: `day start end type video_id slug title speakers`). Never invent a slug — if a video isn't in the TSV, add a row first (slug = `<day>-<short-kebab-title>`), keeping rows in schedule order.

2. **Download captions** (no video) — the `en-orig` auto-caption track only:

   ```bash
   yt-dlp --no-update -q --skip-download --write-auto-subs \
     --sub-langs "en-orig" --sub-format vtt \
     -o "subtitles/vtt/<slug>.%(ext)s" "https://www.youtube.com/watch?v=<video_id>"
   ```

   This writes `subtitles/vtt/<slug>.en-orig.vtt`. **Don't request `en`**: on these videos `en` is YouTube's machine-translated track and reliably fails with HTTP 429 Too Many Requests, while `en-orig` (the original-language ASR) downloads fine. If a video later gets human captions, `--list-subs` will show them under "Available subtitles" — use those instead. Sleep a couple of seconds between videos when looping — YouTube rate-limits bursts (HTTP 429). If yt-dlp errors with a signature/format failure, it's probably stale: suggest `pip install -U yt-dlp`.

3. **Convert to a timestamped transcript**:

   ```bash
   python3 scripts/vtt_to_md.py subtitles/vtt/<slug>.en-orig.vtt subtitles/markdown/<slug>.md "Day N: <Title>" <video_id>
   ```

   The script strips YouTube's inline `<c>` timing tags, collapses rolling-caption duplicates, and writes one paragraph per ~30 s, each prefixed `[mm:ss]` (or `[h:mm:ss]`). Those markers are what `conf-notetaker` and `yt-frames` use to pick screenshot moments, so don't strip them.

4. **Report** paths and approximate word counts.

## Notes

- `subtitles/` is gitignored — local working files, never published.
- Unlike the Mux/m3u8 flow in the posit::conf notes repo, YouTube timestamps are stable: the same video id always has the same timeline, so transcript timestamps can be trusted for frame grabs.
- If a `.md` already exists for a slug, skip it unless the user asks to refresh.
