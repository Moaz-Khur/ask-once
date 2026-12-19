# Changelog

All notable changes to Ask Once are recorded here.

## Unreleased

- Fixed `install.sh` when run as `curl ... | sh`: it no longer copies the project's own `AGENTS.md` onto itself instead of installing Ask Once.
- `install.sh --claude` and `--gemini` no longer paste the `SKILL.md` front matter into `CLAUDE.md` and `GEMINI.md`.
- README downloads use `curl -f`, so a failed download no longer writes "404: Not Found" into a rule file.
- The output format now says what to reply when a question was asked, and what to do when no prompt can be written without the answer.

## 1.0.0 - 2026-12-16

- First release.
- `SKILL.md` turns sloppy requests, rough project goals and vague bug reports into one clear, token-efficient prompt, with a compact mode.
- Copies for `AGENTS.md`, Cursor rules and plugin installs, kept in sync by `.github/check.py`.
- Works automatically once installed, with no command needed: vague messages are rewritten, clear messages are answered normally.
- `install.sh`: installs into always-on rule files (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, Cursor rules with `alwaysApply: true`), in one project or, with `--global`, for every session.
- `evals/`: 8 cases and a runnable checker for OpenAI-compatible endpoints.
- Logo and icon in `assets/`.
