# Changelog

All notable changes to Ask Once are recorded here.

## 1.0.0 - 2026-12-16

- First release.
- `SKILL.md` turns sloppy requests, rough project goals and vague bug reports into one clear, token-efficient prompt, with a compact mode.
- Copies for `AGENTS.md`, Cursor rules and plugin installs, kept in sync by `.github/check.py`.
- Works automatically once installed, with no command needed: vague messages are rewritten, clear messages are answered normally.
- `install.sh`: installs into always-on rule files (`CLAUDE.md`, `AGENTS.md`, `GEMINI.md`, Cursor rules with `alwaysApply: true`), in one project or, with `--global`, for every session.
- `evals/`: 8 cases and a runnable checker for OpenAI-compatible endpoints.
- Logo and icon in `assets/`.
