# Evals

A small, runnable suite that checks whether a model follows the Ask Once rules.

- [`cases.json`](cases.json): 8 cases covering sloppy tasks, finished-project goals, vague bug reports, compact mode, and a prompt that is too vague to rewrite without asking.
- [`run.py`](run.py): sends each case with `SKILL.md` as the system prompt to any OpenAI-compatible chat endpoint, then runs deterministic checks on the reply.

## Checks

- The reply contains a single code block with the prompt.
- No role-play or filler phrases ("Act as a ...", "world-class", "think step by step", praise).
- At most 2 questions outside the code block.
- Key requirements from the input are kept in the rewritten prompt.
- The compact case stays under its character limit.
- The underspecified case asks at least one question.

These checks catch obvious rule breaks. They do not judge overall prompt quality, so read the replies too.

## Run it

```bash
python3 evals/run.py --validate-only
```

```bash
export ASK_ONCE_API_KEY=your-key
export ASK_ONCE_MODEL=your-model
# Optional, for another OpenAI-compatible provider:
# export ASK_ONCE_BASE_URL=https://your-provider.example/v1
python3 evals/run.py
```

The run writes `evals/results.json` with every reply, check and token usage the endpoint reports.

## Results

No results are published here yet. Run the suite with your own key and model to get numbers; results depend on the model and endpoint.
