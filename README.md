# ranker-demo

A lightweight XGBoost ranking demo with local ForgetCode RSI onboarding.

The deterministic synthetic data has 100 queries with 10 documents each (1,000 rows). The first 80 queries train the ranker; the last 20 are evaluated with mean NDCG@10.

## Setup

Requires Python 3.10+ and Git. From the repository root:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
```

## Baseline

```sh
python ranker.py
```

This prints `ndcg_at_10`. The tested baseline returned approximately 0.9758. `evaluator.py` is a fixed, self-contained evaluator, separate from the editable trainer in `ranker.py`.

## Local RSI

`rsi.py` already connects the trainer and evaluator. It uses the Codex LLM agent (install and sign in to the Codex CLI first), local execution and local SQLite state; no ForgetCode Cloud signup is needed. The duplicated data generator in the evaluator keeps the held-out data fixed when the trainer is edited.

```sh
forgetcode-rsi validate
forgetcode-rsi run --intent "Try stronger regularization"
forgetcode-rsi status
forgetcode-rsi review
```

The included configuration limits a run to one round, one branch and one attempt with a 0.05-hour budget. Review any proposed changes before using them. Run history is ignored by Git in `.forgetcode-rsi/`.

### Choosing the mode

This repository is already configured; you do not need to run `forgetcode-rsi init`. In `rsi.py`, `LocalRuntime(agent="codex")` selects the Codex LLM agent, `LocalRuntime()` executes training and evaluation locally, and `LocalStateBackend()` stores run state locally. These are separate choices. Local execution does not mean the agent is non-LLM, and Codex still uses its configured model and account.

For this demo, leave the agent as `codex`. The CLI's `--agent` option overrides `rsi.py` for that run. In particular, `--agent local` selects the non-LLM agent, not local Codex; `--intent` is for an LLM agent.

### What the commands do

Run the commands above from the repository root with the virtual environment activated. `validate` checks the configured trainer and evaluator against the baseline; it does not prove that the LLM agent can generate a proposal. `run` starts a bounded search, while `status` shows progress and `review` is for inspecting results. `run --dry-run` exports the task without starting an agent; `run --resume` resumes a saved run. See `forgetcode-rsi run --help` for per-run overrides.

### Troubleshooting the agent

If a run fails, inspect `.forgetcode-rsi/<run-id>/workspace/dream.log` and the agent `stdout.txt` and `stderr.txt` files under the run's `workspace/learning/` logs. Check that the Codex CLI is installed, signed in, and configured with a model supported by that account.

In the local test, validation passed with NDCG@10 about 0.9758. Codex launched, but its configured model was rejected as unsupported for the ChatGPT account; no successful proposal was verified. A successful validation alone is therefore not an end-to-end agent test.
