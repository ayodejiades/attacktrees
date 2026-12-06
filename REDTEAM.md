# Red team

### A1: What decision changes, and for whom, if this result is true?
Status: fixed
Response: The user is a security lead at a frontier AI lab drafting a model-weight threat model with a small model budget. The decision is how to spend a fixed number of calls: on a generator-critic loop or on independent passes merged. The result says merge independent passes (22.3 of 38 vectors against 10.3 for the loop, llama3.1), read the output against a decoy, and assign an analyst to the vectors no setup reached (human intelligence, armed break-in, candidate placement, organisationally approved access).

### A2: Where is the positive control, what number did it give, and is it in Results?
Status: fixed
Response: Section 4.1, the first paragraph of Results, and the abstract. P (one sentence per RAND vector, judged blind) reached 0.80 against 0.27 for the bakery decoy, a difference of 0.54 [0.49, 0.57], past the preregistered 0.20. rops-run grid ran P and D-L first and would have stopped the grid on a failure.

### A3: Does any comparison change more than one variable at once?
Status: limited
Response: T versus T0 changes only the critic and revision (same tree prompt, same 30-leaf cap). TL versus T changes only the lens block in the critic prompt. T versus U3 is the compute-matched contrast and by design changes two things at once, the format (tree vs list) and the use of the calls (critique vs sampling); T0 versus S1 isolates the format so the two parts can be read off. SG changes the whole prompt (it is a tool baseline, not a contrast). The Claude arms change the model and its settings (the CLI sets no temperature or output cap) and are a ceiling only.

### A4: Could the headline be an artefact of a token cap, truncation, parser, prompt format or judge?
Status: limited
Response: Truncation: rops-run report shows 0.0% truncated generations in every condition (gen_truncated.* = 0). Parser: one llama3.1 seed per tree arm wrote no "LEAF:" markers and scored zero; dropping those runs leaves T - U3 at -0.26 [-0.32, -0.20]. Judge: the second judge gives -0.26 and a full Claude re-judge (D2) gives -0.33; kappa between the local judges is 0.30 and their exact-vector agreement with Claude is 47% and 34%, which the paper reports. Length/format: cutting U3 to the critic tree's own item count removes the gap (-0.00 [-0.03, 0.03]); the paper now states that the loop loses through item volume, not item quality. The 30-item cap binds the revision call (limitation stated).

### A5: Does the abstract state anything that Limitations takes back or narrows?
Status: fixed
Response: The abstract states the length-matched null itself ("the loop loses because it writes fewer items for the same calls, not worse ones"), names the Claude ceiling as possibly contaminated only through Methods and Limitations, and limits the recommendation to "a security lead with a small budget". Limitations adds one system, one answer key, small models and six seeds, none of which contradicts an abstract sentence.

### A6: Do the prereg URL and code URL load, and does the code reproduce the headline numbers?
Status: limited
Response: Both URLs point to github.com/ayodejiades/attacktrees (tag prereg-v1). The repository is private until the owner makes it public before submission; rops-final F6 checks that both load. `make analyze` rebuilds every claim from the committed runs; `rops-claims verify` matches every number in the paper to the claims table.

### A7: What was built or run before the weekend, and is it disclosed?
Status: fixed
Response: The paper's "What is new this weekend" names the ResearchOps tooling and the ATT&CK v17.1 extract from the team's first entry (github.com/ayodejiades/threatintel). Everything else (system description, glosses, harness, prompts, analysis, runs) is dated 6 to 7 December 2026 in the git history.

### A8: If an LLM judge scored anything, what is its agreement with hand labels?
Status: limited
Response: No hand labels yet (labels/sample.csv is ready for the owner; analysis/06_labels.py scores it if labels/owner_labels.csv is added). Instead: on the positive control, whose answers are known, the primary judge picks the source vector for 77% of items and the second judge for 81%; on a 140-item stratified sample, agreement with Claude Opus 5.5 is 51% (kappa 0.48) and 31% (kappa 0.28), and 93-94% on any-vector versus none; Claude's own test-retest is 86% (kappa 0.85). Every result is re-scored with Claude (D2) and the main contrast holds.

### A9: How many seeds or samples per cell, and is variance reported?
Status: fixed
Response: Six seeds per condition (108 runs), each with its own Ollama sampling seed. Every mean has a 95% bootstrap interval over seeds, every contrast a bootstrap interval and a permutation p, Holm-adjusted across H1 to H3; seed agreement (Jaccard of covered sets) is reported per arm.

### A10: Does every reported metric have a scale a non-specialist can read?
Status: fixed
Response: Recall is given as a share of 38 and also as a count of vectors (for example "12 of 38"); contrasts are also given in vectors.

### A11: Does Methods describe exactly what ran, with settings identical to configs/?
Status: fixed
Response: Methods gives temperature 0.7, the 8,192-token context, the 30-item cap, the critic's 15-point limit, the judges at temperature 0, six seeds, and the threshold 0.20, all as in configs/experiment.json; every such number is also a cfg.* claim (from the config) or a design.* claim (analysis/00_design.py, read from the config, data and prompts), so rops-claims verify checks it.

### A12: Is any section a second paper that should be cut?
Status: fixed
Response: No. The qwen2.5 replication, the Claude ceiling and the Claude re-judge each test the main contrast (secondary model, frontier model, stronger judge); STRIDE GPT and BPOP are baselines. Figures 2 and 3 moved to an appendix to keep the main text within eight pages.

### A13: Which three paragraphs read most like generated text, and did a human rewrite each one in their own words?
Status: limited
Response: The whole draft was written by Claude Opus 5.5 at the owner's instruction, and the LLM Usage Statement says so. An external voice audit (docs/draft/redteam_external.md) flagged the abstract, the Discussion paragraph "Why the loop loses" and the Conclusion as the most template-like. The owner rewrote the abstract and the Conclusion in the final Doc; "Why the loop loses" is still Claude's shortened wording, and the rest of the text has light copy edits.

### N1: The tree arms share their first call with each other, and S1 is the first list of U3; are the contrasts independent?
Status: limited
Response: No. Each call's seed is 1000 times the run seed plus the call index, so T and TL revise exactly the tree T0 reports for that seed (checked: identical first-call text in all six llama3.1 seeds), and U3 contains S1's list. Every contrast is analysed unpaired, which ignores this positive correlation and so gives intervals no narrower than a paired test would. Methods states it.

### N2: The decoy reaches about a quarter of the RAND vectors; is recall measuring threat modelling of Meridian or generic security vocabulary?
Status: limited
Response: Partly the second. A bakery-website threat list reaches 0.27 of the vectors, so recall has a high floor of generic attacks (phishing, stolen credentials, unpatched software). The paper reads every arm against the decoy (H4) and reports which categories only Meridian-specific lists reach (Figure 2 and the never-covered list). The main contrast is between two arms with the same floor, so the floor does not explain it.

### N3: Each item gets one label, so a list item that names two RAND vectors counts once; does that penalise long, compound list items or terse tree leaves?
Status: limited
Response: The single-label rule is preregistered and applies to every arm alike. Tree leaves are one sentence each by prompt, and list items are one line each, so neither format is systematically compound. The vectors-per-item claims (vectors_per_item.*) show the tree arms reach more distinct vectors per item than the merged lists, and cutting U3 to the tree's own item count removes the gap (N7), so the tree's loss comes from producing fewer items, not from compound items.

### N4: STRIDE GPT was written for application threat models, not for a weight-theft goal; is SG a fair baseline?
Status: limited
Response: SG is the tool used exactly as shipped (its own prompt builder, application type "Cloud application", unedited), which is what a security lead would get by running it. It is reported as a tool baseline, not as a contrast in H1 to H3, and the paper says that its prompt does not target theft of weights.

### N5: The Claude re-judge (D2) was added after seeing low agreement on the D1 sample; is that a forking path?
Status: limited
Response: Yes, it was added after seeing data, which is why it is a recorded deviation, labelled exploratory, and never replaces the preregistered primary judge. It is reported whether or not it agrees with the primary result, and it labels every item of every arm, including the decoy and P, with the same prompt and in shuffled batches that mix arms.

### N6: Is the decoy floor matched to U3's item count, or would three merged bakery runs also score high?
Status: fixed
Response: Checked with existing runs (analysis/04_robustness.py, decoy3.*): the union of three bakery runs reaches 0.45 [0.44, 0.46] for llama3.1, and U3 still beats it by 0.14 [0.10, 0.18] (0.20 for qwen2.5). Reported in Section 4.4.

### N7: At the critic tree's own length, rather than 30 items, does the gap survive?
Status: fixed
Response: No, and the paper now says so. Cutting each U3 union to the critic tree's item count in the same seed gives -0.00 [-0.03, 0.03] for llama3.1 and -0.01 [-0.04, 0.01] for qwen2.5 (u3atT.*). The title, abstract, Results 4.2, Discussion and Conclusion state that the loop loses through item volume at equal calls, not item quality. Claude's trees were full length and still lost, which the paper reports as the exception.

### N8: Do the judges favour their own generator (qwen2.5 judges qwen2.5's lists; Claude judges its own ceiling arms)?
Status: limited
Response: The primary judge agrees with Claude more on qwen2.5's items (54%) than on llama3.1's (35%) and scores qwen2.5's merged passes 0.07 [0.04, 0.12] above Claude does (cj.selfpref.*); Section 4.8 reports it and the Claude re-judge removes it for the local arms. Claude's refusal on 40 leaves of its own trees is not random missingness; the paper says the T-K Claude-judge numbers use four seeds and treats the ceiling as exploratory.

### N9: The Claude ceiling ran through the CLI with no temperature or seed; what are its seeds, and does the abstract compare 1 call with 3?
Status: limited
Response: Methods now states that the CLI sets no temperature or seed, so the six runs are repeated calls, not seeded samples. The abstract's -0.10 compares Claude's 3-call loop with its 1-call list on purpose: the loop lost even with three times the calls. There is no U3-K arm, so the paper makes no equal-call claim at frontier scale.
