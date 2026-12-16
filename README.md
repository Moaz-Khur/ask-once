<h1 align="center">Ask Once</h1>

<p align="center"><strong>Turn a vague prompt into one clear, token-saving prompt.</strong></p>
<p align="center">Give it a sloppy request, or a rough description of the finished project or goal you want, and get back one sharp prompt you can paste anywhere. No long back-and-forth explanations.</p>

<p align="center">
  <a href="LICENSE"><img src="https://img.shields.io/github/license/Moaz-Khur/ask-once?style=flat" alt="License: MIT"></a>
  <a href="https://github.com/Moaz-Khur/ask-once/actions/workflows/check.yml"><img src="https://img.shields.io/github/actions/workflow/status/Moaz-Khur/ask-once/check.yml?branch=main&label=checks&style=flat" alt="Checks status"></a>
</p>

One Markdown file. No app, no extension, no API key, nothing to run.

## Before and after

These are hand-written illustrations of the rules in [`SKILL.md`](SKILL.md), not recorded model runs.

### 1. A sloppy request

**Before:**

> hey can u fix my website its slow and also the contact form doesnt work sometimes, make it look better too but dont change the colors

**After:**

```
Goal: Make the website load faster and fix the contact form, with small visual improvements that keep the current colours.

Deliverables:
- The cause of the slow loading, with the fixes applied.
- The cause of the intermittent contact form failures, with the fix applied.
- Small layout and spacing improvements.

Requirements:
- Keep the current colour scheme.
- Change only what these fixes need.
- Check the page speed and submit the contact form several times before saying it is done.

Constraints / non-goals:
- No redesign and no new features.

Output format: a short list of what changed, why, and how each fix was checked.
```

### 2. A rough description of a finished project

**Before:**

> i want something like when im done i have a little app on my phone where i can add what i spend, it shows a chart by category each month, works offline, and i dont want to sign up for anything

**After:**

```
Goal: A small expense-tracking app that runs on a phone, works offline, and needs no account.

Deliverables:
- Add, edit and delete an expense (amount, category, date, optional note).
- A monthly view with a chart of spending by category.

Requirements:
- Works fully offline; data is stored on the device.
- No sign-up, login or server.
- Runs in a mobile browser or as an installable web app (default).
- Plain HTML, CSS and JavaScript, no build step (default).

Constraints / non-goals:
- No accounts, cloud sync, budgets or bank imports.

Output format: the working app files, plus short steps to open it on a phone and check that it still works after going offline.
```

The two "(default)" choices let you run the prompt straight away, or change them first.

## What makes Ask Once different

- **One Markdown file.** No app, browser extension, server or API key.
- **Shorter prompts, not longer ones.** It bans role-play openers such as "Act as a world-class expert", praise, repetition and filler, and it has a compact mode that cuts words while keeping every requirement.
- **At most 2 questions.** It asks only when a missing detail would cause the wrong result. Otherwise it picks sensible defaults, marks them, and gives you the prompt now.
- **Works from the end in mind.** Describe the finished project or goal, and it turns that description into requirements.
- **Keeps what you said.** Every requirement you stated stays in, and it invents no facts.
- **Works across tools.** Claude Code, Codex, Gemini CLI, Cursor, and chat apps such as ChatGPT, Claude and Gemini, either as a skill or by pasting the short version.

## Install in 30 seconds

### In a chat app (ChatGPT, Claude, Gemini and others)

Open [`SKILL.md`](SKILL.md), copy the **Short version** block at the end (under 1,500 characters), and paste it into your app's custom instructions. Then type your rough request as usual, optionally starting with "Rewrite this:".

### Claude Code

```
/plugin marketplace add Moaz-Khur/ask-once
/plugin install ask-once@ask-once
```

### Codex

```bash
mkdir -p ~/.agents/skills/ask-once && curl -o ~/.agents/skills/ask-once/SKILL.md https://raw.githubusercontent.com/Moaz-Khur/ask-once/main/SKILL.md
```

### Gemini CLI

```
gemini extensions install https://github.com/Moaz-Khur/ask-once
```

### Cursor

```bash
mkdir -p .cursor/rules && curl -o .cursor/rules/ask-once.mdc https://raw.githubusercontent.com/Moaz-Khur/ask-once/main/.cursor/rules/ask-once.mdc
```

### Any coding agent

```bash
curl -o AGENTS.md https://raw.githubusercontent.com/Moaz-Khur/ask-once/main/AGENTS.md
```

If you already have an `AGENTS.md`, append instead: `curl -s https://raw.githubusercontent.com/Moaz-Khur/ask-once/main/AGENTS.md >> AGENTS.md`

## How to use it

- "Rewrite this: <your rough request>"
- "Turn this into a prompt: <description of the finished project>"
- Add "short" or "compact" for the smallest prompt that keeps every requirement.

## What's in this repository

| File | What it is |
|---|---|
| [`SKILL.md`](SKILL.md) | The rules, and the short version for chat apps |
| [`AGENTS.md`](AGENTS.md) | The same rules for coding agents that read `AGENTS.md` |
| [`.cursor/rules/ask-once.mdc`](.cursor/rules/ask-once.mdc) | The same rules as a Cursor rule |
| [`skills/ask-once/SKILL.md`](skills/ask-once/SKILL.md) | The same rules, for plugin installs |
| [`.github/check.py`](.github/check.py) | Checks that the copies match and the size limits hold; CI runs it on every push |

## Companion

[look-first](https://github.com/Moaz-Khur/look-first) makes any AI look before it answers, give you the finished thing, and show what it checked. Ask Once sharpens the question; look-first improves the answer.

## License

[MIT](LICENSE)
