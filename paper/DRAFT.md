# Resampling Beats Critique: LLM Attack Trees with a Critic Find Fewer of RAND's Model-Weight Theft Vectors Because They Write Fewer Items

Ayodeji Adesegun, Independent Researcher

With Apart Research

## Abstract

Agent frameworks for threat modelling now pair an attack-tree generator with a critic that looks for gaps. We ask whether, at the same number of model calls, such a loop finds more of the 38 attack vectors that RAND lists for stealing frontier model weights than independent single passes do. Two local models, llama3.1:8b (whose training data predates the final RAND report) and qwen2.5:7b, threat-modelled a fictional AI developer; local judges mapped each item to RAND's list, and Claude Opus 5.5 re-judged every item as an exploratory check. A positive control passed: lists written from the vectors reached 0.80 of them, against 0.27 for a decoy that threat-models a bakery. At three calls each, llama3.1's attack tree with a critic reached 0.27 of the vectors and three merged single passes reached 0.59, a difference of -0.32 [-0.44, -0.22] (Holm-adjusted p = 0.0042). The gap held under a second judge and under Claude (-0.33), and qwen2.5 showed it too (-0.27). It vanished when each merged list was cut to the critic tree's own length (-0.00 [-0.03, 0.03]): the loop loses because it writes fewer items for the same calls, not worse ones. The critic improved the tree it revised by 0.07, and generic review lenses added nothing measurable. Claude's critic loop, whose trees were full length, lost to Claude's single list (-0.10). For a security lead with a small budget, independent passes are the better use of calls, and several of RAND's vectors still need an analyst.

## 1. Introduction

A security lead at a frontier AI lab has to write down how someone could steal the lab's model weights, and has a small budget of model calls and analyst hours for a first draft. Agent frameworks for threat modelling now offer generator-critic loops that build an attack tree, ask a second model to find gaps, and revise. RQ 2.5 of this sprint asks whether such agents find attack vectors that a single pass misses. That comparison is easy to rig in the critic's favour: the loop makes three calls and the single pass makes one, so any gain may come from the extra samples rather than from the critique.

We ran the comparison at equal calls. A fictional developer, Meridian AI, keeps its weights in a leased colocation hall; a local model writes a threat list or an attack tree for the goal of stealing them. We score every list against the 38 attack vectors in nine categories that RAND published for exactly this goal (Nevo et al., 2024). The RAND list is an expert-built answer key that the primary model cannot have memorised: llama3.1:8b's pretraining data ends in December 2023 (Meta, 2024), and the final RAND report appeared in May 2024. RAND published an interim report in 2023 (Nevo et al., 2023), so we claim only that the primary model predates the final list.

The main contrast is a tree with a critic and a revision (three calls) against three independent single passes merged (three calls). Around it we place a single pass, a tree without a critic, a critic given six generic review lenses, the STRIDE GPT prompt (Adams, 2024), a non-LLM list of the 30 most used ATT&CK techniques, a decoy that threat-models an unrelated bakery website, and a positive control that checks the judge on sentences whose correct vector is known.

Our contributions are four. First, a test of a generator-critic loop for threat modelling at equal calls, with an ablation (no critic) and an intervention (critic lenses), scored against an expert answer key that the primary model predates. Second, the finding that independent passes beat the critic loop at equal calls, and the reason: matched by item count the two are level, so the loop loses by writing fewer items. Third, a set of instrument checks that we recommend for any evaluation of LLM threat models against an expert list: a positive control, a decoy floor and a re-judge with a stronger model. Fourth, the list of RAND vectors that no setup reached, which is where an analyst's time should go.

## 2. Related Work and What Is New

LLM threat modelling has mostly been evaluated against expert threat lists for software and cloud systems. ACSE-Eval scores six models on a hundred AWS deployments (Munshi et al., 2025). Zelenskiy and Sadovykh (2025) compare a single agent with a two-agent STRIDE workflow on two dozen system descriptions with several hundred known threats. Iyer et al. (2026) report that a grounded multi-agent pipeline that builds attack trees beats single-shot and ablation baselines, and Pecka et al. (2026) find that several models together find more confirmed cloud threats than one, through breadth rather than agreement. None of these compares a critic loop with independent passes at the same number of calls, and none uses the model-weight threat list.

Outside security, intrinsic self-correction often fails to improve reasoning without external feedback (Huang et al., 2024), and on mathematics benchmarks Self-Refine (Madaan et al., 2023) and Reflexion lose to repeated sampling at equal token cost for 1.5B to 7B models (Mirzaei, 2026). Threat enumeration differs from those benchmarks: there is no single right answer, and coverage, not correctness, is what a critic could add. We test whether the sampling result carries over to that setting.

What is new this weekend. Everything in this project was designed and run on 6 and 7 December 2026: the reference system description, the 38-vector judge prompt and glosses, the harness, the prompts, the analysis and every run. Two things came from before. The ResearchOps tooling that checks the pipeline (preregistration tag, call ledger, claims table) is the team's own and was used in earlier sprint entries. The ATT&CK v17.1 extract from which the non-LLM baseline is drawn was built for our first entry in this sprint (https://github.com/ayodejiades/threatintel); no code or result from that project is reused.

## 3. Methods

Reference system and answer key. The Meridian description (291 words, in the repository) covers the hall, hardware vendors, the software stack, networks, identity and key management, the cloud services, staff, contractors, investors and the public API. It names no attack. The answer key is RAND's Table 5.1: 38 vectors in nine categories, from exploiting unpatched software to military takeover. For the judge we wrote a one-line gloss of each vector in our own words.

Generators and arms. The local generators are llama3.1:8b (primary; Meta, 2024) and qwen2.5:7b (Qwen Team, 2024), run in Ollama with an 8,192-token context, temperature 0.7 and a fixed sampling seed per call. Lists and trees are capped at 30 items. S1 asks for a numbered list of attack vectors. U3 runs S1 three times with different seeds and merges the lists. T0 asks for an attack tree as an indented outline whose leaves are concrete vectors. T adds a critic call (a reviewer lists up to 15 missing branches or bad leaves) and a revision call that rewrites the tree. TL is T with the critic also given six generic lenses: people; physical; technical; supply chain; the AI model and its interfaces; the organisation. The lenses are not RAND's categories and name no vector. SG is the STRIDE GPT threat-model prompt, built by the vendored tool's own function with no edits. BPOP is the 30 parent ATT&CK techniques used by the most groups in release 17.1. The decoys D-L and D-Q run the S1 prompt on a fictional bakery website and score the result against the RAND list. S1-K and T-K run S1 and T on Claude Opus 5.5 through the Claude Code command line, as a ceiling; that model may have read the RAND report. The command line sets no temperature or seed, so its six runs per arm are repeated calls, not seeded samples.

Judging and metric. Every item is labelled by two local judges, qwen2.5:7b (primary) and llama3.1:8b, at temperature 0 with the same prompt: the 38 vectors with glosses, and an instruction to reply with the number of the one best match, or 0 for none. Recall is the number of distinct vectors that the primary judge assigns to at least one item, divided by 38. We report the mean over six seeds with a 95% bootstrap interval, differences between arms with a bootstrap interval over seeds, and a two-sided permutation test, Holm-adjusted across the three llama3.1 hypotheses.

Positive control. P gives llama3.1 the 38 vectors and asks for one concrete sentence per vector applied to Meridian; each sentence is then judged without its number. If the instrument works, P's recall must exceed the llama3.1 decoy by at least 0.20; the grid ran P and the decoy first and would have stopped otherwise. P also measures each judge's accuracy on items with a known answer.

Sampling seeds. Each call's seed is 1000 times the run seed plus the call's index within the run. Arms that share a prompt therefore share their first call: T and TL revise the very tree that T0 reports for the same seed, and S1's list is the first of U3's three lists. We analyse every contrast as unpaired, which ignores this positive correlation; the intervals are therefore no narrower than a paired analysis would give.

Preregistration and deviations. The design, hypotheses and decision rule were frozen before any main run (tag prereg-v1). Three exploratory checks were added after the freeze and are recorded as deviations. D1: Claude Opus 5.5 labelled a stratified random sample of judged items (up to ten per arm) with the same 38-vector prompt, to measure how often each local judge picks the vector a stronger model picks. D2: because that agreement was low, Claude labelled every distinct item, and we report every result again under its labels. D3: paired-by-seed versions of the H1 to H3 tests, because arms that share a seed share their first call. The primary judge and every preregistered test are unchanged; D1 to D3 are exploratory.

## 4. Results

Recall is the share of RAND's 38 vectors that an arm's list reaches, as labelled by the primary judge; we also give it as a count of vectors. Intervals are 95% bootstrap intervals over six seeds.

### 4.1 The instrument works

The positive control passed. Lists written from the RAND vectors themselves reached 0.80 [0.78, 0.82] of them (30.5 vectors), against 0.27 [0.23, 0.30] for the llama3.1 decoy, a difference of 0.54 [0.49, 0.57], well past the preregistered 0.20. On those sentences, whose right answer is known, the primary judge chose the source vector for 77% [75, 79] of items and the second judge for 81% [73, 89]. The decoy's 0.27 is the floor every arm should be read against: a threat list for a bakery website reaches 10.2 vectors on average, because phishing, stolen passwords and unpatched software are threats to any organisation.

### 4.2 The critic loop loses to independent passes at equal calls (H1)

At three calls each, the attack tree with a critic and a revision reached 0.27 [0.15, 0.36] of the vectors and three merged single passes reached 0.59 [0.55, 0.62]. The difference is -0.32 [-0.44, -0.22] in recall and -12.0 in vectors (Holm-adjusted p = 0.0042), in the direction we preregistered. Even one single pass (0.36 [0.32, 0.40]) is above the tree with a critic. Figure 1 shows every arm.

![Figure 1. Recall of RAND's 38 model-weight attack vectors by generation setup (mean over seeds, 95% bootstrap interval; primary judge qwen2.5:7b). U3 and T/TL each use three generator calls. Horizontal lines: the positive control P, the bakery-website decoy, and the 30 most used ATT&CK techniques.](figures/fig1_recall_by_arm.png)

The gap comes from length. The critic tree has 17.0 items, against 28.7 for a single list and 87.7 for the merged passes. Random 30-item subsets of each merged list still reached 0.41 [0.39, 0.42], and the tree stays below them by -0.13 [-0.26, -0.04], but subsets cut to the critic tree's own item count in each seed reached 0.33 [0.29, 0.38], level with the tree (-0.00 [-0.03, 0.03], sign-flip p = 0.56 over the five parsed seeds). Item for item, the critiqued tree is no better and no worse than a random sample of list items; it loses because three list calls produce about five times as many items as the loop. With the second judge the difference is -0.26 [-0.39, -0.17]. In one seed of each tree arm llama3.1 wrote its tree without the "LEAF:" markers our preregistered parser reads, so that run scored zero; dropping those runs leaves a difference of -0.26 [-0.32, -0.20].

### 4.3 The critic improves its own tree a little; the lenses add nothing (H2, H3)

Against the tree it revises, the critic added 2.7 vectors (0.07 [-0.07, 0.20], Holm-adjusted p = 0.71). Giving the critic six generic lenses added 1.2 more (0.03 [-0.13, 0.19], Holm-adjusted p = 0.73). Both preregistered intervals contain zero. Because T revises the very tree that T0 reports for the same seed, the seeds can also be paired (D3, added after seeing the data): the critic raised recall in each of the five seeds whose tree was parsed, by 0.07 [0.03, 0.13] on average, with an exact sign-flip p of 0.0625, the smallest that five seeds of one sign and one tie allow. The critic does improve its own tree a little; the lenses do not (paired 0.03 [-0.03, 0.10], p = 0.5). Writing a tree at all costs coverage: the tree without a critic reached 0.20 [0.11, 0.26], below a single list by -0.15 [-0.25, -0.07].

### 4.4 Most tree arms do not beat the decoy (H4)

A single pass beats the bakery decoy by 0.09 [0.03, 0.14] and the merged passes by 0.32 [0.27, 0.37]. The three tree arms do not: the critic tree is 0.00 [-0.11, 0.10] above it. The STRIDE GPT prompt, used as shipped, produced 10.0 threats per run and reached 0.16 [0.12, 0.19] of the vectors, below the decoy by -0.11 [-0.16, -0.06]; its prompt targets application threats, not theft of weights. The non-LLM list of the 30 most used ATT&CK techniques reached 0.13. Every llama3.1 list arm beats it (the single pass by 0.22 [0.18, 0.27]), the critic tree is above it by 0.14 [0.02, 0.23], and STRIDE GPT is level with it (0.03 [-0.01, 0.06]). Merging three bakery runs the way the merged passes are merged raises the decoy to 0.45 [0.44, 0.46]; the merged passes still beat it by 0.14 [0.10, 0.18].

### 4.5 Where the arms miss (H5)

Single passes cover human intelligence and physical access less than unauthorised code and credentials, as preregistered: 0.19 [0.12, 0.26] of the first group's vectors against 0.44 [0.31, 0.56] of the second's. Human intelligence is the weakest category for the lists: no single pass reached any of its five vectors, and the merged passes reached 0.03 [0.00, 0.10] of them, less than the bakery decoy's 0.10 [0.03, 0.17]. It is the one category where the trees lead: the plain critic tree reached 0.13 [0.03, 0.23] of its vectors and the critic with lenses, one of which is "people", reached 0.23 [0.07, 0.40]. The critic trees are also the only llama3.1 arms that reached three vectors at all (prompt-triggered code execution, extortion and organisational leverage), while the lists reached five vectors that no tree reached. No llama3.1 arm reached digital access to air-gapped networks, armed break-in, candidate placement or organisationally approved access. Appendix B shows recall by category (Figure 2) and how often each vector was reached (Figure 3).

### 4.6 qwen2.5 repeats the main result, but its gap is mostly length

With qwen2.5 as the generator the critic tree reached 0.35 [0.32, 0.37] and the merged passes 0.62 [0.57, 0.67]: a difference of -0.27 [-0.32, -0.21], -10.2 in vectors (Holm-adjusted p = 0.0042). It holds under the second judge (-0.14 [-0.17, -0.11]). Unlike llama3.1, qwen2.5 writes full trees, 28.3 leaves against 30.0 items for a single list, and against 30-item subsets of its merged lists (0.38 [0.36, 0.40]) the critic tree is not clearly behind: -0.03 [-0.06, 0.00], p = 0.15; cut to the tree's own length the gap is -0.01 [-0.04, 0.01]. For qwen2.5 the merged passes win by producing more items for the same calls; per item the tree and the list are close (0.47 against 0.52 vectors per item). The critic's gain over its own tree is 0.03 [-0.00, 0.07] (Holm-adjusted p = 0.37), or 0.03 [0.01, 0.06] paired by seed (sign-flip p = 0.125), and the lenses' gain is -0.02 [-0.06, 0.02]. qwen2.5 does not repeat llama3.1's lead of the trees on human intelligence: its critic tree reached 0.07 [0.00, 0.20] of those vectors and its merged passes 0.13 [0.03, 0.27]. Its single passes cover human intelligence and physical access as well as code and credentials (0.39 [0.32, 0.46] against 0.38 [0.29, 0.48]), so H5 holds for llama3.1 only. No qwen2.5 arm reached prompt-triggered code execution, model distillation, armed break-in, candidate placement, organisational leverage or organisationally approved access.

### 4.7 At frontier scale the critic loop still loses (exploratory ceiling)

Claude Opus 5.5 reached 0.50 [0.48, 0.53] of the vectors with one list and 0.40 [0.38, 0.43] with the critic loop, so the loop lost by -0.10 [-0.13, -0.07] to a third of its own calls. Both Claude arms wrote 30.0 items, so here the tree loses at equal length. Claude's critic tree beats llama3.1's (by 0.13 [0.04, 0.25]) but stays below llama3.1's merged passes (-0.18 [-0.22, -0.14]). Claude's lists reach human intelligence far more often than either local model: one list covers 0.37 [0.30, 0.40] of those vectors. Claude may have read the RAND report, so these numbers bound what a possibly contaminated frontier model does; they say little about what it infers from the Meridian description.

### 4.8 The result survives a stronger judge (exploratory, D1 and D2)

The two local judges agree on the exact vector less often than the positive control suggests. On the 140 sampled items of deviation D1, ten from each local generator arm and decoy, the primary judge chose the same vector as Claude Opus 5.5 for 51% [43, 59] of items (kappa 0.48) and the second judge for 31% [24, 39] (kappa 0.28), yet both agreed with Claude on whether an item matches any vector at all for 93% and 94% of items. Over every judged item, the primary judge's agreement with Claude is 47% (kappa 0.45, n = 3384). The local judges mostly find the right neighbourhood but often pick the wrong vector within it. Claude is consistent with itself: the same item labelled in two different batches got the same vector 86% of the time (kappa 0.85).

We therefore scored every run again with Claude as the judge (deviation D2). The main result holds and is slightly larger: the critic tree minus the merged passes is -0.33 [-0.43, -0.25] in recall, -12.5 in vectors (Holm-adjusted p = 0.0042). The critic's gain over its own tree stays within noise (0.04 [-0.08, 0.15]), as does the lenses' gain (0.07 [-0.07, 0.21]). Under Claude the instrument is sharper at both ends: the positive control reaches 0.94 [0.93, 0.95] and the bakery decoy falls to 0.15 [0.10, 0.20], because Claude maps 69% of the bakery items to no vector at all. Against that lower floor the single pass now clears the decoy clearly (0.18 [0.10, 0.25]); the lens critic's interval also excludes zero (0.14 [0.01, 0.26]), though its permutation p is 0.0786; and the plain critic tree and the tree without a critic still do not. Under Claude, nine vectors were reached by no llama3.1 arm, among them armed break-in, military takeover, candidate placement, model distillation and backdoors in products. The primary judge agrees with Claude more often on qwen2.5's own items (54%) than on llama3.1's (35%), and it scores qwen2.5's merged passes 0.07 [0.04, 0.12] above Claude does, so the qwen2.5 comparisons may carry some self-preference; Claude's labels do not share it. For qwen2.5 the main contrast under Claude is -0.23 [-0.30, -0.17], -8.8 in vectors (Holm-adjusted p = 0.0042). Claude declined, with a safety refusal, to label one batch of 40 items, the leaves of two of its own critic trees; we did not resubmit them, so its scores for that ceiling arm use four seeds.

## 5. Discussion and Limitations

The preregistered decision rule settles the main question: the interval for the critic tree minus the merged passes lies below zero, so the rule says to spend the calls on independent passes. We tried to break that result: it survived a second judge, a stronger judge and a decoy merged like the lists, and it did not survive cutting the merged lists to the tree's own length, which shows why the loop loses.

What the security lead should do. With three calls of a small local model, the best use we found is to run the plain list prompt three times and merge the lists. That reached 22.3 of the 38 vectors on average, against 10.3 for a critic loop at the same cost. The critic loop is not useless: it improves its own tree, and it is the only setup that reaches the human-intelligence vectors. But the tree format it works on costs more coverage than the critic gives back, so when coverage is the goal the loop is the wrong place to spend calls. The same holds for qwen2.5, where the merged passes win mainly by producing more items, and for Claude Opus 5.5, whose critic loop lost even to its own single list.

Why the loop loses. Item for item it does not: cut to the tree's length, the merged lists score the same as the tree for both local models. Its deficit is volume: per call it emits fewer items. llama3.1's trees are short, and the critic's revision also lengthens them, from 11.0 items to 17.0, against 28.7 for a single list. Merging three lists triples the item count, and the lists differ: two single lists of the same model share on average 0.46 of their covered vectors (Jaccard). This fits results outside security that repeated sampling beats self-refinement at equal cost for small models (Huang et al., 2024; Mirzaei, 2026). Claude is the exception: its trees were as long as its lists and still lost, so at frontier scale the tree format itself may cost coverage.

What no setup covers. Some vectors were missed by every llama3.1 arm under both judges: digital access to air-gapped networks, armed break-in, candidate placement and organisationally approved access. The last three were also missed by every qwen2.5 arm. Human intelligence as a whole is barely reached by the local models' lists, though Claude's lists reach it. These are the parts of a model-weight threat model that still need an analyst or an explicit checklist; generic review lenses moved the critic toward people only a little.

How to evaluate such tools. Two lessons for anyone scoring LLM threat models against an expert list. First, report a decoy floor: a list written for a bakery reaches about a quarter of RAND's vectors with the primary judge, so raw recall overstates what a tool knows about the target. Second, check the judge on items with known answers and against a stronger labeller: our local judges found the right family of vector but agreed with Claude on the exact vector for under half of the items. Our main contrast survived both judges, but finer claims, such as which category an arm covers, depend on the judge.

Limitations. One fictional system, one goal, one answer key and six seeds per arm bound every result here; Appendix A lists the limits in full, including the contamination of the comparison models, the parser and the call-based compute match.

## 6. Conclusion

At three calls each, an attack tree with a critic found fewer of RAND's 38 model-weight theft vectors than three independent lists merged, for both local models, under both local judges and under a stronger judge, and the same loop at frontier scale lost to a single list. Matched by item count, the local models' trees and lists are level, and the loop falls behind only through volume. A security lead drafting this threat model with a small model budget should spend calls on independent passes, read the result against a decoy, and assign an analyst to the vectors no setup reached: human intelligence, armed break-in, candidate placement and organisationally approved access. The next experiment is a critic that extends merged lists instead of trees, and a second reference system with its own expert list.

## Code and Data

Code, data, prompts, transcripts of every call and the call ledger: https://github.com/ayodejiades/attacktrees

Preregistration: https://github.com/ayodejiades/attacktrees/tree/prereg-v1

## References

Adams, M. (2024). STRIDE GPT [Computer software]. https://github.com/mrwadams/stride-gpt

Huang, J., Chen, X., Mishra, S., Zheng, H. S., Yu, A. W., Song, X., & Zhou, D. (2024). Large language models cannot self-correct reasoning yet. International Conference on Learning Representations. https://arxiv.org/abs/2310.01798

Iyer, A., Demirkan, T., Koneru, K., Siddharthan, A., Kumar, S., & Radhakrishnan, R. (2026). From requirements to attack trees: Grounded LLM agents for design-time security review (arXiv:2610.03820). arXiv. https://doi.org/10.48550/arXiv.2610.03820

Madaan, A., Tandon, N., Gupta, P., Hallinan, S., Gao, L., Wiegreffe, S., Alon, U., Dziri, N., Prabhumoye, S., Yang, Y., Gupta, S., Majumder, B. P., Hermann, K., Welleck, S., Yazdanbakhsh, A., & Clark, P. (2023). Self-Refine: Iterative refinement with self-feedback. Advances in Neural Information Processing Systems. https://arxiv.org/abs/2303.17651

Meta. (2024). Llama 3.1 model card. https://github.com/meta-llama/llama-models/blob/main/models/llama3_1/MODEL_CARD.md

Mirzaei, I. (2026). Sample more, reflect less: Self-Refine and Reflexion lose to repeated sampling at equal token cost, from 1.5B to 7B (arXiv:2607.28576). arXiv. https://arxiv.org/abs/2607.28576

Munshi, S., Pathak, S., Ghatode, S., Priyadarshini, T., Chandramouleeswaran, D., & Rana, A. (2025). ACSE-Eval: Can LLMs threat model real-world cloud infrastructure? (arXiv:2505.11565). arXiv. https://arxiv.org/abs/2505.11565

Nevo, S., Lahav, D., Karpur, A., Alstott, J., & Matheny, J. (2023). Securing artificial intelligence model weights: Interim report (WR-A2849-1). RAND Corporation. Superseded by RR-A2849-1.

Nevo, S., Lahav, D., Karpur, A., Bar-On, Y., Bradley, H. A., & Alstott, J. (2024). Securing AI model weights: Preventing theft and misuse of frontier models (RR-A2849-1). RAND Corporation. https://www.rand.org/pubs/research_reports/RRA2849-1.html

Pecka, N., Ben Othmane, L., & Bryce, R. (2026). Validating AI-discovered cloud threats on live infrastructure: A multi-model, multi-cloud study (arXiv:2611.10947). arXiv. https://arxiv.org/abs/2611.10947

Qwen Team. (2024). Qwen2.5 technical report (arXiv:2412.15115). arXiv. https://arxiv.org/abs/2412.15115

Zelenskiy, L., & Sadovykh, A. (2025). Extracting threats from system descriptions with LLMs: Comparing one and two agents strategies. In Testing Software and Systems (ICTSS 2025), Lecture Notes in Computer Science (pp. 231–247). Springer. https://doi.org/10.1007/978-3-032-05188-2_15

## Appendix A: Limitations and Dual-Use / Ethical Considerations

Limitations. We use one fictional system, one threat goal and one answer key. RAND's 38 vectors are an expert list, not an exhaustive one: a valid attack that RAND does not list scores nothing, and an arm that finds such attacks is under-counted. The generators are 7B and 8B models run locally; the Claude ceiling arms test only whether the direction of the main contrast holds for one frontier model, which may have read the RAND report. The interim RAND report appeared in 2023, within llama3.1's training window, so contamination of the primary model cannot be ruled out, only bounded by the decoy and the gap between arms that share the same model. The 30-item cap also binds the revision call, so a critic can add branches only while the tree has room; qwen2.5's first trees are near the cap. Calls, not tokens, are matched: the arms differ in output length, which the length-matched checks address only for the main contrast. Six seeds per arm give wide intervals; the null results on H2 and H3 are absences of evidence at this sample size, not evidence of no effect. The preregistered parser reads tree leaves from lines marked "LEAF:"; a tree written without those markers scores zero, and we report the main contrasts again with those runs dropped. The local judges are noisy on the exact vector, which is why we add the Claude re-judge; a stronger judge is not ground truth either, and the author's own labels cover only a sample when present.

What this study does not establish. It does not establish that critic loops cannot help threat modelling: other critics, larger models, more rounds, retrieval or tool use could change the result. It does not establish that any arm's list is a usable threat model for a real laboratory, nor that recall of RAND's vectors measures the quality of a threat model beyond coverage of that list.

Collusion. The only interaction between models is the logged exchange between generator and critic within one run; the setup gives no help to models coordinating against their overseers, and it does not measure that.

Dual-use. The attack vectors scored here are those RAND published, at the level of detail of its public report. The system is fictional and the generated lists describe generic attack classes, not operational steps; we release them so that the scoring can be checked. The work is aimed at defenders choosing how to spend model calls on threat modelling, and it gives an attacker nothing that the RAND report does not already give.

## Appendix B: Additional Figures

![Figure 2. Recall within each of RAND's nine attack categories for every llama3.1 arm, pooled over seeds (number of vectors per category in brackets).](figures/fig2_category_heatmap.png)

![Figure 3. How often each of the 38 vectors is covered across all llama3.1 generator runs, coloured by RAND category; vectors at the bottom are the blind spots.](figures/fig3_vector_coverage.png)

## LLM Usage Statement

Claude Opus 5.5 (Anthropic), working as a coding agent in Claude Code, drafted the text of every section of this report at the author's instruction. It also wrote the experiment harness, the analysis scripts and the figures, and ran the experiments under the author's direction. The author's part was to choose the question, to sign off on the design, the preregistration and every deviation, and to edit the draft. Every number in the report is produced by a script in the repository and was checked automatically against the claims table (results/claims.json); none was typed by hand. Claude Opus 5.5 also appears in the study itself, in three disclosed roles: as the ceiling generator arms S1-K and T-K, as the reference labeller of deviation D1, and as the exploratory judge of deviation D2. The generators and judges of the main experiment are llama3.1:8b and qwen2.5:7b, run locally. Every model call, including every Claude call, is logged in the repository's call ledger.

## Author Contributions

Ayodeji Adesegun chose the research question, approved the design, the preregistration and each deviation, and edited the report. Claude Opus 5.5 wrote the code, ran the experiments under the author's direction and drafted the text; the LLM Usage Statement gives the details.
