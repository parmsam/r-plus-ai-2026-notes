# R+AI 2026 Notes

Personal notes from [R+AI 2026](https://rconsortium.github.io/RplusAI_website/), the R Consortium's online conference on R and AI (Nov 10–11, 2026), with screenshots from the [recordings](https://www.youtube.com/playlist?list=PLKR6DLgnaL18).

- [Schedule](schedule.qmd)
- [Day 1](day1.qmd) · [Day 2](day2.qmd)
- [Study Materials](study.qmd)

Published at **https://parmsam.github.io/r-plus-ai-2026-notes/** (GitHub Pages, via `.github/workflows/publish.yml`).

## How it works

1. `knowledge/sessions.tsv` maps each session to its YouTube video and a slug.
2. `yt-dlp` pulls each video's auto-captions; `scripts/vtt_to_md.py` turns them into a timestamped transcript (local only, gitignored).
3. Claude Code drafts each talk's notes from its transcript plus the official abstract, and `scripts/yt_frames.sh` grabs still frames at key moments with `ffmpeg` (`images/<slug>/`).
4. Quarto renders the site.

```bash
quarto preview
```

See `AGENTS.md` for conventions and the project skills in `.claude/skills/`.
