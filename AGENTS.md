# AGENTS.md

Notes for coding agents working in this repo. (Claude Code reads this via `CLAUDE.md`.)

## What this is

Personal notes from **R+AI 2026**, the R Consortium's online conference on R and AI (Nov 10–11, 2026), kept as a Quarto website with screenshots from the recordings. Modeled on https://github.com/parmsam/posit-conf-2026-notes, but sourced from YouTube instead of Mux `.m3u8` manifests.

- Conference site: https://rconsortium.github.io/RplusAI_website/ (program: `program.html`, abstracts: `Abstracts.html`, workshop/tutorial: `workshops.html`)
- Recordings: https://www.youtube.com/playlist?list=PLKR6DLgnaL18 (20 videos, one per session; the cancelled SurvSure talk has none)

## Layout

- `knowledge/sessions.tsv` — **the source of truth** for sessions: `day start end type video_id slug title speakers abstract_url`, in schedule order. Every tool keys off `slug` (`<day>-<short-kebab-title>`). Add/fix rows here first; never invent slugs elsewhere.
- `day1.qmd`, `day2.qmd` — the notes, one `##` section per session in schedule order. Unwritten sessions hold a placeholder (`[Notes pending]{.text-muted}` + abstract link) that `conf-notetaker` replaces.
- `schedule.qmd` — the program table; links to `dayN.qmd#<slug>`, so every talk heading must keep its explicit `{#<slug>}` id.
- `knowledge/program.md`, `abstracts.md`, `workshops.md`, `conference-home.md` — conference pages fetched as markdown (committed). Use the abstracts as ground truth for speaker names, titles, affiliations, and package spellings when cleaning up captions.
- `knowledge/index.md` — table of fetched reference URLs (committed). `knowledge/day1/`, `knowledge/day2/` hold the fetched articles themselves (gitignored). `knowledge/` is working material for the tooling, **not** a site page: there's deliberately no Knowledge tab.
- `subtitles/vtt/<slug>.en-orig.vtt`, `subtitles/markdown/<slug>.md` — gitignored. Raw YouTube auto-captions and the timestamped transcript (one paragraph per ~30 s, prefixed `[mm:ss]`). Never published.
- `images/<slug>/<mm-ss>[-label].jpg` — committed. Still frames from the recordings, embedded in the day notes.
- `scripts/vtt_to_md.py` — VTT → timestamped markdown transcript (strips YouTube's inline timing tags and rolling-caption duplicates).
- `scripts/yt_frames.sh <video_id> <slug> <mm-ss>[:label] ...` — grabs frames by seeking a signed ≤1080p stream URL with ffmpeg (no full video download).
- `scripts/contact_sheet.sh images/<slug> <scratch>/sheet.jpg` — tiles a talk's frames into one image so they can be reviewed in a single Read instead of one per frame.
- `study.qmd`, `study-flashcards.qmd`, `study-quiz.qmd`, `study-teachback.qmd` — Study Materials, hand-written from the notes (refresh when notes change). Flashcards: a RevealJS deck via `_extensions/parmsam/flashcards`. Quiz: a plain HTML page with one ` ```quizdown ` block per talk under `## Day N` / `### <Talk>: <Speaker>` headings (`toc-depth: 3`), via `_extensions/parmsam/quizdown` (quizdown-js; `- [x]` marks the correct option). Teach-back: a plain page with a collapsed key-points callout per prompt. Extensions are checked in.
- `_quarto.yml`, `index.qmd` — site config and home page. Theme: `cosmo` + `theme-light.scss` / `theme-dark.scss` (colors, fonts, navbar) + `styles.scss` (shared rules: talk dividers, badges, framed screenshots), with a light/dark toggle. `_site/` and `.quarto/` are gitignored.

## Conventions for the notes

- **Talk heading**: `## <Title> - <Speaker(s)> {#<slug>}`, then a blank line, then the badge line:
  `[<Type>]{.badge .text-bg-secondary} [<start> ET]{.badge .text-bg-light} [▶ Watch](https://youtu.be/<video_id>){.badge .text-bg-danger}`
  Type is one of `Opening Keynote`, `Closing Keynote`, `Talk`, `Lightning Talk`, `Workshop`, `Tutorial`.
- **Embedded player**: right after the badge line (blank line between), a collapsed callout holding the YouTube embed, so the recording can play inline without loading 20 players up front:

  ```markdown
  ::: {.callout-note collapse="true" appearance="simple" icon="false"}
  ## ▶ Play recording here
  ```{=html}
  <div class="ratio ratio-16x9"><iframe loading="lazy" src="https://www.youtube-nocookie.com/embed/<video_id>" title="YouTube recording" allow="accelerometer; clipboard-write; encrypted-media; gyroscope; picture-in-picture" allowfullscreen></iframe></div>
  ```
  :::
  ```

  Use the raw lazy iframe, not Quarto's `{{< video >}}` shortcode: the shortcode's iframe has no `loading="lazy"`, so every collapsed player would still load on page open.

  Every section (placeholder or written) keeps this block; `conf-notetaker` copies it from the placeholder. It doesn't count toward the "one or two callouts per talk" budget.
- **Structure each talk with `###` subsections** (context, main content/demo, takeaways) rather than one long flat list.
- **Be concise.** Compress the transcript into substance: one tight bullet per point, merge related points, cut filler. Keep concrete specifics (names, numbers, package names, quotes, URLs) — those are hard to reconstruct later.
- **Quarto features sparingly** — one or two per talk:
    - `> ...` blockquote for a verbatim quote, attributed on its own line: `>\n> — Speaker Name`.
    - `::: {.callout-important}` for the talk's single core thesis; `.callout-tip` for an actionable takeaway; `.callout-warning`/`.callout-caution` for a specific risk; `.callout-note` for an aside that connects to another talk.
    - Every callout starts with a short `## Title` line.
    - Definition lists (`term\n:   definition`) when a talk formally defines several terms.
- **URLs**: bare URLs on their own bullet are fine — `_quarto.yml` sets `from: markdown+autolink_bare_uris` (don't remove it) and `qmd-url-defuddle` harvests them. Only include URLs actually said, shown on a slide, or in the abstract; never invent one.
- **Screenshots**: 3–6 per talk (2–3 for lightning talks), only moments where a slide/diagram/demo carries information. Every frame must be visually checked (Read the jpg) before embedding — reject speaker-only shots and transitions. Embed with a caption that deep-links to the moment:
  `![Caption ([12:34](https://youtu.be/<video_id>?t=754))](images/<slug>/12-34-label.jpg){width="80%" fig-align="center"}` followed by a blank line. Delete unreferenced images before committing.
- **Caption errors**: auto-captions mangle names and jargon ("Elmer" → ellmer, "our studio" → RStudio, "cloud code" → Claude Code). Fix with judgment, using the abstracts; never guess facts or numbers. Flag anything left uncertain to the user.
- Each day file opens with one `::: {.callout-note}` disclaimer about AI-drafted notes — keep it, don't repeat it per talk.
- Don't commit `subtitles/`, `videos/`, or `knowledge/day*/`.

## Tooling (project skills in `.claude/skills/`)

- `yt-subtitles` — captions → `subtitles/vtt/` → timestamped `subtitles/markdown/`. Request **only `en-orig`** (`en` is a machine-translated track that returns HTTP 429).
- `yt-frames` — frames at timestamps → `images/<slug>/`, view-check, embed.
- `conf-notetaker` — transcripts → day-file sections (one subagent per session, then assemble), including screenshots.
- `qmd-url-defuddle` / `defuddle-cli` — fetch URLs referenced in the notes into `knowledge/<day>/` and update `knowledge/index.md`. Rename defuddle's `language:` frontmatter key to `doc-language:` (it collides with Quarto's reserved key).
- `quarto-flashcards` / `quarto-quizdown` — markup reference for the flashcard deck and the quizdown quiz.

Typical pipeline for a session: `yt-subtitles` → `conf-notetaker` (uses `yt-frames`) → `qmd-url-defuddle` → refresh study materials → `quarto render`.

## Build & deploy

- `quarto preview` (live) or `quarto render` (to `_site/`). No R/Python engine: the `.qmd` files have no code chunks. A clean render is the check before calling work done.
- `.github/workflows/publish.yml` renders and deploys to GitHub Pages on push to `main` (Actions-based Pages; set Settings → Pages → Source to "GitHub Actions" once).
- Requires locally: `quarto`, `yt-dlp` (keep it current; YouTube breaks old versions), `ffmpeg`, `python3`, `node`/`npx` (for defuddle).
