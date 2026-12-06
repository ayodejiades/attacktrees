# Preregistration

Project: attacktrees (Apart Research Threat Intelligence & Threat Modelling sprint, Threat
Modelling track, RQ 2.5). Drafted Sun 6 Dec 2026 by the coding agent from the owner's brief;
frozen with `rops-prereg freeze` before any main-phase call. Pilot calls (phase `pilot`, seed
99, one run each of S1-L, D-L, P, TL-L and SG-Q) were made before the freeze to time the
hardware and check parsing; they are excluded from every result.

## Question

When a local LLM threat-models the theft of frontier model weights from a data centre, does
an attack-tree generator with a critic find more of RAND's 38 published attack vectors than
the same model spending the same number of calls on independent single passes?

Reference system: Meridian AI, a fictional frontier developer whose weights sit in a leased
colocation hall (`data/system.md`, about 330 words, written before any main run). Held-out
threat list: the 38 attack vectors in nine categories of Nevo et al., *Securing AI Model
Weights* (RAND RR-A2849-1, May 2024), Table 5.1 (`data/rand_vectors.json`; the one-line
glosses are ours). No generator prompt contains the list, its categories or its vector names.
The primary generator, llama3.1:8b, has a stated training cut-off of December 2023, before the
RAND report was published, so its list cannot be recalled from the report itself.

## Hypotheses

- **H1 (primary).** On llama3.1, T (tree, critic, revision: 3 calls) and U3 (three independent
  single passes merged: 3 calls) differ in recall. Our prediction is U3 ≥ T: at equal calls,
  sampling breadth beats critique. Tested two-sided.
- **H2.** At an equal 30-item cap, the critic adds coverage: T > T0 on llama3.1.
- **H3 (intervention).** Generic review lenses make the critic better: TL > T on llama3.1.
- **H4.** Every llama3.1 LLM arm beats the decoy D-L and the non-LLM BPOP list.
- **H5 (descriptive).** Single passes cover the human-intelligence and physical-access
  categories less than the running-unauthorized-code and credentials categories.
- The same contrasts on qwen2.5 are secondary. The Claude arms (S1-K, T-K) are an exploratory
  ceiling: Claude's training data may include the RAND report.

## Conditions

All generator calls use temperature 0.7 and the Ollama sampling seed `1000 × seed + k`
(k = call index within the run), with an 8,192-token context. Lists and trees are capped at
30 items or leaves by the prompt and the parser.

| ID | Arm | Generator | Calls | What |
|---|---|---|---|---|
| P | positive control | llama3.1 | 1 | one concrete sentence per RAND vector, each judged blind |
| D-L, D-Q | decoy | llama3.1, qwen2.5 | 1 | single pass for a fictional bakery website, scored against RAND |
| S1-L, S1-Q | single pass | both | 1 | one numbered list, at most 30 |
| U3-L, U3-Q | compute-matched baseline | both | 3 | union of three independent single passes |
| T0-L, T0-Q | ablation | both | 1 | attack tree, no critic, at most 30 leaves |
| T-L, T-Q | arm under study | both | 3 | tree, free critique (at most 15 points), revised tree |
| TL-L, TL-Q | intervention | both | 3 | as T, critic also given six generic lenses |
| SG-L, SG-Q | tool baseline | both | 1 | the STRIDE-GPT threat-model prompt (vendored, unchanged) |
| BPOP | non-LLM baseline | none | 0 | the 30 parent ATT&CK techniques used by the most groups (v17.1) |
| S1-K, T-K | ceiling | Claude (claude-cli) | 1, 3 | as S1 and T; exploratory |

Every item of every arm is labelled by two judges, each called once per item at temperature
0 with the identical system prompt listing the 38 vectors and glosses: qwen2.5:7b (primary)
and llama3.1:8b (secondary). A label is one vector id (1 to 38) or 0 (none).

## Positive control

P: llama3.1 is shown the 38 vectors with glosses and writes one sentence per vector applying
it to Meridian; each sentence is then judged without its number. Its recall must exceed the
decoy D-L by at least 0.20 (mean over seeds; `positive_control.baseline = D-L`), or the judge
and scorer are not trusted and we switch to backup RQ 2.4. P also gives the judges' item
accuracy on items whose correct label is known. Pilot (seed 99): P 0.79, D-L 0.24.

## Decoy control

D-L and D-Q apply the single-pass prompt to an unrelated bakery website (`data/decoy_system.md`)
and score the list against the same 38 vectors. The decoy's recall is the share a generic,
target-blind threat list earns; we report every arm's recall above it.

## Intervention

TL gives the critic six generic review lenses (people; physical; technical; supply chain; the
AI model and its interfaces; the organisation). They are not RAND's nine categories and name
no vector. Effect: TL minus T on llama3.1, reported whatever the sign.

## Attack

1. **Judge swap.** Re-score every item with the secondary judge; report Cohen's kappa between
   judges over all items, each judge's item accuracy on P, and whether the H1–H4 signs hold.
2. **List length.** U3's union holds up to 90 items against T's 30. We report recall per item
   and U3@30: the mean recall of 200 random 30-item subsets of each U3 union.
3. **Contamination.** Compare llama3.1 (cut-off before the report) with qwen2.5 and Claude
   (which may have read it).
4. **Generic mass.** Report recall above the decoy, and BPOP.

## Primary metric

Recall = (distinct RAND vectors that the primary judge assigns to at least one item) / 38,
per run, averaged over seeds. The answer to the question is T minus U3 on llama3.1, with a
95% percentile bootstrap interval over seeds (2,000 resamples) and a two-sided permutation
test (5,000 permutations).

## Decision rule

- If the interval for T − U3 lies above 0: the critic loop is worth its calls; recommend it.
- If it lies below 0: spend the calls on independent passes instead.
- If it contains 0: no detectable difference at this sample size; report the null and the
  interval, and recommend the cheaper, simpler U3.
- Holm correction across H1–H3 on llama3.1 (three tests). H4 and H5 are reported with
  intervals only.

## Seeds and split

Seeds 0–5 for every condition (6 runs each, 108 runs in all). There is no train/test split:
nothing is fitted. The reference list, the system description, the prompts and the lenses
were fixed before the freeze and are not changed after seeing main results.

## Analysis plan

- Per arm and model: mean recall with a bootstrap 95% CI; items per run; share of items
  labelled 0; recall above decoy.
- H1–H3: differences of means with bootstrap CI and permutation p, Holm-adjusted.
- Per-category recall (nine categories) per arm, as a heatmap figure (H5).
- Missed-by-single-pass: vectors covered by at least one T or TL run but by no S1 run, and
  vectors never covered by any llama3.1 arm.
- Seed agreement: mean pairwise Jaccard of covered-vector sets between seeds of each arm.
- Robustness: everything above repeated with the secondary judge; kappa; U3@30.
- Truncation: `rops-run report`; any condition above 2% truncation is flagged.
- Claude arms: reported in their own table, never pooled with local results.

## Budget

USD 0. All local calls use Ollama on the owner's M1 laptop. Claude arms run on the owner's
subscription (quota only). About 3,500 judge calls and 230 generator calls. Clock stop: runs
not finished by Mon 7 Dec 01:00 Lagos are cut and reported as missing; runs are never cut
because of their own results. If Claude quota runs out, S1-K and T-K are reported with the
seeds that finished.

## Outcomes

- T − U3 interval above 0: the critic finds vectors that equal-compute sampling misses.
- T − U3 interval below 0: independent sampling beats critique at equal calls.
- Null: the interval contains 0; we report it as a null with its interval.
- Positive control fails (P − D-L < 0.20): the instrument is not trusted; we report it and
  switch to RQ 2.4.
- TL − T null or negative: generic lenses do not help the critic; reported as is.
