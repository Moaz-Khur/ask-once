#!/usr/bin/env python3
"""Run the Ask Once eval cases against any OpenAI-compatible chat endpoint.

Environment variables:
  ASK_ONCE_API_KEY   API key for the endpoint (required unless --validate-only)
  ASK_ONCE_BASE_URL  Base URL, default https://api.openai.com/v1
  ASK_ONCE_MODEL     Model name, required to run

Usage:
  python3 evals/run.py --validate-only   check cases.json and SKILL.md only, no network
  python3 evals/run.py                  run every case and write evals/results.json

The checks are simple, deterministic string checks. They catch obvious rule
breaks; they do not judge overall prompt quality. This repository ships no
results: run it yourself to get numbers for your model.
"""
import json
import os
import re
import sys
import urllib.request

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
CASES = os.path.join(ROOT, "evals", "cases.json")
WORKFLOWS = {"task rewrite", "project brief", "debug rewrite", "compact mode", "underspecified"}
FILLER = [
    r"\bact as (?:a|an)\b", r"\byou are (?:a|an) (?:world[- ]class|expert|senior|seasoned)",
    r"\bworld[- ]class\b", r"\bthink step by step\b", r"\blet's think\b",
    r"\bgreat question\b", r"\bcertainly\b", r"\bof course\b",
]
FENCE = chr(96) * 3


def load():
    with open(os.path.join(ROOT, "SKILL.md"), encoding="utf-8") as f:
        skill = f.read()
    with open(CASES, encoding="utf-8") as f:
        cases = json.load(f)
    return skill, cases


def validate(cases):
    problems, seen = [], set()
    if not isinstance(cases, list) or not cases:
        return ["cases.json must be a non-empty list."]
    for i, c in enumerate(cases, 1):
        for key in ("id", "workflow", "input", "checks", "expect_questions"):
            if key not in c:
                problems.append(f"case {i}: missing '{key}'")
        if c.get("id") in seen:
            problems.append(f"case {i}: duplicate id {c.get('id')}")
        seen.add(c.get("id"))
        if c.get("workflow") not in WORKFLOWS:
            problems.append(f"case {i}: unknown workflow {c.get('workflow')!r}")
    return problems


def ask(skill, text, base, key, model):
    body = json.dumps({
        "model": model,
        "temperature": 0,
        "messages": [{"role": "system", "content": skill}, {"role": "user", "content": text}],
    }).encode()
    req = urllib.request.Request(
        base.rstrip("/") + "/chat/completions", data=body, method="POST",
        headers={"Content-Type": "application/json", "Authorization": "Bearer " + key},
    )
    with urllib.request.urlopen(req, timeout=120) as resp:
        data = json.load(resp)
    return data["choices"][0]["message"]["content"] or "", data.get("usage", {})


def check(case, reply):
    blocks = re.findall(re.escape(FENCE) + r"[^\n]*\n(.*?)" + re.escape(FENCE), reply, re.S)
    outside = re.sub(re.escape(FENCE) + r".*?" + re.escape(FENCE), "", reply, flags=re.S)
    questions = outside.count("?")
    prompt = blocks[0] if blocks else ""
    low = (prompt + " " + outside).lower()
    results = {
        "single_code_block": len(blocks) == 1 or (case["expect_questions"] and len(blocks) <= 1),
        "no_filler": not any(re.search(p, low) for p in FILLER),
        "max_two_questions": questions <= 2,
    }
    if case["expect_questions"]:
        results["asks_when_underspecified"] = questions >= 1
    else:
        for word in case["checks"].get("must_include_all", []):
            results[f"keeps '{word}'"] = word.lower() in prompt.lower()
        words = case["checks"].get("must_include_any", [])
        if words:
            results["keeps " + "/".join(words)] = any(w.lower() in prompt.lower() for w in words)
        limit = case["checks"].get("max_prompt_chars")
        if limit:
            results[f"prompt under {limit} chars"] = 0 < len(prompt.strip()) <= limit
    return results, len(prompt.strip()), questions


def main():
    skill, cases = load()
    problems = validate(cases)
    for p in problems:
        print(p)
    if problems:
        sys.exit(1)
    print(f"cases.json: {len(cases)} cases valid.")
    if "--validate-only" in sys.argv:
        return

    key, model = os.environ.get("ASK_ONCE_API_KEY"), os.environ.get("ASK_ONCE_MODEL")
    base = os.environ.get("ASK_ONCE_BASE_URL", "https://api.openai.com/v1")
    if not key or not model:
        print("Set ASK_ONCE_API_KEY and ASK_ONCE_MODEL to run the cases.")
        sys.exit(2)

    rows, passed, total = [], 0, 0
    for case in cases:
        reply, usage = ask(skill, case["input"], base, key, model)
        results, size, questions = check(case, reply)
        ok = all(results.values())
        passed += ok
        total += 1
        rows.append({"id": case["id"], "workflow": case["workflow"], "input": case["input"],
                     "reply": reply, "checks": results, "prompt_chars": size,
                     "questions": questions, "usage": usage, "passed": ok})
        failed = [k for k, v in results.items() if not v]
        print(f"{case['id']:<20} {'pass' if ok else 'FAIL'}  prompt {size} chars, {questions} question(s)"
              + (f"  failed: {', '.join(failed)}" if failed else ""))
    print(f"\n{passed}/{total} cases passed every check on {model}.")
    with open(os.path.join(ROOT, "evals", "results.json"), "w", encoding="utf-8") as f:
        json.dump({"model": model, "base_url": base, "passed": passed, "total": total, "cases": rows}, f, indent=2, ensure_ascii=False)
    print("Wrote evals/results.json")


if __name__ == "__main__":
    main()
