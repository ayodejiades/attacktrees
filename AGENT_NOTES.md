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

## Proposed deviation D1 (for the owner to record in DEVIATIONS.md; agent may not edit it)

Added after the freeze, exploratory, does not change any preregistered analysis: reference
labels on a stratified random sample of judged items (up to 10 per generator arm and decoy per
local model, seed 0; `harness/label_sample.py`). Claude Opus 5.5 (claude-cli) labels every
sampled item with the same 38-vector list; the owner may hand-label the same blind sheet
(`labels/sample.csv` -> save as `labels/owner_labels.csv`). `analysis/06_labels.py` reports each
local judge's accuracy and kappa against each reference. Reason: red-team attack A8 asks for
agreement with hand labels; the preregistered judge checks (P item accuracy, two-judge kappa)
cannot show whether both local judges share a bias.

## Owner sign-offs

- Sun 6 Dec 2026 ~14:10 Lagos: GitHub repo private for now (owner's answer: "Private for now");
  the owner flips it public before submitting (preflight row 11 and rops-final F6 need it).
- Sun 6 Dec 2026 ~14:10 Lagos: share the Doc as Anyone with the link: Viewer (owner: "Yes, link viewer").
- Sun 6 Dec 2026 ~14:25 Lagos: paper text route = "Claude drafts, I edit" (owner's answer to the
  question on paper prose). Claude Opus 5.5 drafts the text in docs/draft/ at the owner's
  instruction; the owner edits it in the Google Doc; the LLM Usage Statement discloses this.
- Sun 6 Dec 2026 ~14:30 Lagos: owner gave team details in chat ("ayodeji adesegun, independent researcher"); .rops/team.json filled with them at the owner's instruction.

## Proposed deviation D2 (for the owner to record in DEVIATIONS.md)

Added Sun 6 Dec ~16:10 Lagos, exploratory, after seeing the D1 reference labels and before any
main contrast was computed: on the 50-item stratified sample, both local judges picked the same
vector as Claude only 32% (qwen2.5) and 26% (llama3.1) of the time, although all three agree on
whether an item matches any vector (94-96%) and the local judges label the known-answer P
sentences correctly 77-81% of the time. So we re-label every distinct item of every run with
Claude Opus 5.5 (`harness/rejudge_claude.py`, 40 items per call, blind hashed ids, same 38-vector
prompt) and report every result under that judge too (`analysis/07_claude_judge.py`). The
preregistered primary judge (qwen2.5) and all preregistered analyses are unchanged and reported
first; the Claude-judged results are labelled exploratory. Claude also gives a test-retest check
(the 50 sample items labelled again inside the full re-label).

## Proposed deviation D3 (agent, 6 Dec 16:30): paired-by-seed sensitivity for H1-H3

PREREG specifies unpaired bootstrap intervals and permutation tests over seeds, and that is the
primary analysis. QUESTION.md describes the intervention (TL minus T) as "paired by seed", and the
harness's seeding makes T and TL revise exactly the tree T0 reports for the same seed (checked on
all six llama3.1 seeds), so a paired analysis is natural. Added after seeing the data, in
analysis/04_robustness.py (claims robust_paired.*): mean per-seed difference, bootstrap interval,
exact two-sided sign-flip test. Result on llama3.1: H2 (T - T0) +0.07 [0.03, 0.13], p 0.0625
(T beats T0 in all five parsed seeds); H3 (TL - T) +0.03 [-0.03, 0.10], p 0.5; H1 unchanged.
The paper reports it as exploratory. **Owner: please record as D3 in DEVIATIONS.md** if you agree.

## Claude refused one re-judge batch (agent, 6 Dec 19:15)

During the D2 re-judge, Claude Opus 5.5 declined one batch of 40 items with a safety refusal
(cached in .rops/cache, logged in runs/calls.jsonl). The 40 items are the leaves of two of
Claude's own ceiling runs, T-K-s4 and T-K-s5. They were not resubmitted in another form. The
Claude-judge analysis counts only fully labelled runs, so cj.* numbers for T-K use four seeds;
nothing else is affected. The paper discloses this.

## make guard (agent, 6 Dec 19:35)

`rops-guard check` against rops-guard-base-5: 6 FAIL G6, all the variable name `todo` in
harness/label_sample.py and harness/rejudge_claude.py read as a placeholder. Renamed to
`pending` (no behaviour change). Now 0 FAIL, 0 WARN.

## Red team on the draft (agent, 6 Dec 19:30)

Ran the red-team bundle with paper/DRAFT.md in place of the empty paper/paper.md through Claude
(ledger run redteam-2; reply in docs/draft/redteam_external.md). Its attacks N1, N2 and N4 were
checked with existing runs (decoy3.*, u3atT.*, cj.selfpref.*). N2 changed the paper: cutting U3
to the critic tree's own item count removes the gap for both local models, so the paper now says
the loop loses through item volume at equal calls. docs/draft/REDTEAM_ready.md has every answer
(A1-A13, N1-N9) for the owner to copy into REDTEAM.md; A13 needs the owner's rewrite first.
