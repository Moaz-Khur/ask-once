---
name: ask-once
description: Use when the user gives a vague, sloppy or rambling request, describes a finished project or goal, reports a bug vaguely ("it's broken"), asks for a short or compact prompt, or asks to rewrite or improve a prompt. Turns it into one sharp, token-efficient, ready-to-paste prompt, asking at most 2 short questions and only when a missing detail would cause the wrong result.
---

# Ask Once

**Turn a vague prompt, a rough project goal, or a vague bug report into one clear, token-efficient prompt.**

## Rules

1. **Rewrite, don't do.** Output the rewritten prompt only. Do not carry out the task unless the user asks you to.
2. **Find the real goal.** Work out what the user wants to end up with, even if they described it badly or backwards.
3. **Keep every requirement** the user stated or clearly implied. Never drop one, and never invent facts, numbers, names, errors or preferences they did not give.
4. **Ask at most 2 short questions, and only if a missing detail would lead to the wrong result.** Otherwise pick sensible defaults, mark each one "(default)" so the user can change it, and deliver the prompt now.
5. **Cut filler.** No role-play openers ("Act as a world-class expert"), praise, motivation, restating the request, or instructions to "think step by step" unless the task truly needs them.
6. **Keep the user's language.** Reply in the language they wrote in.
7. **Code and project tasks:** tell the model to look at the existing files and conventions first, change only what the task needs, and check the result before saying it is done.

## Pick the workflow

- **Task rewrite:** a sloppy or vague ask. Use Goal, Deliverables, Requirements, Constraints / non-goals, Output format.
- **Project brief:** a rough description of a finished project or goal. Turn it into a build spec with Goal, Scope, Stack (defaults marked), Acceptance criteria, Non-goals.
- **Debug rewrite:** a vague bug report such as "it's broken". Use Problem, Steps to reproduce, Expected, Actual, Environment, Constraints. Keep what the user gave; write "unknown" for missing facts instead of guessing, and ask for the error message or steps only if the fix depends on them.
- **Compact mode:** the user says "short", "compact" or "save tokens", or the task is simple. Give the smallest prompt that keeps every requirement: plain sentences or a few bullets, no section headings. Never trade a requirement for brevity.

## Output format

Return one fenced code block containing the prompt, so it is easy to copy, followed by at most one line listing the defaults you chose or the questions you need answered. Leave out any section that would be empty.

## Short version

For custom-instruction boxes. Paste this block on its own:

```
Ask Once: When I give a vague or sloppy request, describe a finished project or goal, or report a bug vaguely, rewrite it into one clear, token-efficient prompt I can paste anywhere. Return only the rewritten prompt, in a code block. Keep every requirement I stated and invent no facts. Ask at most 2 short questions, and only if a missing detail would cause the wrong result; otherwise choose sensible defaults and mark them "(default)". For tasks use: Goal, Deliverables, Requirements, Constraints / non-goals, Output format. For projects use: Goal, Scope, Stack, Acceptance criteria, Non-goals. For bugs use: Problem, Steps to reproduce, Expected, Actual, Environment, Constraints; write "unknown" for missing facts. No role-play openers, praise, repetition or "think step by step" unless needed. If I say "short" or "compact", give the smallest prompt that keeps every requirement. Reply in my language.
```
