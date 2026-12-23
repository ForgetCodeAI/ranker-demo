import os

from evaluator import evaluate
from forgetcode_rsi import (
    Research, LocalRuntime, LocalStateBackend,
)
from ranker import train
# Default for this run; an explicit CODEX_MODEL can override it.
os.environ.setdefault("CODEX_MODEL", "gpt-6.1-sol")

research = Research(
    name="ranker-demo",
    target=train,
    evaluator=evaluate,
    metric="ndcg_at_10",
    # editable_dir="candidate/src",

    # Codex proposes changes on this machine.
    agent_runtime=LocalRuntime(agent="codex"),
    # Train and evaluate models locally.
    execution_runtime=LocalRuntime(),
    # Save history in local SQLite.
    state_backend=LocalStateBackend(),
)

research.optimize(
    rounds=1, branches=1, attempts=1,
    max_workers=1, budget_hours=0.05,
)
