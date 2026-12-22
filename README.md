# ranker-demo

A lightweight XGBoost learning-to-rank baseline.

`ranker.py` generates a deterministic synthetic dataset in memory: 100 queries with 10 documents each (1,000 rows), four features and relevance grades from 0 to 3. It trains on 80 complete queries and evaluates on 20 held-out queries using mean NDCG@10.

## Run

Use Python 3.10 or newer:

```sh
python3 -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python ranker.py
```

The script prints a dictionary containing `ndcg_at_10`. `train()` returns the fitted model and `evaluate(model)` calculates the held-out metric. The data are synthetic and regenerated with a fixed seed; no dataset download is needed.

ForgetCode RSI integration is not yet included.
