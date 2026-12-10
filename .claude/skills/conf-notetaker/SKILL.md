---
name: conf-notetaker
description: Turn R+AI 2026 session transcripts (subtitles/markdown/<slug>.md, made by yt-subtitles) into notes in day1.qmd/day2.qmd following this repo's house style, with screenshots from yt-frames. Dispatches one subagent per session so raw transcripts stay out of the main conversation, then replaces each session's placeholder section in schedule order. Use when the user says "write up the notes for these talks", "turn the transcripts into notes", "fill in day 2", or similar.
---

# Conf Notetaker

$ARGUMENTS: optional slugs/titles or a day (`day1`/`day2`). Default: every session whose section in its day file still has the `[Notes pending]` placeholder and whose transcript exists.

## Step 1 — Identify inputs

- Sessions, order, speakers and video ids come from `knowledge/sessions.tsv`. Abstracts live in `knowledge/abstracts.md` (fetched from the conference site) — give the matching abstract to the drafting agent as ground truth for names, titles, and package spellings.
- Missing transcript? Run the `yt-subtitles` skill first.

## Step 2 — Dispatch one subagent per session

Launch one general-purpose agent per session, all in a single message (they're independent). Don't read full transcripts yourself first. Each prompt must be self-contained and include:

1. Transcript path, video id, slug, day, title, speakers, session type, and the abstract text.
2. **House style** (restate it — the agent hasn't read AGENTS.md):
   - Start directly with `## <Title> - <Speaker(s)> {#<slug>}` (keep the explicit id — `schedule.qmd` links to it), then a blank line, then `[<Type>]{.badge .text-bg-secondary} [<start> ET]{.badge .text-bg-light} [▶ Watch](https://youtu.be/<video_id>){.badge .text-bg-danger}` (copy it from the existing placeholder), then a blank line, then the collapsed `▶ Play recording here` callout with its lazy-loading YouTube iframe, copied verbatim from the placeholder (see AGENTS.md), then a blank line.
   - `###` subsections (context, main content/demo, takeaways). Concise: one tight bullet per point; keep concrete specifics (names, numbers, package names, URLs, quotes); cut filler.
   - Quarto features sparingly (1–2 per talk): `>` blockquote with `>\n> — Speaker` attribution; `::: {.callout-important}` for the core thesis; `.callout-tip` for an actionable takeaway; `.callout-warning` for a risk; `.callout-note` for a cross-talk aside. Every callout starts with a short `## Title` line. Definition lists when terms are formally defined.
   - Bare URLs for packages/repos on their own bullet (the site autolinks them; `qmd-url-defuddle` harvests them). Only URLs actually said/shown or in the abstract — never invent one.
   - No `#` heading, no YAML, no disclaimer.
3. **Caption errors**: auto-captions mangle names and jargon (e.g. "Elmer" → ellmer, "our studio" → RStudio, "posit" → "positive"). Fix with judgment using the abstract and known R ecosystem names; flag anything uncertain in the reply, never guess facts or numbers.
4. **Screenshots**: pick 3–6 moments (2–3 for lightning talks) from the `[mm:ss]` markers where a slide/diagram/demo is clearly on screen, run `scripts/yt_frames.sh <video_id> <slug> <mm-ss>:<label> ...` from the repo root, **review them** (tile with `scripts/contact_sheet.sh images/<slug> <scratchpad>/<slug>-sheet.jpg`, then Read that one image), re-grab or delete bad ones (speaker-only shots, transitions), and embed the keepers as
   `![Caption ([mm:ss](https://youtu.be/<video_id>?t=<seconds>))](images/<slug>/<file>.jpg){width="80%" fig-align="center"}` with a blank line after.
5. Write the fragment to `<scratchpad>/<slug>.qmd`; reply in 2–3 sentences (no fragment text) plus any uncertainties.

## Step 3 — Assemble

- In `dayN.qmd`, each session has a placeholder block from its `## ` heading up to the next `## ` talk heading. Replace that block with the fragment, keeping schedule order. Never touch the file's title or top disclaimer.
- `grep -n '^# ' dayN.qmd` should show only the title; delete any image under `images/<slug>/` not referenced by the notes.

## Step 4 — Verify and report

- `quarto render` (full site) must finish without errors.
- Report sessions written, frame counts, and every uncertainty the agents flagged.
- Then offer to refresh the Study Materials (flashcards, quiz, teach-back) for the new sections.
- Committing/pushing is a separate, explicit ask.
