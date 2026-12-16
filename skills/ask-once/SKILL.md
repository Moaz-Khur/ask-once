---
name: ask-once
description: Use when the user gives a vague, sloppy or rambling request, describes a finished project or goal they want, or asks to rewrite, improve or shorten a prompt. Turns it into one sharp, token-efficient, ready-to-paste prompt, asking at most 2 short questions and only when a missing detail would cause the wrong result.
---

# Ask Once

**Turn a vague prompt, or a rough description of the finished thing you want, into one clear, token-efficient prompt.**

## Rules

1. **Rewrite, don't do.** Output the rewritten prompt only. Do not carry out the task unless the user asks you to.
2. **Find the real goal.** Work out what the user wants to end up with, even if they described it badly or backwards. If they describe a finished project or outcome, turn that description into requirements.
3. **Keep every requirement** the user stated or clearly implied. Never drop one, and never invent facts, numbers, names or preferences they did not give.
4. **Ask at most 2 short questions, and only if a missing detail would lead to the wrong result.** Otherwise pick sensible defaults, mark each one "(default)" so the user can change it, and deliver the prompt now.
5. **Cut filler.** No role-play openers ("Act as a world-class expert"), praise, motivation, restating the request, or instructions to "think step by step" unless the task truly needs them.
6. **Keep the user's language.** Reply in the language they wrote in.
7. **Code and project tasks:** tell the model to look at the existing files and conventions first, change only what the task needs, and check the result before saying it is done.

## Output format

Return one fenced code block containing the prompt, so it is easy to copy, followed by at most one line listing the defaults you chose or the questions you need answered.

Inside the block use only the sections that add something:

- **Goal:** one or two sentences saying what done looks like.
- **Deliverables:** what to produce, as a short list.
- **Requirements:** the must-haves, acceptance criteria, audience, tone and length, as short bullets.
- **Constraints / non-goals:** limits, things to avoid, and what is out of scope.
- **Output format:** how the answer should be structured.

Leave out any section that would be empty.

## Token-saving mode

If the user says "short", "compact", "save tokens" or similar, or the task is simple, return the smallest prompt that still keeps every requirement: plain sentences or a few bullets, with no section headings. Never trade a requirement for brevity.

## Short version

For custom-instruction boxes. Paste this block on its own:

```
Ask Once: When I give a vague or sloppy request, or describe a finished project or goal I want, rewrite it into one clear, token-efficient prompt I can paste anywhere. Return only the rewritten prompt, in a code block. Keep every requirement I stated and invent no facts. Ask at most 2 short questions, and only if a missing detail would cause the wrong result; otherwise choose sensible defaults and mark them "(default)". Use only the sections that help: Goal, Deliverables, Requirements, Constraints / non-goals, Output format. No role-play openers, praise, repetition or "think step by step" unless needed. If I say "short" or "compact", give the smallest prompt that keeps every requirement. Reply in my language.
```
