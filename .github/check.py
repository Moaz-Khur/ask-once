"""Checks the promises the repository makes about its own files.

1. AGENTS.md, .cursor/rules/ask-once.mdc and skills/ask-once/SKILL.md
   carry the same rules as SKILL.md.
2. SKILL.md stays under 4,000 characters.
3. The Short version stays under 1,500 characters, so it fits custom-instruction boxes.

Run it from the repository root: python .github/check.py
"""
import re
import sys

SKILL_LIMIT = 4000
SHORT_LIMIT = 1500
COPIES = ["AGENTS.md", ".cursor/rules/ask-once.mdc", "skills/ask-once/SKILL.md"]
FENCE = chr(96) * 3


def read(path):
    with open(path, encoding="utf-8") as f:
        return f.read().replace("\r\n", "\n")


def body(text):
    if text.startswith("---\n"):
        text = text.split("\n---\n", 1)[1]
    return text.lstrip("\n")


problems = []
skill = read("SKILL.md")

for path in COPIES:
    if body(read(path)) != body(skill):
        problems.append(f"{path} no longer matches SKILL.md. Copy the change across.")

size = len(skill)
if size >= SKILL_LIMIT:
    problems.append(f"SKILL.md is {size} characters; the limit is {SKILL_LIMIT:,}.")
else:
    print(f"SKILL.md: {size} characters (limit {SKILL_LIMIT:,}).")

heading = list(re.finditer(r"^#+ .*Short version", skill, re.M))
block = re.search(re.escape(FENCE) + r"[a-z]*\n(.*?)" + re.escape(FENCE), skill[heading[-1].start():], re.S) if heading else None
if block is None:
    problems.append("SKILL.md has no Short version block.")
else:
    short = len(block.group(1).rstrip("\n"))
    if short >= SHORT_LIMIT:
        problems.append(f"The Short version is {short} characters; the limit is {SHORT_LIMIT:,}.")
    else:
        print(f"Short version: {short} characters (limit {SHORT_LIMIT:,}).")

for problem in problems:
    print(problem)
sys.exit(1 if problems else 0)
