# Deviations

## D1: Claude reference labels on a stratified sample (added 6 Dec 2026, after the freeze, exploratory)

What changed: a stratified random sample of judged items (ten per local generator arm and decoy, 140 items; harness/label_sample.py) was labelled by Claude Opus 5.5 with the same 38-vector prompt as the local judges. analysis/06_labels.py reports each local judge's accuracy and kappa against those labels. Why: the preregistered judge checks (positive-control item accuracy, two-judge kappa) cannot show whether both local judges share a bias, and red-team attack A8 asks for agreement with an independent labeller. No preregistered analysis changed.

## D2: full Claude re-judge of every item (added 6 Dec 2026, after the freeze, exploratory)

What changed: because the D1 sample showed low exact-vector agreement between the local judges and Claude, Claude Opus 5.5 labelled every distinct item of every run (harness/rejudge_claude.py), and analysis/07_claude_judge.py re-scores every result under those labels. The preregistered primary judge (qwen2.5:7b) and every preregistered test are unchanged; the Claude-judged results are reported as exploratory. Claude declined one batch of 40 items (the leaves of its own runs T-K-s4 and T-K-s5); they were not resubmitted, so Claude-judged numbers for T-K use four seeds.

## D3: paired-by-seed sensitivity for H1 to H3 (added 6 Dec 2026, after the freeze, exploratory)

What changed: arms that share a seed share their first call (T and TL revise the tree T0 reports for that seed; S1 is U3's first list), and QUESTION.md describes the intervention as paired by seed. analysis/04_robustness.py adds paired versions of the H1 to H3 contrasts (mean per-seed difference, bootstrap interval, exact sign-flip test). The preregistered unpaired tests remain primary; the paired results are exploratory.
