---
name: yt-frames
description: Extract still frames (screenshots of slides, diagrams, demos) from a session's YouTube video at specific timestamps into images/<slug>/, for embedding in day1.qmd/day2.qmd. Use when the user asks to "grab a screenshot at 12:34", "pull slide images for this talk", "add screenshots to the notes", or similar.
allowed-tools: Bash, Read
---

# YouTube → Frames

$ARGUMENTS: slug or title, plus optional timestamps (`MM:SS` / `HH:MM:SS`, each with an optional short label).

## Steps

1. **Resolve the session** in `knowledge/sessions.tsv` to get `video_id` and `slug`.

2. **Pick timestamps.** If none were given, search `subtitles/markdown/<slug>.md` for the moments the notes reference (a key diagram, a stat, a demo, a quote slide) and use the `[mm:ss]` marker of that paragraph, nudged a few seconds later (speakers usually talk *about* a slide after it appears). Keep it to **3–6 frames per talk** (fewer for lightning talks); every image is page weight.

3. **Extract** with the helper (fetches a signed ≤1080p stream URL once, then seeks with ffmpeg — no full download):

   ```bash
   scripts/yt_frames.sh <video_id> <slug> 12-34:architecture-diagram 25-10:benchmark-table
   ```

   Filenames are `images/<slug>/<mm-ss>[-label].jpg` (hours become `h-mm-ss`).

4. **Look at every frame** before using it. Tile them with `scripts/contact_sheet.sh images/<slug> <scratchpad>/sheet.jpg` (prints the numbered file order) and Read that one image. Exit code 0 does not mean the right slide: reject frames that show only the speaker's face, a transition blur, or a slide that doesn't match the bullet. Re-grab ±5–15 s and delete rejects (`rm`) so unused images aren't committed.

5. **Embed** under the relevant `###` subsection, linking the caption to the moment in the video:

   ```markdown
   ![Architecture of the agent loop ([12:34](https://youtu.be/<video_id>?t=754))](images/<slug>/12-34-architecture-diagram.jpg){width="80%" fig-align="center"}
   ```

   Always leave a blank line after the image line.

## Notes

- `images/` is committed (it's part of the published site); `subtitles/` is not.
- Stream URLs expire after a few hours — the script fetches a fresh one each run.
- Input-side seeking (`-ss` before `-i`) lands on the nearest keyframe; if a frame is a beat early, add a second or two.
