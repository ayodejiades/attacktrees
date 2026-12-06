# AGENT_NOTES.md

The coding agent writes questions and decisions here for the owner. Each entry: the date, the
question or decision, and what you did in the meantime.


## Sun 6 Dec 2026 — question choice (agent, from the owner's brief)

Paper 1 (github.com/ayodejiades/threatintel) answered Threat Intelligence RQ 1.2. Its main
weakness was a failed positive control. Paper 2 had to be a different question, preferably in
the Threat Modelling track, feasible in about 23 hours on an M1 with 8B local models, with a
positive control that would pass.

Candidates considered:
- 2.1 (several setups threat-model one system; recall against a held-out list; invalid share
  checked by hand). Needs a held-out list and hours of hand checking. Folded into 2.5 below
  (recall, off-list share and seed agreement are all reported).
- 2.2 (STPA-Sec vs STRIDE). No ground truth to score against in a day.
- 2.3 (doc to Threagile YAML). Needs a hand-written model as ground truth; none exists for public docs.
- 2.4 (RAND vectors x SL5 controls). Mapping needs expert checking; kept as the backup RQ.
- **2.5 chosen**: generator + critic attack trees vs single passes against a data centre. RAND's
  38 model-weight attack vectors (RR-A2849-1, Table 5.1) give a published, expert-built held-out
  list, published May 2024, after llama3.1's training cut-off (Dec 2023), so the primary model
  cannot have memorised it. Scoring maps free-text items to the 38 with a local judge; a
  known-label positive control checks the judge (pilot: P 0.79 vs decoy 0.24).

What makes it stronger than paper 1: positive control piloted before the freeze; compute-matched
baseline (U3: three single passes against T's three calls); ablation of tree format vs critic
(T0); a practical intervention (TL lenses); an off-the-shelf tool baseline from the sprint's own
starter repo (STRIDE-GPT, vendored unchanged); two judges with kappa; per-category blind spots.

Reuse from paper 1, credited: the ResearchOps pipeline and Makefile pattern; the ATT&CK v17.1
snapshot extracted in paper 1 (`data/snapshot_17.1.json` there), from which `data/bpop.json`
(30 most-used techniques) is derived. No paper 1 code is copied.

Pilot settings: `ROPS_HTTP_TIMEOUT=900` is needed (a 38-line output takes about 100 s on the M1;
the default 60 s timed out once). Judge calls take about 0.42 s each thanks to Ollama prefix caching.
