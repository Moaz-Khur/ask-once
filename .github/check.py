"""Checks the promises the repository makes about its own files.

1. AGENTS.md, .cursor/rules/ask-once.mdc and skills/ask-once/SKILL.md
   carry the same rules as SKILL.md.
2. SKILL.md stays under 4,000 characters.
3. The Short version stays under 1,500 characters, so it fits custom-instruction boxes.
4. install.sh parses (sh -n), its dry runs, project and global, write nothing, and a piped
   install appends the rules once, without front matter.
5. evals/cases.json is valid.

Run it from the repository root: python3 .github/check.py
"""
import os
import re
import shutil
import subprocess
import sys
import tempfile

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

sh = shutil.which("sh")
if sh is None:
    print("sh not found; skipped the install.sh checks.")
else:
    syntax = subprocess.run([sh, "-n", "install.sh"], capture_output=True, text=True)
    if syntax.returncode != 0:
        problems.append("install.sh has a syntax error: " + syntax.stderr.strip())
    install = os.path.abspath("install.sh")
    for args in (["--all", "--dry-run"], ["--global", "--dry-run"]):
        with tempfile.TemporaryDirectory() as work, tempfile.TemporaryDirectory() as home:
            env = dict(os.environ, HOME=home)
            run = subprocess.run([sh, install] + args, cwd=work, env=env, stdin=subprocess.DEVNULL,
                                 capture_output=True, text=True)
            left = os.listdir(work) + os.listdir(home)
            if run.returncode != 0:
                problems.append(f"install.sh {' '.join(args)} failed: {run.stderr.strip()}")
            elif left:
                problems.append(f"install.sh {' '.join(args)} wrote files: {', '.join(left)}")
            else:
                print(f"install.sh {' '.join(args)}: ok, nothing written.")

    # Piped install ("curl ... | sh"): a stand-in curl serves the repository files, and the
    # project's own AGENTS.md must not be copied onto itself. Appends must not carry front matter.
    with tempfile.TemporaryDirectory() as work, tempfile.TemporaryDirectory() as home, tempfile.TemporaryDirectory() as bin_dir:
        fake = os.path.join(bin_dir, "curl")
        with open(fake, "w", encoding="utf-8", newline="\n") as f:
            f.write('#!/bin/sh\nfor a; do case "$a" in http*) url=$a ;; esac; prev=$a; done\n'
                    'out=""; while [ $# -gt 0 ]; do [ "$1" = "-o" ] && out=$2; shift; done\n'
                    'cp "$ASK_ONCE_REPO/${url#*/main/}" "$out"\n')
        os.chmod(fake, 0o755)
        with open(os.path.join(work, "AGENTS.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write("# My project rules\n")
        with open(os.path.join(work, "CLAUDE.md"), "w", encoding="utf-8", newline="\n") as f:
            f.write("# My claude rules\n")
        env = dict(os.environ, HOME=home, ASK_ONCE_REPO=os.getcwd(), PATH=bin_dir + os.pathsep + os.environ["PATH"])
        with open("install.sh", encoding="utf-8") as script:
            run = subprocess.run([sh, "-s", "--", "--agents", "--claude"], cwd=work, env=env, stdin=script,
                                 capture_output=True, text=True)
        agents, claude = read(os.path.join(work, "AGENTS.md")), read(os.path.join(work, "CLAUDE.md"))
        if run.returncode != 0:
            problems.append("Piped install.sh failed: " + run.stderr.strip())
        elif agents.count("# My project rules") != 1 or agents.count("# Ask Once") != 1:
            problems.append("Piped install.sh must append Ask Once to AGENTS.md exactly once, without copying the project's own file.")
        elif "name: ask-once" in claude or claude.count("# Ask Once") != 1:
            problems.append("install.sh --claude must append the rules once, without front matter.")
        else:
            print("install.sh piped install: ok.")

evals = subprocess.run([sys.executable, "evals/run.py", "--validate-only"], capture_output=True, text=True)
if evals.returncode != 0:
    problems.append("evals/cases.json is not valid: " + (evals.stdout + evals.stderr).strip())
else:
    print(evals.stdout.strip())

for problem in problems:
    print(problem)
sys.exit(1 if problems else 0)
