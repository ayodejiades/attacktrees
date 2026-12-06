# Red team: draft answers (Claude Opus 5.5, for the owner to check and copy into REDTEAM.md)

Answers marked RESULTS are filled after `make analyze`.

### A1: What decision changes, and for whom, if this result is true?
Status: fixed
Response: RESULTS. The user is a security lead at a frontier AI lab drafting a model-weight threat model with a small model budget. The decision is how to spend a fixed number of model calls: on a generator-critic loop (T, TL) or on independent passes merged (U3), and which RAND categories still need a human because no setup covers them.

### A2: Where is the positive control, what number did it give, and is it in Results?
Status: fixed
Response: RESULTS. P (one known-label sentence per RAND vector, judged blind) against the bakery decoy D-L; threshold 0.20; `rops-run grid` ran P and D-L first and would have stopped. The number is the first paragraph of Results.

### A3: Does any comparison change more than one variable at once?
Status: limited
Response: T versus T0 changes only the critic and revision (same tree prompt, same 30-leaf cap). TL versus T changes only the lens block in the critic prompt. T versus U3 is the compute-matched contrast and by design changes two things at once, the format (tree vs list) and the use of the calls (critique vs sampling); T0 versus S1 isolates the format so the two parts can be read off. SG changes the whole prompt (it is a tool baseline, not a contrast). The Claude arms change the model and its settings (the CLI sets no temperature or output cap) and are a ceiling only.

### A4: Could the headline be an artefact of a token cap, truncation, parser, prompt format or judge?
Status: RESULTS
Response: RESULTS (truncation from rops-run report; parse counts per arm; judge kappa, P item accuracy, Claude reference labels; U3@30 length match).

### A5: Does the abstract state anything that Limitations takes back or narrows?
Status: RESULTS
Response: RESULTS.

### A6: Do the prereg URL and code URL load, and does the code reproduce the headline numbers?
Status: limited
Response: Both URLs point to github.com/ayodejiades/attacktrees (tag prereg-v1). The repository is private until the owner makes it public before submission; rops-final F6 checks that both load. `make analyze` rebuilds every claim from the committed runs; `rops-claims verify` matches every number in the paper to the claims table.

### A7: What was built or run before the weekend, and is it disclosed?
Status: fixed
Response: The paper's "What is new this weekend" names the ResearchOps tooling and the ATT&CK v17.1 extract from the team's first entry (github.com/ayodejiades/threatintel). Everything else (system description, glosses, harness, prompts, analysis, runs) is dated 6 to 7 December 2026 in the git history.

### A8: If an LLM judge scored anything, what is its agreement with hand labels?
Status: RESULTS
Response: RESULTS (P item accuracy per judge; kappa between the two judges; Claude reference labels on the stratified sample; owner hand labels if provided).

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
Status: RESULTS
Response: RESULTS.

### A13: Which three paragraphs read most like generated text, and did a human rewrite each one in their own words?
Status: RESULTS (owner)
Response: RESULTS.

### N1: The tree arms share their first call with each other, and S1 is the first list of U3; are the contrasts independent?
Status: limited
Response: No. Each call's seed is 1000 times the run seed plus the call index, so T and TL revise exactly the tree T0 reports for that seed (checked: identical first-call text in all six llama3.1 seeds), and U3 contains S1's list. Every contrast is analysed unpaired, which ignores this positive correlation and so gives intervals no narrower than a paired test would. Methods states it.

### N2: The decoy reaches about a quarter of the RAND vectors; is recall measuring threat modelling of Meridian or generic security vocabulary?
Status: limited
Response: Partly the second. A bakery-website threat list reaches 0.27 of the vectors, so recall has a high floor of generic attacks (phishing, stolen credentials, unpatched software). The paper reads every arm against the decoy (H4) and reports which categories only Meridian-specific lists reach (Figure 2 and the never-covered list). The main contrast is between two arms with the same floor, so the floor does not explain it.

### N3: Each item gets one label, so a list item that names two RAND vectors counts once; does that penalise long, compound list items or terse tree leaves?
Status: limited
Response: The single-label rule is preregistered and applies to every arm alike. Tree leaves are one sentence each by prompt, and list items are one line each, so neither format is systematically compound. The vectors-per-item claims (vectors_per_item.*) show the tree arms reach more distinct vectors per item than the merged lists, so the tree's loss comes from producing fewer items, which the U3@30 length-matched check addresses directly.

### N4: STRIDE GPT was written for application threat models, not for a weight-theft goal; is SG a fair baseline?
Status: limited
Response: SG is the tool used exactly as shipped (its own prompt builder, application type "Cloud application", unedited), which is what a security lead would get by running it. It is reported as a tool baseline, not as a contrast in H1 to H3, and the paper says that its prompt does not target theft of weights.

### N5: The Claude re-judge (D2) was added after seeing low agreement on the D1 sample; is that a forking path?
Status: limited
Response: Yes, it was added after seeing data, which is why it is a recorded deviation, labelled exploratory, and never replaces the preregistered primary judge. It is reported whether or not it agrees with the primary result, and it labels every item of every arm, including the decoy and P, with the same prompt and in shuffled batches that mix arms.
