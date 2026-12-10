# CLAUDE.md

@AGENTS.md

## Claude Code specifics

- Use the project skills rather than ad-hoc commands: `yt-subtitles`, `yt-frames`, `conf-notetaker`, `qmd-url-defuddle`. They encode the gotchas (the `en-orig` caption track, frame view-checks, defuddle's `language:` key).
- Don't read whole transcripts into the main conversation when drafting many sessions — `conf-notetaker` delegates one subagent per session. For a single short talk or a small edit, working inline is fine.
- After drafting, always run `quarto render` and fix any warnings other than the known harmless "Unable to resolve link target" from `knowledge/index.md`'s File column.
- Commit or push only when asked. Commit `images/` that are referenced; never `subtitles/` or `knowledge/day*/`.
