# Does a Critic Help? Local LLM Attack Trees against RAND's 38 Model-Weight Theft Vectors

Team discreet, Apart Research Threat Intelligence & Threat Modelling sprint (Dec 2026), Threat Modelling track, RQ 2.5.

Local LLMs (llama3.1:8b, qwen2.5:7b via Ollama) threat-model the theft of model weights from a
fictional frontier lab's data centre (`data/system.md`). We score each threat list against the
38 attack vectors of RAND's *Securing AI Model Weights* (RR-A2849-1, 2024) and compare a
generator + critic attack-tree loop with compute-matched independent single passes, a tree
without a critic, a lens-guided critic, STRIDE-GPT, and a non-LLM ATT&CK list.

- Spec: `QUESTION.md`, `PREREG.md` (frozen, tag `prereg-v1`), `configs/experiment.json`
- Harness: `harness/run_one.py` (one condition x seed), `harness/prompts.py`, `harness/judge.py`, `harness/parse.py`
- Vendored: `vendor/stride-gpt` (MIT, see `vendor/NOTICE`)
- Runs: `runs/<COND>-s<SEED>/result.json` and `transcript.json`; every model call in `runs/calls.jsonl`
- Analysis: `analysis/*.py` -> `results/claims.partial/`; `analysis/figures.py` -> `figures/`

## Reproduce

Run `make reproduce` to rebuild the numbers. It needs Ollama with `llama3.1-8k` and
`qwen2.5-8k` (llama3.1:8b and qwen2.5:7b with `num_ctx 8192`), and ResearchOps on `ROPS_HOME`.
`make analyze` alone rebuilds every claim from the committed `runs/`.
