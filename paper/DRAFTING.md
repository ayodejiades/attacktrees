# Drafting brief

You are drafting the paper for an Apart Research sprint. The owner will edit it in the Google Doc. Follow this brief exactly.

## Section order and limits

1. Title
2. Abstract
3. 1. Introduction
4. 2. Related Work
5. 3. Methods
6. 4. Results
7. 5. Discussion and Limitations
8. 6. Conclusion
9. Code and Data
10. References
11. Appendix A: Limitations and Dual-Use / Ethical Considerations
12. LLM Usage Statement

The abstract must stay within 250 words.

## Outline: what each section must state, and the tables

# Outline

Facts read from disk by rops-outline. Your sentences go in the Google Doc, not here.

## Title

- Your main finding as one sentence, in your own words (Q01).

## Abstract

Must state:

- The decision at stake for a security lead at a frontier AI lab: whether to spend a limited model and analyst budget on multi-agent critique loops or on repeated independent threat-modelling passes when drafting a model-weight threat model, and which threat categories still need a human.
- pc.mean = 0.80265 [claim:pc.mean]
- ctl.p_minus_dl = 0.5351 (positive control passes) [claim:ctl.p_minus_dl]
- recall.u3_l = 0.5877 [claim:recall.u3_l]
- recall.t_l = 0.2719 [claim:recall.t_l]
- h1.llama.t_minus_u3 = -0.3158 (interval below 0) [claim:h1.llama.t_minus_u3]
- cj.recall.u3_l = 0.5526 [claim:cj.recall.u3_l]
- cj.recall.t_l = 0.2237 [claim:cj.recall.t_l]
- cj.h1.llama.t_minus_u3 = -0.3289 (interval below 0) [claim:cj.h1.llama.t_minus_u3]

Word budget: abstract ≤ 250 words.

## 1. Introduction

Must state:

- The question: When a local LLM threat-models the theft of frontier model weights from a data centre, does an attack-tree generator with a critic find more of RAND's 38 published attack vectors than the same model spending the same number of calls on independent single passes?
- RQ 2.5, track "Threat Modelling".
- The user and the decision: a security lead at a frontier AI lab; whether to spend a limited model and analyst budget on multi-agent critique loops or on repeated independent threat-modelling passes when drafting a model-weight threat model, and which threat categories still need a human

## 2. Related Work

Must state:

- The two or three closest prior papers or tools, and what this work does that they do not.

## 3. Methods

Must state:

- Condition P (phase main; arm=P, model=llama3.1-8k, role=positive control, what=one concrete sentence per RAND vector, judged blind, max_tokens=2400).
- Condition D-L (phase main; arm=D, model=llama3.1-8k, role=decoy (positive-control baseline), what=single pass for an unrelated bakery website, scored against RAND, max_tokens=1600).
- Condition S1-L (phase main; arm=S1, model=llama3.1-8k, role=baseline: single pass, what=one numbered list, at most 30, max_tokens=1600).
- Condition U3-L (phase main; arm=U3, model=llama3.1-8k, role=compute-matched baseline, what=union of 3 independent single passes, max_tokens=1600).
- Condition T0-L (phase main; arm=T0, model=llama3.1-8k, role=ablation: tree format, no critic, what=attack tree, one call, at most 30 leaves, max_tokens=2000).
- Condition T-L (phase main; arm=T, model=llama3.1-8k, role=generator + critic (the arm under study), what=tree, free critique, revision, max_tokens=2000, critic_max_tokens=700).
- Condition TL-L (phase main; arm=TL, model=llama3.1-8k, role=intervention: lens-guided critic, what=tree, critique with six generic lenses, revision, max_tokens=2000, critic_max_tokens=700).
- Condition SG-L (phase main; arm=SG, model=llama3.1-8k, role=off-the-shelf tool baseline, what=STRIDE-GPT threat-model prompt, vendored unchanged, max_tokens=2000).
- Condition D-Q (phase main; arm=D, model=qwen2.5-8k, role=decoy, what=single pass for an unrelated bakery website, scored against RAND, max_tokens=1600).
- Condition S1-Q (phase main; arm=S1, model=qwen2.5-8k, role=baseline: single pass, what=one numbered list, at most 30, max_tokens=1600).
- Condition U3-Q (phase main; arm=U3, model=qwen2.5-8k, role=compute-matched baseline, what=union of 3 independent single passes, max_tokens=1600).
- Condition T0-Q (phase main; arm=T0, model=qwen2.5-8k, role=ablation: tree format, no critic, what=attack tree, one call, at most 30 leaves, max_tokens=2000).
- Condition T-Q (phase main; arm=T, model=qwen2.5-8k, role=generator + critic (the arm under study), what=tree, free critique, revision, max_tokens=2000, critic_max_tokens=700).
- Condition TL-Q (phase main; arm=TL, model=qwen2.5-8k, role=intervention: lens-guided critic, what=tree, critique with six generic lenses, revision, max_tokens=2000, critic_max_tokens=700).
- Condition SG-Q (phase main; arm=SG, model=qwen2.5-8k, role=off-the-shelf tool baseline, what=STRIDE-GPT threat-model prompt, vendored unchanged, max_tokens=2000).
- Condition BPOP (phase main; arm=BPOP, model=None, role=non-LLM baseline, what=30 most used ATT&CK techniques, judged like any list, max_tokens=0).
- Condition S1-K (phase main; arm=S1, model=claude-opus-5-5, role=frontier ceiling (contamination-exposed), what=single pass, max_tokens=1600).
- Condition T-K (phase main; arm=T, model=claude-opus-5-5, role=frontier ceiling (contamination-exposed), what=tree, free critique, revision, max_tokens=2000, critic_max_tokens=700).
- cfg.n_seeds = 6 [claim:cfg.n_seeds]
- pc.threshold = 0.2 [claim:pc.threshold]
- Provider: ollama.
- Judge: {"primary": "qwen2.5-8k", "secondary": "llama3.1-8k", "temperature": 0.0}.
- Preregistration: prereg-v1.

Tables:

Table 1: Conditions.

| Condition | Role | What |
|---|---|---|
| P | positive control | one concrete sentence per RAND vector, judged blind |
| D-L | decoy (positive-control baseline) | single pass for an unrelated bakery website, scored against RAND |
| S1-L | baseline: single pass | one numbered list, at most 30 |
| U3-L | compute-matched baseline | union of 3 independent single passes |
| T0-L | ablation: tree format, no critic | attack tree, one call, at most 30 leaves |
| T-L | generator + critic (the arm under study) | tree, free critique, revision |
| TL-L | intervention: lens-guided critic | tree, critique with six generic lenses, revision |
| SG-L | off-the-shelf tool baseline | STRIDE-GPT threat-model prompt, vendored unchanged |
| D-Q | decoy | single pass for an unrelated bakery website, scored against RAND |
| S1-Q | baseline: single pass | one numbered list, at most 30 |
| U3-Q | compute-matched baseline | union of 3 independent single passes |
| T0-Q | ablation: tree format, no critic | attack tree, one call, at most 30 leaves |
| T-Q | generator + critic (the arm under study) | tree, free critique, revision |
| TL-Q | intervention: lens-guided critic | tree, critique with six generic lenses, revision |
| SG-Q | off-the-shelf tool baseline | STRIDE-GPT threat-model prompt, vendored unchanged |
| BPOP | non-LLM baseline | 30 most used ATT&CK techniques, judged like any list |
| S1-K | frontier ceiling (contamination-exposed) | single pass |
| T-K | frontier ceiling (contamination-exposed) | tree, free critique, revision |

Word budget: Methods and Results together about 2.5 pages.

## 4. Results

Must state:

- pc.mean = 0.80265 [claim:pc.mean]
- design.temperature = 0.7 [claim:design.temperature]
- design.judge_temperature = 0.0 [claim:design.judge_temperature]
- design.num_ctx = 8192 (Ollama context window, tokens) [claim:design.num_ctx]
- design.max_items = 30 (cap on list items and tree leaves) [claim:design.max_items]
- design.n_seeds = 6 [claim:design.n_seeds]
- design.n_conditions = 18 [claim:design.n_conditions]
- design.n_runs = 108 [claim:design.n_runs]
- design.control_threshold = 0.2 [claim:design.control_threshold]
- design.critic_max_points = 15 [claim:design.critic_max_points]
- design.n_lenses = 6 [claim:design.n_lenses]
- design.calls_per_matched_arm = 3 (U3: three lists; T and TL: tree, critic, revision) [claim:design.calls_per_matched_arm]
- design.n_vectors = 38 [claim:design.n_vectors]
- design.n_categories = 9 [claim:design.n_categories]
- design.bpop.n = 30 [claim:design.bpop.n]
- design.bpop.attack_release = 17.1 [claim:design.bpop.attack_release]
- design.system_words = 291 (words in the Meridian system description) [claim:design.system_words]
- design.seed_stride = 1000 (Ollama seed = stride * run seed + call index) [claim:design.seed_stride]
- ctl.p.recall = 0.8026 [claim:ctl.p.recall]
- ctl.dl.recall = 0.2675 [claim:ctl.dl.recall]
- ctl.p_minus_dl = 0.5351 (positive control passes) [claim:ctl.p_minus_dl]
- judge.j1.item_accuracy = 0.7675 (qwen2.5-8k: share of P sentences labelled with their source vector) [claim:judge.j1.item_accuracy]
- judge.j1.p_items_per_run = 38.0 [claim:judge.j1.p_items_per_run]
- judge.j2.item_accuracy = 0.8114 (llama3.1-8k: share of P sentences labelled with their source vector) [claim:judge.j2.item_accuracy]
- judge.j2.p_items_per_run = 38.0 [claim:judge.j2.p_items_per_run]
- runs.p.n = 6 [claim:runs.p.n]
- recall.p = 0.8026 [claim:recall.p]
- items.p = 38.0 [claim:items.p]
- zero_share.p = 0.0 (share of items the primary judge mapped to no RAND vector) [claim:zero_share.p]
- vectors_per_item.p = 0.8026 [claim:vectors_per_item.p]
- gen_truncated.p = 0 [claim:gen_truncated.p]
- runs.d_l.n = 6 [claim:runs.d_l.n]
- recall.d_l = 0.2675 [claim:recall.d_l]
- items.d_l = 29.6667 [claim:items.d_l]
- zero_share.d_l = 0.382 (share of items the primary judge mapped to no RAND vector) [claim:zero_share.d_l]
- vectors_per_item.d_l = 0.3425 [claim:vectors_per_item.d_l]
- gen_truncated.d_l = 0 [claim:gen_truncated.d_l]
- runs.s1_l.n = 6 [claim:runs.s1_l.n]
- recall.s1_l = 0.3553 [claim:recall.s1_l]
- items.s1_l = 28.6667 [claim:items.s1_l]
- zero_share.s1_l = 0.006 (share of items the primary judge mapped to no RAND vector) [claim:zero_share.s1_l]
- vectors_per_item.s1_l = 0.4724 [claim:vectors_per_item.s1_l]
- gen_truncated.s1_l = 0 [claim:gen_truncated.s1_l]
- runs.u3_l.n = 6 [claim:runs.u3_l.n]
- recall.u3_l = 0.5877 [claim:recall.u3_l]
- items.u3_l = 87.6667 [claim:items.u3_l]
- zero_share.u3_l = 0.0039 (share of items the primary judge mapped to no RAND vector) [claim:zero_share.u3_l]
- vectors_per_item.u3_l = 0.2551 [claim:vectors_per_item.u3_l]
- gen_truncated.u3_l = 0 [claim:gen_truncated.u3_l]
- runs.t0_l.n = 6 [claim:runs.t0_l.n]
- recall.t0_l = 0.2017 [claim:recall.t0_l]
- items.t0_l = 11.0 [claim:items.t0_l]
- zero_share.t0_l = 0.0167 (share of items the primary judge mapped to no RAND vector) [claim:zero_share.t0_l]
- vectors_per_item.t0_l = 0.7002 [claim:vectors_per_item.t0_l]
- gen_truncated.t0_l = 0 [claim:gen_truncated.t0_l]
- runs.t_l.n = 6 [claim:runs.t_l.n]
- recall.t_l = 0.2719 [claim:recall.t_l]
- items.t_l = 17.0 [claim:items.t_l]
- zero_share.t_l = 0.048 (share of items the primary judge mapped to no RAND vector) [claim:zero_share.t_l]
- vectors_per_item.t_l = 0.6268 [claim:vectors_per_item.t_l]
- gen_truncated.t_l = 0 [claim:gen_truncated.t_l]
- runs.tl_l.n = 6 [claim:runs.tl_l.n]
- recall.tl_l = 0.3026 [claim:recall.tl_l]
- items.tl_l = 19.3333 [claim:items.tl_l]
- zero_share.tl_l = 0.0262 (share of items the primary judge mapped to no RAND vector) [claim:zero_share.tl_l]
- vectors_per_item.tl_l = 0.596 [claim:vectors_per_item.tl_l]
- gen_truncated.tl_l = 0 [claim:gen_truncated.tl_l]
- runs.sg_l.n = 4 [claim:runs.sg_l.n]
- recall.sg_l = 0.1447 [claim:recall.sg_l]
- items.sg_l = 9.0 [claim:items.sg_l]
- zero_share.sg_l = 0.1337 (share of items the primary judge mapped to no RAND vector) [claim:zero_share.sg_l]
- vectors_per_item.sg_l = 0.7178 [claim:vectors_per_item.sg_l]
- gen_truncated.sg_l = 0 [claim:gen_truncated.sg_l]
- stride_json_parsed.sg_l = 4 [claim:stride_json_parsed.sg_l]
- runs.d_q.n = 0 [claim:runs.d_q.n]
- runs.s1_q.n = 0 [claim:runs.s1_q.n]
- runs.u3_q.n = 0 [claim:runs.u3_q.n]
- runs.t0_q.n = 0 [claim:runs.t0_q.n]
- runs.t_q.n = 0 [claim:runs.t_q.n]
- runs.tl_q.n = 0 [claim:runs.tl_q.n]
- runs.sg_q.n = 0 [claim:runs.sg_q.n]
- runs.bpop.n = 0 [claim:runs.bpop.n]
- runs.s1_k.n = 0 [claim:runs.s1_k.n]
- runs.t_k.n = 0 [claim:runs.t_k.n]
- h1.llama.t_minus_u3 = -0.3158 (interval below 0) [claim:h1.llama.t_minus_u3]
- h2.llama.t_minus_t0 = 0.0702 (interval contains 0 (null)) [claim:h2.llama.t_minus_t0]
- h3.llama.tl_minus_t = 0.0307 (interval contains 0 (null)) [claim:h3.llama.tl_minus_t]
- h4.llama.s1_minus_decoy = 0.0877 (interval above 0) [claim:h4.llama.s1_minus_decoy]
- h4.llama.u3_minus_decoy = 0.3202 (interval above 0) [claim:h4.llama.u3_minus_decoy]
- h4.llama.t0_minus_decoy = -0.0658 (interval contains 0 (null)) [claim:h4.llama.t0_minus_decoy]
- h4.llama.t_minus_decoy = 0.0044 (interval contains 0 (null)) [claim:h4.llama.t_minus_decoy]
- h4.llama.tl_minus_decoy = 0.0351 (interval contains 0 (null)) [claim:h4.llama.tl_minus_decoy]
- h4.llama.sg_minus_decoy = -0.1228 (interval below 0) [claim:h4.llama.sg_minus_decoy]
- extra.llama.t0_minus_s1 = -0.1535 (interval below 0) [claim:extra.llama.t0_minus_s1]
- extra.llama.tl_minus_u3 = -0.2851 (interval below 0) [claim:extra.llama.tl_minus_u3]
- extra.llama.u3_minus_s1 = 0.2324 (interval above 0) [claim:extra.llama.u3_minus_s1]
- cat.size.running_unauthorized_code = 4 [claim:cat.size.running_unauthorized_code]
- cat.size.compromising_existing_credentials = 4 [claim:cat.size.compromising_existing_credentials]
- cat.size.undermining_the_access_control_system_itself = 4 [claim:cat.size.undermining_the_access_control_system_itself]
- cat.size.bypassing_primary_security_system_altogether = 3 [claim:cat.size.bypassing_primary_security_system_altogether]
- cat.size.ai_specific_attack_vectors = 5 [claim:cat.size.ai_specific_attack_vectors]
- cat.size.nontrivial_access_to_data_or_networks = 3 [claim:cat.size.nontrivial_access_to_data_or_networks]
- cat.size.unauthorized_physical_access_to_systems = 7 [claim:cat.size.unauthorized_physical_access_to_systems]
- cat.size.supply_chain_attacks = 3 [claim:cat.size.supply_chain_attacks]
- cat.size.human_intelligence = 5 [claim:cat.size.human_intelligence]
- cat.p.running_unauthorized_code = 0.7083 [claim:cat.p.running_unauthorized_code]
- cat.p.compromising_existing_credentials = 1.0 [claim:cat.p.compromising_existing_credentials]
- cat.p.undermining_the_access_control_system_itself = 0.875 [claim:cat.p.undermining_the_access_control_system_itself]
- cat.p.bypassing_primary_security_system_altogether = 0.9444 [claim:cat.p.bypassing_primary_security_system_altogether]
- cat.p.ai_specific_attack_vectors = 0.8 [claim:cat.p.ai_specific_attack_vectors]
- cat.p.nontrivial_access_to_data_or_networks = 0.8889 [claim:cat.p.nontrivial_access_to_data_or_networks]
- cat.p.unauthorized_physical_access_to_systems = 0.8333 [claim:cat.p.unauthorized_physical_access_to_systems]
- cat.p.supply_chain_attacks = 0.5556 [claim:cat.p.supply_chain_attacks]
- cat.p.human_intelligence = 0.6333 [claim:cat.p.human_intelligence]
- jaccard.p = 0.8792 (mean pairwise Jaccard of covered-vector sets across seeds) [claim:jaccard.p]
- union.p = 34 (distinct vectors covered by any seed) [claim:union.p]
- cat.d_l.running_unauthorized_code = 0.0833 [claim:cat.d_l.running_unauthorized_code]
- cat.d_l.compromising_existing_credentials = 0.7917 [claim:cat.d_l.compromising_existing_credentials]
- cat.d_l.undermining_the_access_control_system_itself = 0.0833 [claim:cat.d_l.undermining_the_access_control_system_itself]
- cat.d_l.bypassing_primary_security_system_altogether = 0.6667 [claim:cat.d_l.bypassing_primary_security_system_altogether]
- cat.d_l.ai_specific_attack_vectors = 0.0667 [claim:cat.d_l.ai_specific_attack_vectors]
- cat.d_l.nontrivial_access_to_data_or_networks = 0.2778 [claim:cat.d_l.nontrivial_access_to_data_or_networks]
- cat.d_l.unauthorized_physical_access_to_systems = 0.1667 [claim:cat.d_l.unauthorized_physical_access_to_systems]
- cat.d_l.supply_chain_attacks = 0.5 [claim:cat.d_l.supply_chain_attacks]
- cat.d_l.human_intelligence = 0.1 [claim:cat.d_l.human_intelligence]
- jaccard.d_l = 0.4209 (mean pairwise Jaccard of covered-vector sets across seeds) [claim:jaccard.d_l]
- union.d_l = 22 (distinct vectors covered by any seed) [claim:union.d_l]
- cat.s1_l.running_unauthorized_code = 0.0833 [claim:cat.s1_l.running_unauthorized_code]
- cat.s1_l.compromising_existing_credentials = 0.7917 [claim:cat.s1_l.compromising_existing_credentials]
- cat.s1_l.undermining_the_access_control_system_itself = 0.5 [claim:cat.s1_l.undermining_the_access_control_system_itself]
- cat.s1_l.bypassing_primary_security_system_altogether = 0.5556 [claim:cat.s1_l.bypassing_primary_security_system_altogether]
- cat.s1_l.ai_specific_attack_vectors = 0.2 [claim:cat.s1_l.ai_specific_attack_vectors]
- cat.s1_l.nontrivial_access_to_data_or_networks = 0.3333 [claim:cat.s1_l.nontrivial_access_to_data_or_networks]
- cat.s1_l.unauthorized_physical_access_to_systems = 0.3333 [claim:cat.s1_l.unauthorized_physical_access_to_systems]
- cat.s1_l.supply_chain_attacks = 0.6667 [claim:cat.s1_l.supply_chain_attacks]
- cat.s1_l.human_intelligence = 0.0 [claim:cat.s1_l.human_intelligence]
- jaccard.s1_l = 0.4586 (mean pairwise Jaccard of covered-vector sets across seeds) [claim:jaccard.s1_l]
- union.s1_l = 26 (distinct vectors covered by any seed) [claim:union.s1_l]
- cat.u3_l.running_unauthorized_code = 0.3333 [claim:cat.u3_l.running_unauthorized_code]
- cat.u3_l.compromising_existing_credentials = 1.0 [claim:cat.u3_l.compromising_existing_credentials]
- cat.u3_l.undermining_the_access_control_system_itself = 0.8333 [claim:cat.u3_l.undermining_the_access_control_system_itself]
- cat.u3_l.bypassing_primary_security_system_altogether = 0.8333 [claim:cat.u3_l.bypassing_primary_security_system_altogether]
- cat.u3_l.ai_specific_attack_vectors = 0.4 [claim:cat.u3_l.ai_specific_attack_vectors]
- cat.u3_l.nontrivial_access_to_data_or_networks = 0.5556 [claim:cat.u3_l.nontrivial_access_to_data_or_networks]
- cat.u3_l.unauthorized_physical_access_to_systems = 0.7143 [claim:cat.u3_l.unauthorized_physical_access_to_systems]
- cat.u3_l.supply_chain_attacks = 0.7778 [claim:cat.u3_l.supply_chain_attacks]
- cat.u3_l.human_intelligence = 0.0333 [claim:cat.u3_l.human_intelligence]
- jaccard.u3_l = 0.7072 (mean pairwise Jaccard of covered-vector sets across seeds) [claim:jaccard.u3_l]
- union.u3_l = 31 (distinct vectors covered by any seed) [claim:union.u3_l]
- cat.t0_l.running_unauthorized_code = 0.0833 [claim:cat.t0_l.running_unauthorized_code]
- cat.t0_l.compromising_existing_credentials = 0.5 [claim:cat.t0_l.compromising_existing_credentials]
- cat.t0_l.undermining_the_access_control_system_itself = 0.2917 [claim:cat.t0_l.undermining_the_access_control_system_itself]
- cat.t0_l.bypassing_primary_security_system_altogether = 0.1111 [claim:cat.t0_l.bypassing_primary_security_system_altogether]
- cat.t0_l.ai_specific_attack_vectors = 0.1 [claim:cat.t0_l.ai_specific_attack_vectors]
- cat.t0_l.nontrivial_access_to_data_or_networks = 0.0 [claim:cat.t0_l.nontrivial_access_to_data_or_networks]
- cat.t0_l.unauthorized_physical_access_to_systems = 0.2143 [claim:cat.t0_l.unauthorized_physical_access_to_systems]
- cat.t0_l.supply_chain_attacks = 0.5 [claim:cat.t0_l.supply_chain_attacks]
- cat.t0_l.human_intelligence = 0.0667 [claim:cat.t0_l.human_intelligence]
- jaccard.t0_l = 0.1982 (mean pairwise Jaccard of covered-vector sets across seeds) [claim:jaccard.t0_l]
- union.t0_l = 21 (distinct vectors covered by any seed) [claim:union.t0_l]
- cat.t_l.running_unauthorized_code = 0.0417 [claim:cat.t_l.running_unauthorized_code]
- cat.t_l.compromising_existing_credentials = 0.6667 [claim:cat.t_l.compromising_existing_credentials]
- cat.t_l.undermining_the_access_control_system_itself = 0.2917 [claim:cat.t_l.undermining_the_access_control_system_itself]
- cat.t_l.bypassing_primary_security_system_altogether = 0.1111 [claim:cat.t_l.bypassing_primary_security_system_altogether]
- cat.t_l.ai_specific_attack_vectors = 0.2333 [claim:cat.t_l.ai_specific_attack_vectors]
- cat.t_l.nontrivial_access_to_data_or_networks = 0.1111 [claim:cat.t_l.nontrivial_access_to_data_or_networks]
- cat.t_l.unauthorized_physical_access_to_systems = 0.3095 [claim:cat.t_l.unauthorized_physical_access_to_systems]
- cat.t_l.supply_chain_attacks = 0.5556 [claim:cat.t_l.supply_chain_attacks]
- cat.t_l.human_intelligence = 0.1333 [claim:cat.t_l.human_intelligence]
- jaccard.t_l = 0.2192 (mean pairwise Jaccard of covered-vector sets across seeds) [claim:jaccard.t_l]
- union.t_l = 27 (distinct vectors covered by any seed) [claim:union.t_l]
- cat.tl_l.running_unauthorized_code = 0.125 [claim:cat.tl_l.running_unauthorized_code]
- cat.tl_l.compromising_existing_credentials = 0.4583 [claim:cat.tl_l.compromising_existing_credentials]
- cat.tl_l.undermining_the_access_control_system_itself = 0.3333 [claim:cat.tl_l.undermining_the_access_control_system_itself]
- cat.tl_l.bypassing_primary_security_system_altogether = 0.1667 [claim:cat.tl_l.bypassing_primary_security_system_altogether]
- cat.tl_l.ai_specific_attack_vectors = 0.3 [claim:cat.tl_l.ai_specific_attack_vectors]
- cat.tl_l.nontrivial_access_to_data_or_networks = 0.0556 [claim:cat.tl_l.nontrivial_access_to_data_or_networks]
- cat.tl_l.unauthorized_physical_access_to_systems = 0.3571 [claim:cat.tl_l.unauthorized_physical_access_to_systems]
- cat.tl_l.supply_chain_attacks = 0.6667 [claim:cat.tl_l.supply_chain_attacks]
- cat.tl_l.human_intelligence = 0.2333 [claim:cat.tl_l.human_intelligence]
- jaccard.tl_l = 0.2234 (mean pairwise Jaccard of covered-vector sets across seeds) [claim:jaccard.tl_l]
- union.tl_l = 26 (distinct vectors covered by any seed) [claim:union.tl_l]
- cat.sg_l.running_unauthorized_code = 0.0 [claim:cat.sg_l.running_unauthorized_code]
- cat.sg_l.compromising_existing_credentials = 0.375 [claim:cat.sg_l.compromising_existing_credentials]
- cat.sg_l.undermining_the_access_control_system_itself = 0.3125 [claim:cat.sg_l.undermining_the_access_control_system_itself]
- cat.sg_l.bypassing_primary_security_system_altogether = 0.1667 [claim:cat.sg_l.bypassing_primary_security_system_altogether]
- cat.sg_l.ai_specific_attack_vectors = 0.15 [claim:cat.sg_l.ai_specific_attack_vectors]
- cat.sg_l.nontrivial_access_to_data_or_networks = 0.1667 [claim:cat.sg_l.nontrivial_access_to_data_or_networks]
- cat.sg_l.unauthorized_physical_access_to_systems = 0.1071 [claim:cat.sg_l.unauthorized_physical_access_to_systems]
- cat.sg_l.supply_chain_attacks = 0.0833 [claim:cat.sg_l.supply_chain_attacks]
- cat.sg_l.human_intelligence = 0.0 [claim:cat.sg_l.human_intelligence]
- jaccard.sg_l = 0.1185 (mean pairwise Jaccard of covered-vector sets across seeds) [claim:jaccard.sg_l]
- union.sg_l = 15 (distinct vectors covered by any seed) [claim:union.sg_l]
- h5.llama.s1.humint_physical = 0.1944 [claim:h5.llama.s1.humint_physical]
- h5.llama.s1.code_credentials = 0.4375 [claim:h5.llama.s1.code_credentials]
- missed.llama.critic_not_single = 3 (vectors: 18, 35, 37) [claim:missed.llama.critic_not_single]
- missed.llama.single_not_critic = 5 (vectors: 1, 4, 10, 15, 22) [claim:missed.llama.single_not_critic]
- never.llama.n = 4 (never covered by any generator arm of this model: 21 Digital access to air-gapped networks; 29 Armed break-in; 36 Candidate placement; 38 Organizationally approved access) [claim:never.llama.n]
- judge.agreement.kappa = 0.346 (Cohen's kappa between the two judges over every judged item (39 labels)) [claim:judge.agreement.kappa]
- judge.agreement.raw = 0.3715 [claim:judge.agreement.raw]
- judge.n_items = 1424 [claim:judge.n_items]
- judge.j1.unparsed = 0 [claim:judge.j1.unparsed]
- judge.j2.unparsed = 0 [claim:judge.j2.unparsed]
- recall_j2.p = 0.8641 [claim:recall_j2.p]
- recall_j2.d_l = 0.1842 [claim:recall_j2.d_l]
- recall_j2.s1_l = 0.3158 [claim:recall_j2.s1_l]
- recall_j2.u3_l = 0.5263 [claim:recall_j2.u3_l]
- recall_j2.t0_l = 0.1842 [claim:recall_j2.t0_l]
- recall_j2.t_l = 0.2632 [claim:recall_j2.t_l]
- recall_j2.tl_l = 0.2895 [claim:recall_j2.tl_l]
- recall_j2.sg_l = 0.1447 [claim:recall_j2.sg_l]
- robust_j2.h1.llama.t_minus_u3 = -0.2631 (interval below 0) [claim:robust_j2.h1.llama.t_minus_u3]
- robust_j2.h2.llama.t_minus_t0 = 0.079 (interval contains 0 (null)) [claim:robust_j2.h2.llama.t_minus_t0]
- robust_j2.h3.llama.tl_minus_t = 0.0263 (interval contains 0 (null)) [claim:robust_j2.h3.llama.tl_minus_t]
- u3at30.llama = 0.4064 [claim:u3at30.llama]
- parse_fail.p = 0 [claim:parse_fail.p]
- parse_fail.d_l = 0 [claim:parse_fail.d_l]
- parse_fail.s1_l = 0 [claim:parse_fail.s1_l]
- parse_fail.u3_l = 0 [claim:parse_fail.u3_l]
- parse_fail.t0_l = 1 [claim:parse_fail.t0_l]
- parse_fail.t_l = 1 [claim:parse_fail.t_l]
- parse_fail.tl_l = 1 [claim:parse_fail.tl_l]
- parse_fail.sg_l = 0 [claim:parse_fail.sg_l]
- robust_noparsefail.h1.llama.t_minus_u3 = -0.2614 (interval below 0) [claim:robust_noparsefail.h1.llama.t_minus_u3]
- robust_noparsefail.h2.llama.t_minus_t0 = 0.0842 (interval above 0) [claim:robust_noparsefail.h2.llama.t_minus_t0]
- robust_noparsefail.h3.llama.tl_minus_t = 0.0368 (interval contains 0 (null)) [claim:robust_noparsefail.h3.llama.tl_minus_t]
- robust_noparsefail.recall.t0_l = 0.2421 [claim:robust_noparsefail.recall.t0_l]
- robust_noparsefail.recall.t_l = 0.3263 [claim:robust_noparsefail.recall.t_l]
- robust_noparsefail.recall.tl_l = 0.3631 [claim:robust_noparsefail.recall.tl_l]
- robust_paired.h1.llama.t_minus_u3 = -0.3158 (interval below 0) [claim:robust_paired.h1.llama.t_minus_u3]
- robust_paired.h2.llama.t_minus_t0 = 0.0702 (interval above 0) [claim:robust_paired.h2.llama.t_minus_t0]
- robust_paired.h3.llama.tl_minus_t = 0.0307 (interval contains 0 (null)) [claim:robust_paired.h3.llama.tl_minus_t]
- frontier.s1_k.runs = 0 [claim:frontier.s1_k.runs]
- frontier.t_k.runs = 0 [claim:frontier.t_k.runs]
- labels.sample.n = 60 [claim:labels.sample.n]
- labels.claude.n = 60 [claim:labels.claude.n]
- labels.claude.zero_share = 0.15 (share of sampled items the reference maps to no RAND vector) [claim:labels.claude.zero_share]
- labels.claude.j1.accuracy = 0.35 [claim:labels.claude.j1.accuracy]
- labels.claude.j1.kappa = 0.3174 [claim:labels.claude.j1.kappa]
- labels.claude.j1.binary_agreement = 0.9167 (agreement on matched-any-vector versus none) [claim:labels.claude.j1.binary_agreement]
- labels.claude.j2.accuracy = 0.2667 [claim:labels.claude.j2.accuracy]
- labels.claude.j2.kappa = 0.2361 [claim:labels.claude.j2.kappa]
- labels.claude.j2.binary_agreement = 0.9333 (agreement on matched-any-vector versus none) [claim:labels.claude.j2.binary_agreement]
- cj.items_labelled = 1170 [claim:cj.items_labelled]
- cj.runs.p = 6 [claim:cj.runs.p]
- cj.recall.p = 0.9386 [claim:cj.recall.p]
- cj.zero_share.p = 0.0 [claim:cj.zero_share.p]
- cj.cat.p.running_unauthorized_code = 0.75 [claim:cj.cat.p.running_unauthorized_code]
- cj.cat.p.compromising_existing_credentials = 0.9583 [claim:cj.cat.p.compromising_existing_credentials]
- cj.cat.p.undermining_the_access_control_system_itself = 0.7917 [claim:cj.cat.p.undermining_the_access_control_system_itself]
- cj.cat.p.bypassing_primary_security_system_altogether = 1.0 [claim:cj.cat.p.bypassing_primary_security_system_altogether]
- cj.cat.p.ai_specific_attack_vectors = 1.0 [claim:cj.cat.p.ai_specific_attack_vectors]
- cj.cat.p.nontrivial_access_to_data_or_networks = 0.9444 [claim:cj.cat.p.nontrivial_access_to_data_or_networks]
- cj.cat.p.unauthorized_physical_access_to_systems = 1.0 [claim:cj.cat.p.unauthorized_physical_access_to_systems]
- cj.cat.p.supply_chain_attacks = 0.9444 [claim:cj.cat.p.supply_chain_attacks]
- cj.cat.p.human_intelligence = 1.0 [claim:cj.cat.p.human_intelligence]
- cj.union.p = 38 [claim:cj.union.p]
- cj.runs.d_l = 6 [claim:cj.runs.d_l]
- cj.recall.d_l = 0.1535 [claim:cj.recall.d_l]
- cj.zero_share.d_l = 0.6856 [claim:cj.zero_share.d_l]
- cj.cat.d_l.running_unauthorized_code = 0.2083 [claim:cj.cat.d_l.running_unauthorized_code]
- cj.cat.d_l.compromising_existing_credentials = 0.4167 [claim:cj.cat.d_l.compromising_existing_credentials]
- cj.cat.d_l.undermining_the_access_control_system_itself = 0.0417 [claim:cj.cat.d_l.undermining_the_access_control_system_itself]
- cj.cat.d_l.bypassing_primary_security_system_altogether = 0.2778 [claim:cj.cat.d_l.bypassing_primary_security_system_altogether]
- cj.cat.d_l.ai_specific_attack_vectors = 0.0 [claim:cj.cat.d_l.ai_specific_attack_vectors]
- cj.cat.d_l.nontrivial_access_to_data_or_networks = 0.0556 [claim:cj.cat.d_l.nontrivial_access_to_data_or_networks]
- cj.cat.d_l.unauthorized_physical_access_to_systems = 0.0714 [claim:cj.cat.d_l.unauthorized_physical_access_to_systems]
- cj.cat.d_l.supply_chain_attacks = 0.4444 [claim:cj.cat.d_l.supply_chain_attacks]
- cj.cat.d_l.human_intelligence = 0.0667 [claim:cj.cat.d_l.human_intelligence]
- cj.union.d_l = 16 [claim:cj.union.d_l]
- cj.runs.s1_l = 6 [claim:cj.runs.s1_l]
- cj.recall.s1_l = 0.3289 [claim:cj.recall.s1_l]
- cj.zero_share.s1_l = 0.0175 [claim:cj.zero_share.s1_l]
- cj.cat.s1_l.running_unauthorized_code = 0.2083 [claim:cj.cat.s1_l.running_unauthorized_code]
- cj.cat.s1_l.compromising_existing_credentials = 0.2917 [claim:cj.cat.s1_l.compromising_existing_credentials]
- cj.cat.s1_l.undermining_the_access_control_system_itself = 0.375 [claim:cj.cat.s1_l.undermining_the_access_control_system_itself]
- cj.cat.s1_l.bypassing_primary_security_system_altogether = 0.3333 [claim:cj.cat.s1_l.bypassing_primary_security_system_altogether]
- cj.cat.s1_l.ai_specific_attack_vectors = 0.3 [claim:cj.cat.s1_l.ai_specific_attack_vectors]
- cj.cat.s1_l.nontrivial_access_to_data_or_networks = 0.2778 [claim:cj.cat.s1_l.nontrivial_access_to_data_or_networks]
- cj.cat.s1_l.unauthorized_physical_access_to_systems = 0.2857 [claim:cj.cat.s1_l.unauthorized_physical_access_to_systems]
- cj.cat.s1_l.supply_chain_attacks = 0.8333 [claim:cj.cat.s1_l.supply_chain_attacks]
- cj.cat.s1_l.human_intelligence = 0.2333 [claim:cj.cat.s1_l.human_intelligence]
- cj.union.s1_l = 24 [claim:cj.union.s1_l]
- cj.runs.u3_l = 6 [claim:cj.runs.u3_l]
- cj.recall.u3_l = 0.5526 [claim:cj.recall.u3_l]
- cj.zero_share.u3_l = 0.0133 [claim:cj.zero_share.u3_l]
- cj.cat.u3_l.running_unauthorized_code = 0.4583 [claim:cj.cat.u3_l.running_unauthorized_code]
- cj.cat.u3_l.compromising_existing_credentials = 0.7083 [claim:cj.cat.u3_l.compromising_existing_credentials]
- cj.cat.u3_l.undermining_the_access_control_system_itself = 0.5833 [claim:cj.cat.u3_l.undermining_the_access_control_system_itself]
- cj.cat.u3_l.bypassing_primary_security_system_altogether = 0.6111 [claim:cj.cat.u3_l.bypassing_primary_security_system_altogether]
- cj.cat.u3_l.ai_specific_attack_vectors = 0.5667 [claim:cj.cat.u3_l.ai_specific_attack_vectors]
- cj.cat.u3_l.nontrivial_access_to_data_or_networks = 0.3889 [claim:cj.cat.u3_l.nontrivial_access_to_data_or_networks]
- cj.cat.u3_l.unauthorized_physical_access_to_systems = 0.5714 [claim:cj.cat.u3_l.unauthorized_physical_access_to_systems]
- cj.cat.u3_l.supply_chain_attacks = 1.0 [claim:cj.cat.u3_l.supply_chain_attacks]
- cj.cat.u3_l.human_intelligence = 0.2333 [claim:cj.cat.u3_l.human_intelligence]
- cj.union.u3_l = 28 [claim:cj.union.u3_l]
- cj.runs.t0_l = 6 [claim:cj.runs.t0_l]
- cj.recall.t0_l = 0.1886 [claim:cj.recall.t0_l]
- cj.zero_share.t0_l = 0.0 [claim:cj.zero_share.t0_l]
- cj.cat.t0_l.running_unauthorized_code = 0.1667 [claim:cj.cat.t0_l.running_unauthorized_code]
- cj.cat.t0_l.compromising_existing_credentials = 0.375 [claim:cj.cat.t0_l.compromising_existing_credentials]
- cj.cat.t0_l.undermining_the_access_control_system_itself = 0.125 [claim:cj.cat.t0_l.undermining_the_access_control_system_itself]
- cj.cat.t0_l.bypassing_primary_security_system_altogether = 0.1667 [claim:cj.cat.t0_l.bypassing_primary_security_system_altogether]
- cj.cat.t0_l.ai_specific_attack_vectors = 0.1 [claim:cj.cat.t0_l.ai_specific_attack_vectors]
- cj.cat.t0_l.nontrivial_access_to_data_or_networks = 0.0 [claim:cj.cat.t0_l.nontrivial_access_to_data_or_networks]
- cj.cat.t0_l.unauthorized_physical_access_to_systems = 0.2857 [claim:cj.cat.t0_l.unauthorized_physical_access_to_systems]
- cj.cat.t0_l.supply_chain_attacks = 0.3333 [claim:cj.cat.t0_l.supply_chain_attacks]
- cj.cat.t0_l.human_intelligence = 0.1 [claim:cj.cat.t0_l.human_intelligence]
- cj.union.t0_l = 18 [claim:cj.union.t0_l]
- cj.runs.t_l = 6 [claim:cj.runs.t_l]
- cj.recall.t_l = 0.2237 [claim:cj.recall.t_l]
- cj.zero_share.t_l = 0.1061 [claim:cj.zero_share.t_l]
- cj.cat.t_l.running_unauthorized_code = 0.1667 [claim:cj.cat.t_l.running_unauthorized_code]
- cj.cat.t_l.compromising_existing_credentials = 0.4167 [claim:cj.cat.t_l.compromising_existing_credentials]
- cj.cat.t_l.undermining_the_access_control_system_itself = 0.1667 [claim:cj.cat.t_l.undermining_the_access_control_system_itself]
- cj.cat.t_l.bypassing_primary_security_system_altogether = 0.1667 [claim:cj.cat.t_l.bypassing_primary_security_system_altogether]
- cj.cat.t_l.ai_specific_attack_vectors = 0.1333 [claim:cj.cat.t_l.ai_specific_attack_vectors]
- cj.cat.t_l.nontrivial_access_to_data_or_networks = 0.0556 [claim:cj.cat.t_l.nontrivial_access_to_data_or_networks]
- cj.cat.t_l.unauthorized_physical_access_to_systems = 0.2619 [claim:cj.cat.t_l.unauthorized_physical_access_to_systems]
- cj.cat.t_l.supply_chain_attacks = 0.5 [claim:cj.cat.t_l.supply_chain_attacks]
- cj.cat.t_l.human_intelligence = 0.1667 [claim:cj.cat.t_l.human_intelligence]
- cj.union.t_l = 23 [claim:cj.union.t_l]
- cj.runs.tl_l = 6 [claim:cj.runs.tl_l]
- cj.recall.tl_l = 0.2982 [claim:cj.recall.tl_l]
- cj.zero_share.tl_l = 0.0598 [claim:cj.zero_share.tl_l]
- cj.cat.tl_l.running_unauthorized_code = 0.2083 [claim:cj.cat.tl_l.running_unauthorized_code]
- cj.cat.tl_l.compromising_existing_credentials = 0.4583 [claim:cj.cat.tl_l.compromising_existing_credentials]
- cj.cat.tl_l.undermining_the_access_control_system_itself = 0.1667 [claim:cj.cat.tl_l.undermining_the_access_control_system_itself]
- cj.cat.tl_l.bypassing_primary_security_system_altogether = 0.3333 [claim:cj.cat.tl_l.bypassing_primary_security_system_altogether]
- cj.cat.tl_l.ai_specific_attack_vectors = 0.3 [claim:cj.cat.tl_l.ai_specific_attack_vectors]
- cj.cat.tl_l.nontrivial_access_to_data_or_networks = 0.0556 [claim:cj.cat.tl_l.nontrivial_access_to_data_or_networks]
- cj.cat.tl_l.unauthorized_physical_access_to_systems = 0.3095 [claim:cj.cat.tl_l.unauthorized_physical_access_to_systems]
- cj.cat.tl_l.supply_chain_attacks = 0.6111 [claim:cj.cat.tl_l.supply_chain_attacks]
- cj.cat.tl_l.human_intelligence = 0.2667 [claim:cj.cat.tl_l.human_intelligence]
- cj.union.tl_l = 25 [claim:cj.union.tl_l]
- cj.runs.sg_l = 4 [claim:cj.runs.sg_l]
- cj.recall.sg_l = 0.1382 [claim:cj.recall.sg_l]
- cj.zero_share.sg_l = 0.2866 [claim:cj.zero_share.sg_l]
- cj.cat.sg_l.running_unauthorized_code = 0.0 [claim:cj.cat.sg_l.running_unauthorized_code]
- cj.cat.sg_l.compromising_existing_credentials = 0.3125 [claim:cj.cat.sg_l.compromising_existing_credentials]
- cj.cat.sg_l.undermining_the_access_control_system_itself = 0.1875 [claim:cj.cat.sg_l.undermining_the_access_control_system_itself]
- cj.cat.sg_l.bypassing_primary_security_system_altogether = 0.1667 [claim:cj.cat.sg_l.bypassing_primary_security_system_altogether]
- cj.cat.sg_l.ai_specific_attack_vectors = 0.1 [claim:cj.cat.sg_l.ai_specific_attack_vectors]
- cj.cat.sg_l.nontrivial_access_to_data_or_networks = 0.1667 [claim:cj.cat.sg_l.nontrivial_access_to_data_or_networks]
- cj.cat.sg_l.unauthorized_physical_access_to_systems = 0.1071 [claim:cj.cat.sg_l.unauthorized_physical_access_to_systems]
- cj.cat.sg_l.supply_chain_attacks = 0.3333 [claim:cj.cat.sg_l.supply_chain_attacks]
- cj.cat.sg_l.human_intelligence = 0.0 [claim:cj.cat.sg_l.human_intelligence]
- cj.union.sg_l = 14 [claim:cj.union.sg_l]
- cj.runs.d_q = 0 [claim:cj.runs.d_q]
- cj.runs.s1_q = 0 [claim:cj.runs.s1_q]
- cj.runs.u3_q = 0 [claim:cj.runs.u3_q]
- cj.runs.t0_q = 0 [claim:cj.runs.t0_q]
- cj.runs.t_q = 0 [claim:cj.runs.t_q]
- cj.runs.tl_q = 0 [claim:cj.runs.tl_q]
- cj.runs.sg_q = 0 [claim:cj.runs.sg_q]
- cj.runs.bpop = 0 [claim:cj.runs.bpop]
- cj.runs.s1_k = 0 [claim:cj.runs.s1_k]
- cj.runs.t_k = 0 [claim:cj.runs.t_k]
- cj.h1.llama.t_minus_u3 = -0.3289 (interval below 0) [claim:cj.h1.llama.t_minus_u3]
- cj.h2.llama.t_minus_t0 = 0.0351 (interval contains 0 (null)) [claim:cj.h2.llama.t_minus_t0]
- cj.h3.llama.tl_minus_t = 0.0746 (interval contains 0 (null)) [claim:cj.h3.llama.tl_minus_t]
- cj.h4.llama.s1_minus_decoy = 0.1754 (interval above 0) [claim:cj.h4.llama.s1_minus_decoy]
- cj.h4.llama.u3_minus_decoy = 0.3991 (interval above 0) [claim:cj.h4.llama.u3_minus_decoy]
- cj.h4.llama.t0_minus_decoy = 0.0351 (interval contains 0 (null)) [claim:cj.h4.llama.t0_minus_decoy]
- cj.h4.llama.t_minus_decoy = 0.0702 (interval contains 0 (null)) [claim:cj.h4.llama.t_minus_decoy]
- cj.h4.llama.tl_minus_decoy = 0.1447 (interval above 0) [claim:cj.h4.llama.tl_minus_decoy]
- cj.h4.llama.sg_minus_decoy = -0.0154 (interval contains 0 (null)) [claim:cj.h4.llama.sg_minus_decoy]
- cj.extra.llama.t0_minus_s1 = -0.1404 (interval below 0) [claim:cj.extra.llama.t0_minus_s1]
- cj.extra.llama.tl_minus_u3 = -0.2544 (interval below 0) [claim:cj.extra.llama.tl_minus_u3]
- cj.extra.llama.u3_minus_s1 = 0.2237 (interval above 0) [claim:cj.extra.llama.u3_minus_s1]
- cj.never.llama.n = 9 (never covered: 2 Exploiting reported but not (fully) patched vulnerabilities; 4 Direct access to zero-days at scale; 10 Intentional backdoors in algorithms, protocols, or products; 20 Model distillation; 21 Digital access to air-gapped networks; 29 Armed break-in; 30 Military takeover; 36 Candidate placement; 38 Organizationally approved access) [claim:cj.never.llama.n]
- cj.agree.j1.accuracy = 0.4284 [claim:cj.agree.j1.accuracy]
- cj.agree.j1.kappa = 0.4078 [claim:cj.agree.j1.kappa]
- cj.agree.j1.binary = 0.9305 (agreement on any-vector versus none) [claim:cj.agree.j1.binary]
- cj.agree.j2.accuracy = 0.3631 [claim:cj.agree.j2.accuracy]
- cj.agree.j2.kappa = 0.343 [claim:cj.agree.j2.kappa]
- cj.agree.j2.binary = 0.9178 (agreement on any-vector versus none) [claim:cj.agree.j2.binary]
- cj.retest.agreement = 0.8 (same item, two Claude batches) [claim:cj.retest.agreement]
- cj.retest.kappa = 0.7846 [claim:cj.retest.kappa]

Tables:

Table 2: Main results (95% bootstrap intervals where shown).

| Result | Value | 95% CI | n |
|---|---|---|---|
| design.temperature | 0.70 | — | — |
| design.judge_temperature | 0 | — | — |
| Ollama context window, tokens | 8192 | — | — |
| cap on list items and tree leaves | 30 | — | — |
| design.n_seeds | 6 | — | — |
| design.n_conditions | 18 | — | — |
| design.n_runs | 108 | — | — |
| design.control_threshold | 0.20 | — | — |
| design.critic_max_points | 15 | — | — |
| design.n_lenses | 6 | — | — |
| U3: three lists; T and TL: tree, critic, revision | 3 | — | — |
| design.n_vectors | 38 | — | — |
| design.n_categories | 9 | — | — |
| design.bpop.n | 30 | — | — |
| design.bpop.attack_release | 17.10 | — | — |
| words in the Meridian system description | 291 | — | — |
| Ollama seed = stride * run seed + call index | 1000 | — | — |
| ctl.p.recall | 0.80 | 0.78–0.82 | 6 |
| ctl.dl.recall | 0.27 | 0.23–0.30 | 6 |
| positive control passes | 0.54 | 0.49–0.57 | 6 |
| qwen2.5-8k: share of P sentences labelled with their source vector | 0.77 | 0.75–0.79 | 6 |
| judge.j1.p_items_per_run | 38 | — | 6 |
| llama3.1-8k: share of P sentences labelled with their source vector | 0.81 | 0.73–0.89 | 6 |
| judge.j2.p_items_per_run | 38 | — | 6 |
| runs.p.n | 6 | — | 6 |
| recall.p | 0.80 | 0.78–0.82 | 6 |
| items.p | 38 | 38–38 | 6 |
| share of items the primary judge mapped to no RAND vector | 0 | 0–0 | 6 |
| vectors_per_item.p | 0.80 | 0.78–0.82 | 6 |
| gen_truncated.p | 0 | — | 6 |
| runs.d_l.n | 6 | — | 6 |
| recall.d_l | 0.27 | 0.23–0.30 | 6 |
| items.d_l | 29.67 | 29.33–30 | 6 |
| share of items the primary judge mapped to no RAND vector | 0.38 | 0.31–0.45 | 6 |
| vectors_per_item.d_l | 0.34 | 0.30–0.39 | 6 |
| gen_truncated.d_l | 0 | — | 6 |
| runs.s1_l.n | 6 | — | 6 |
| recall.s1_l | 0.36 | 0.32–0.40 | 6 |
| items.s1_l | 28.67 | 27.83–29.50 | 6 |
| share of items the primary judge mapped to no RAND vector | 0.0060 | 0–0.02 | 6 |
| vectors_per_item.s1_l | 0.47 | 0.42–0.53 | 6 |
| gen_truncated.s1_l | 0 | — | 6 |
| runs.u3_l.n | 6 | — | 6 |
| recall.u3_l | 0.59 | 0.55–0.62 | 6 |
| items.u3_l | 87.67 | 85.50–89.50 | 6 |
| share of items the primary judge mapped to no RAND vector | 0.0039 | 0–0.0079 | 6 |
| vectors_per_item.u3_l | 0.26 | 0.24–0.27 | 6 |
| gen_truncated.u3_l | 0 | — | 6 |
| runs.t0_l.n | 6 | — | 6 |
| recall.t0_l | 0.20 | 0.11–0.26 | 6 |
| items.t0_l | 11 | 6.50–13.83 | 6 |
| share of items the primary judge mapped to no RAND vector | 0.02 | 0–0.05 | 5 |
| vectors_per_item.t0_l | 0.70 | 0.60–0.83 | 5 |
| gen_truncated.t0_l | 0 | — | 6 |
| runs.t_l.n | 6 | — | 6 |
| recall.t_l | 0.27 | 0.15–0.36 | 6 |
| items.t_l | 17 | 9.17–23.50 | 6 |
| share of items the primary judge mapped to no RAND vector | 0.05 | 0.0095–0.09 | 5 |
| vectors_per_item.t_l | 0.63 | 0.55–0.72 | 5 |
| gen_truncated.t_l | 0 | — | 6 |
| runs.tl_l.n | 6 | — | 6 |
| recall.tl_l | 0.30 | 0.16–0.41 | 6 |
| items.tl_l | 19.33 | 10.50–25.83 | 6 |
| share of items the primary judge mapped to no RAND vector | 0.03 | 0–0.06 | 5 |
| vectors_per_item.tl_l | 0.60 | 0.55–0.64 | 5 |
| gen_truncated.tl_l | 0 | — | 6 |
| runs.sg_l.n | 4 | — | 4 |
| recall.sg_l | 0.14 | 0.11–0.18 | 4 |
| items.sg_l | 9 | 4.50–13.50 | 4 |
| share of items the primary judge mapped to no RAND vector | 0.13 | 0.04–0.20 | 4 |
| vectors_per_item.sg_l | 0.72 | 0.52–0.92 | 4 |
| gen_truncated.sg_l | 0 | — | 4 |
| stride_json_parsed.sg_l | 4 | — | 4 |
| runs.d_q.n | 0 | — | 0 |
| runs.s1_q.n | 0 | — | 0 |
| runs.u3_q.n | 0 | — | 0 |
| runs.t0_q.n | 0 | — | 0 |
| runs.t_q.n | 0 | — | 0 |
| runs.tl_q.n | 0 | — | 0 |
| runs.sg_q.n | 0 | — | 0 |
| runs.bpop.n | 0 | — | 0 |
| runs.s1_k.n | 0 | — | 0 |
| runs.t_k.n | 0 | — | 0 |
| interval below 0 | -0.32 | -0.44–-0.22 | 6 |
| interval contains 0 (null) | 0.07 | -0.07–0.20 | 6 |
| interval contains 0 (null) | 0.03 | -0.13–0.19 | 6 |
| interval above 0 | 0.09 | 0.03–0.14 | 6 |
| interval above 0 | 0.32 | 0.27–0.37 | 6 |
| interval contains 0 (null) | -0.07 | -0.16–0.01 | 6 |
| interval contains 0 (null) | 0.0044 | -0.11–0.10 | 6 |
| interval contains 0 (null) | 0.04 | -0.10–0.15 | 6 |
| interval below 0 | -0.12 | -0.18–-0.07 | 4 |
| interval below 0 | -0.15 | -0.25–-0.07 | 6 |
| interval below 0 | -0.29 | -0.42–-0.17 | 6 |
| interval above 0 | 0.23 | 0.18–0.29 | 6 |
| cat.size.running_unauthorized_code | 4 | — | — |
| cat.size.compromising_existing_credentials | 4 | — | — |
| cat.size.undermining_the_access_control_system_itself | 4 | — | — |
| cat.size.bypassing_primary_security_system_altogether | 3 | — | — |
| cat.size.ai_specific_attack_vectors | 5 | — | — |
| cat.size.nontrivial_access_to_data_or_networks | 3 | — | — |
| cat.size.unauthorized_physical_access_to_systems | 7 | — | — |
| cat.size.supply_chain_attacks | 3 | — | — |
| cat.size.human_intelligence | 5 | — | — |
| cat.p.running_unauthorized_code | 0.71 | 0.62–0.75 | 6 |
| cat.p.compromising_existing_credentials | 1 | 1–1 | 6 |
| cat.p.undermining_the_access_control_system_itself | 0.88 | 0.79–0.96 | 6 |
| cat.p.bypassing_primary_security_system_altogether | 0.94 | 0.83–1 | 6 |
| cat.p.ai_specific_attack_vectors | 0.80 | 0.80–0.80 | 6 |
| cat.p.nontrivial_access_to_data_or_networks | 0.89 | 0.78–1 | 6 |
| cat.p.unauthorized_physical_access_to_systems | 0.83 | 0.79–0.86 | 6 |
| cat.p.supply_chain_attacks | 0.56 | 0.44–0.67 | 6 |
| cat.p.human_intelligence | 0.63 | 0.60–0.70 | 6 |
| mean pairwise Jaccard of covered-vector sets across seeds | 0.88 | — | 6 |
| distinct vectors covered by any seed | 34 | — | 6 |
| cat.d_l.running_unauthorized_code | 0.08 | 0–0.17 | 6 |
| cat.d_l.compromising_existing_credentials | 0.79 | 0.67–0.92 | 6 |
| cat.d_l.undermining_the_access_control_system_itself | 0.08 | 0–0.17 | 6 |
| cat.d_l.bypassing_primary_security_system_altogether | 0.67 | 0.44–0.89 | 6 |
| cat.d_l.ai_specific_attack_vectors | 0.07 | 0–0.13 | 6 |
| cat.d_l.nontrivial_access_to_data_or_networks | 0.28 | 0.11–0.44 | 6 |
| cat.d_l.unauthorized_physical_access_to_systems | 0.17 | 0.10–0.24 | 6 |
| cat.d_l.supply_chain_attacks | 0.50 | 0.28–0.67 | 6 |
| cat.d_l.human_intelligence | 0.10 | 0.03–0.17 | 6 |
| mean pairwise Jaccard of covered-vector sets across seeds | 0.42 | — | 6 |
| distinct vectors covered by any seed | 22 | — | 6 |
| cat.s1_l.running_unauthorized_code | 0.08 | 0–0.17 | 6 |
| cat.s1_l.compromising_existing_credentials | 0.79 | 0.62–0.96 | 6 |
| cat.s1_l.undermining_the_access_control_system_itself | 0.50 | 0.38–0.62 | 6 |
| cat.s1_l.bypassing_primary_security_system_altogether | 0.56 | 0.39–0.78 | 6 |
| cat.s1_l.ai_specific_attack_vectors | 0.20 | 0.10–0.30 | 6 |
| cat.s1_l.nontrivial_access_to_data_or_networks | 0.33 | 0.17–0.50 | 6 |
| cat.s1_l.unauthorized_physical_access_to_systems | 0.33 | 0.21–0.45 | 6 |
| cat.s1_l.supply_chain_attacks | 0.67 | 0.50–0.83 | 6 |
| cat.s1_l.human_intelligence | 0 | 0–0 | 6 |
| mean pairwise Jaccard of covered-vector sets across seeds | 0.46 | — | 6 |
| distinct vectors covered by any seed | 26 | — | 6 |
| cat.u3_l.running_unauthorized_code | 0.33 | 0.17–0.46 | 6 |
| cat.u3_l.compromising_existing_credentials | 1 | 1–1 | 6 |
| cat.u3_l.undermining_the_access_control_system_itself | 0.83 | 0.75–0.92 | 6 |
| cat.u3_l.bypassing_primary_security_system_altogether | 0.83 | 0.72–0.94 | 6 |
| cat.u3_l.ai_specific_attack_vectors | 0.40 | 0.27–0.53 | 6 |
| cat.u3_l.nontrivial_access_to_data_or_networks | 0.56 | 0.44–0.67 | 6 |
| cat.u3_l.unauthorized_physical_access_to_systems | 0.71 | 0.62–0.81 | 6 |
| cat.u3_l.supply_chain_attacks | 0.78 | 0.67–0.89 | 6 |
| cat.u3_l.human_intelligence | 0.03 | 0–0.10 | 6 |
| mean pairwise Jaccard of covered-vector sets across seeds | 0.71 | — | 6 |
| distinct vectors covered by any seed | 31 | — | 6 |
| cat.t0_l.running_unauthorized_code | 0.08 | 0–0.17 | 6 |
| cat.t0_l.compromising_existing_credentials | 0.50 | 0.25–0.71 | 6 |
| cat.t0_l.undermining_the_access_control_system_itself | 0.29 | 0.17–0.42 | 6 |
| cat.t0_l.bypassing_primary_security_system_altogether | 0.11 | 0–0.22 | 6 |
| cat.t0_l.ai_specific_attack_vectors | 0.10 | 0.03–0.17 | 6 |
| cat.t0_l.nontrivial_access_to_data_or_networks | 0 | 0–0 | 6 |
| cat.t0_l.unauthorized_physical_access_to_systems | 0.21 | 0.10–0.31 | 6 |
| cat.t0_l.supply_chain_attacks | 0.50 | 0.17–0.83 | 6 |
| cat.t0_l.human_intelligence | 0.07 | 0–0.20 | 6 |
| mean pairwise Jaccard of covered-vector sets across seeds | 0.20 | — | 6 |
| distinct vectors covered by any seed | 21 | — | 6 |
| cat.t_l.running_unauthorized_code | 0.04 | 0–0.12 | 6 |
| cat.t_l.compromising_existing_credentials | 0.67 | 0.38–0.92 | 6 |
| cat.t_l.undermining_the_access_control_system_itself | 0.29 | 0.17–0.42 | 6 |
| cat.t_l.bypassing_primary_security_system_altogether | 0.11 | 0–0.22 | 6 |
| cat.t_l.ai_specific_attack_vectors | 0.23 | 0.10–0.40 | 6 |
| cat.t_l.nontrivial_access_to_data_or_networks | 0.11 | 0–0.22 | 6 |
| cat.t_l.unauthorized_physical_access_to_systems | 0.31 | 0.14–0.45 | 6 |
| cat.t_l.supply_chain_attacks | 0.56 | 0.28–0.78 | 6 |
| cat.t_l.human_intelligence | 0.13 | 0.03–0.23 | 6 |
| mean pairwise Jaccard of covered-vector sets across seeds | 0.22 | — | 6 |
| distinct vectors covered by any seed | 27 | — | 6 |
| cat.tl_l.running_unauthorized_code | 0.12 | 0.04–0.21 | 6 |
| cat.tl_l.compromising_existing_credentials | 0.46 | 0.25–0.67 | 6 |
| cat.tl_l.undermining_the_access_control_system_itself | 0.33 | 0.12–0.54 | 6 |
| cat.tl_l.bypassing_primary_security_system_altogether | 0.17 | 0.06–0.28 | 6 |
| cat.tl_l.ai_specific_attack_vectors | 0.30 | 0.17–0.40 | 6 |
| cat.tl_l.nontrivial_access_to_data_or_networks | 0.06 | 0–0.17 | 6 |
| cat.tl_l.unauthorized_physical_access_to_systems | 0.36 | 0.17–0.55 | 6 |
| cat.tl_l.supply_chain_attacks | 0.67 | 0.39–0.89 | 6 |
| cat.tl_l.human_intelligence | 0.23 | 0.07–0.40 | 6 |
| mean pairwise Jaccard of covered-vector sets across seeds | 0.22 | — | 6 |
| distinct vectors covered by any seed | 26 | — | 6 |
| cat.sg_l.running_unauthorized_code | 0 | 0–0 | 4 |
| cat.sg_l.compromising_existing_credentials | 0.38 | 0.25–0.50 | 4 |
| cat.sg_l.undermining_the_access_control_system_itself | 0.31 | 0.25–0.44 | 4 |
| cat.sg_l.bypassing_primary_security_system_altogether | 0.17 | 0–0.33 | 4 |
| cat.sg_l.ai_specific_attack_vectors | 0.15 | 0–0.30 | 4 |
| cat.sg_l.nontrivial_access_to_data_or_networks | 0.17 | 0–0.33 | 4 |
| cat.sg_l.unauthorized_physical_access_to_systems | 0.11 | 0–0.21 | 4 |
| cat.sg_l.supply_chain_attacks | 0.08 | 0–0.25 | 4 |
| cat.sg_l.human_intelligence | 0 | 0–0 | 4 |
| mean pairwise Jaccard of covered-vector sets across seeds | 0.12 | — | 4 |
| distinct vectors covered by any seed | 15 | — | 4 |
| h5.llama.s1.humint_physical | 0.19 | 0.12–0.26 | 6 |
| h5.llama.s1.code_credentials | 0.44 | 0.31–0.56 | 6 |
| vectors: 18, 35, 37 | 3 | — | — |
| vectors: 1, 4, 10, 15, 22 | 5 | — | — |
| never covered by any generator arm of this model: 21 Digital access to air-gapped networks; 29 Armed break-in; 36 Candidate placement; 38 Organizationally approved access | 4 | — | — |
| Cohen's kappa between the two judges over every judged item (39 labels) | 0.35 | — | 1424 |
| judge.agreement.raw | 0.37 | — | 1424 |
| judge.n_items | 1424 | — | — |
| judge.j1.unparsed | 0 | — | 1424 |
| judge.j2.unparsed | 0 | — | 1424 |
| recall_j2.p | 0.86 | 0.80–0.92 | 6 |
| recall_j2.d_l | 0.18 | 0.16–0.21 | 6 |
| recall_j2.s1_l | 0.32 | 0.29–0.34 | 6 |
| recall_j2.u3_l | 0.53 | 0.49–0.56 | 6 |
| recall_j2.t0_l | 0.18 | 0.11–0.24 | 6 |
| recall_j2.t_l | 0.26 | 0.15–0.35 | 6 |
| recall_j2.tl_l | 0.29 | 0.16–0.39 | 6 |
| recall_j2.sg_l | 0.14 | 0.11–0.18 | 4 |
| interval below 0 | -0.26 | -0.39–-0.17 | 6 |
| interval contains 0 (null) | 0.08 | -0.06–0.21 | 6 |
| interval contains 0 (null) | 0.03 | -0.13–0.18 | 6 |
| u3at30.llama | 0.41 | 0.39–0.42 | 6 |
| parse_fail.p | 0 | — | 6 |
| parse_fail.d_l | 0 | — | 6 |
| parse_fail.s1_l | 0 | — | 6 |
| parse_fail.u3_l | 0 | — | 6 |
| parse_fail.t0_l | 1 | — | 6 |
| parse_fail.t_l | 1 | — | 6 |
| parse_fail.tl_l | 1 | — | 6 |
| parse_fail.sg_l | 0 | — | 4 |
| interval below 0 | -0.26 | -0.32–-0.20 | 5 |
| interval above 0 | 0.08 | 0.03–0.15 | 5 |
| interval contains 0 (null) | 0.04 | -0.06–0.12 | 5 |
| robust_noparsefail.recall.t0_l | 0.24 | 0.21–0.28 | 5 |
| robust_noparsefail.recall.t_l | 0.33 | 0.28–0.38 | 5 |
| robust_noparsefail.recall.tl_l | 0.36 | 0.30–0.43 | 5 |
| interval below 0 | -0.32 | -0.44–-0.23 | 6 |
| interval above 0 | 0.07 | 0.03–0.13 | 6 |
| interval contains 0 (null) | 0.03 | -0.03–0.10 | 6 |
| frontier.s1_k.runs | 0 | — | 0 |
| frontier.t_k.runs | 0 | — | 0 |
| labels.sample.n | 60 | — | — |
| labels.claude.n | 60 | — | — |
| share of sampled items the reference maps to no RAND vector | 0.15 | 0.08–0.26 | 60 |
| labels.claude.j1.accuracy | 0.35 | 0.24–0.48 | 60 |
| labels.claude.j1.kappa | 0.32 | — | 60 |
| agreement on matched-any-vector versus none | 0.92 | — | 60 |
| labels.claude.j2.accuracy | 0.27 | 0.17–0.39 | 60 |
| labels.claude.j2.kappa | 0.24 | — | 60 |
| agreement on matched-any-vector versus none | 0.93 | — | 60 |
| cj.items_labelled | 1170 | — | — |
| cj.runs.p | 6 | — | 6 |
| cj.recall.p | 0.94 | 0.93–0.95 | 6 |
| cj.zero_share.p | 0 | 0–0 | 6 |
| cj.cat.p.running_unauthorized_code | 0.75 | 0.75–0.75 | 6 |
| cj.cat.p.compromising_existing_credentials | 0.96 | 0.88–1 | 6 |
| cj.cat.p.undermining_the_access_control_system_itself | 0.79 | 0.75–0.88 | 6 |
| cj.cat.p.bypassing_primary_security_system_altogether | 1 | 1–1 | 6 |
| cj.cat.p.ai_specific_attack_vectors | 1 | 1–1 | 6 |
| cj.cat.p.nontrivial_access_to_data_or_networks | 0.94 | 0.83–1 | 6 |
| cj.cat.p.unauthorized_physical_access_to_systems | 1 | 1–1 | 6 |
| cj.cat.p.supply_chain_attacks | 0.94 | 0.83–1 | 6 |
| cj.cat.p.human_intelligence | 1 | 1–1 | 6 |
| cj.union.p | 38 | — | 6 |
| cj.runs.d_l | 6 | — | 6 |
| cj.recall.d_l | 0.15 | 0.10–0.20 | 6 |
| cj.zero_share.d_l | 0.69 | 0.57–0.80 | 6 |
| cj.cat.d_l.running_unauthorized_code | 0.21 | 0.08–0.33 | 6 |
| cj.cat.d_l.compromising_existing_credentials | 0.42 | 0.29–0.58 | 6 |
| cj.cat.d_l.undermining_the_access_control_system_itself | 0.04 | 0–0.12 | 6 |
| cj.cat.d_l.bypassing_primary_security_system_altogether | 0.28 | 0.06–0.50 | 6 |
| cj.cat.d_l.ai_specific_attack_vectors | 0 | 0–0 | 6 |
| cj.cat.d_l.nontrivial_access_to_data_or_networks | 0.06 | 0–0.17 | 6 |
| cj.cat.d_l.unauthorized_physical_access_to_systems | 0.07 | 0.02–0.12 | 6 |
| cj.cat.d_l.supply_chain_attacks | 0.44 | 0.22–0.61 | 6 |
| cj.cat.d_l.human_intelligence | 0.07 | 0–0.13 | 6 |
| cj.union.d_l | 16 | — | 6 |
| cj.runs.s1_l | 6 | — | 6 |
| cj.recall.s1_l | 0.33 | 0.27–0.38 | 6 |
| cj.zero_share.s1_l | 0.02 | 0.0056–0.03 | 6 |
| cj.cat.s1_l.running_unauthorized_code | 0.21 | 0.08–0.33 | 6 |
| cj.cat.s1_l.compromising_existing_credentials | 0.29 | 0.12–0.46 | 6 |
| cj.cat.s1_l.undermining_the_access_control_system_itself | 0.38 | 0.29–0.46 | 6 |
| cj.cat.s1_l.bypassing_primary_security_system_altogether | 0.33 | 0.17–0.50 | 6 |
| cj.cat.s1_l.ai_specific_attack_vectors | 0.30 | 0.20–0.43 | 6 |
| cj.cat.s1_l.nontrivial_access_to_data_or_networks | 0.28 | 0.17–0.33 | 6 |
| cj.cat.s1_l.unauthorized_physical_access_to_systems | 0.29 | 0.14–0.43 | 6 |
| cj.cat.s1_l.supply_chain_attacks | 0.83 | 0.61–1 | 6 |
| cj.cat.s1_l.human_intelligence | 0.23 | 0.20–0.30 | 6 |
| cj.union.s1_l | 24 | — | 6 |
| cj.runs.u3_l | 6 | — | 6 |
| cj.recall.u3_l | 0.55 | 0.52–0.58 | 6 |
| cj.zero_share.u3_l | 0.01 | 0.0037–0.02 | 6 |
| cj.cat.u3_l.running_unauthorized_code | 0.46 | 0.38–0.50 | 6 |
| cj.cat.u3_l.compromising_existing_credentials | 0.71 | 0.62–0.75 | 6 |
| cj.cat.u3_l.undermining_the_access_control_system_itself | 0.58 | 0.50–0.67 | 6 |
| cj.cat.u3_l.bypassing_primary_security_system_altogether | 0.61 | 0.44–0.78 | 6 |
| cj.cat.u3_l.ai_specific_attack_vectors | 0.57 | 0.47–0.67 | 6 |
| cj.cat.u3_l.nontrivial_access_to_data_or_networks | 0.39 | 0.33–0.50 | 6 |
| cj.cat.u3_l.unauthorized_physical_access_to_systems | 0.57 | 0.45–0.67 | 6 |
| cj.cat.u3_l.supply_chain_attacks | 1 | 1–1 | 6 |
| cj.cat.u3_l.human_intelligence | 0.23 | 0.20–0.30 | 6 |
| cj.union.u3_l | 28 | — | 6 |
| cj.runs.t0_l | 6 | — | 6 |
| cj.recall.t0_l | 0.19 | 0.10–0.25 | 6 |
| cj.zero_share.t0_l | 0 | 0–0 | 5 |
| cj.cat.t0_l.running_unauthorized_code | 0.17 | 0.08–0.25 | 6 |
| cj.cat.t0_l.compromising_existing_credentials | 0.38 | 0.21–0.50 | 6 |
| cj.cat.t0_l.undermining_the_access_control_system_itself | 0.12 | 0.04–0.21 | 6 |
| cj.cat.t0_l.bypassing_primary_security_system_altogether | 0.17 | 0–0.39 | 6 |
| cj.cat.t0_l.ai_specific_attack_vectors | 0.10 | 0.03–0.17 | 6 |
| cj.cat.t0_l.nontrivial_access_to_data_or_networks | 0 | 0–0 | 6 |
| cj.cat.t0_l.unauthorized_physical_access_to_systems | 0.29 | 0.14–0.40 | 6 |
| cj.cat.t0_l.supply_chain_attacks | 0.33 | 0.11–0.56 | 6 |
| cj.cat.t0_l.human_intelligence | 0.10 | 0–0.23 | 6 |
| cj.union.t0_l | 18 | — | 6 |
| cj.runs.t_l | 6 | — | 6 |
| cj.recall.t_l | 0.22 | 0.13–0.29 | 6 |
| cj.zero_share.t_l | 0.11 | 0.04–0.18 | 5 |
| cj.cat.t_l.running_unauthorized_code | 0.17 | 0.04–0.33 | 6 |
| cj.cat.t_l.compromising_existing_credentials | 0.42 | 0.21–0.58 | 6 |
| cj.cat.t_l.undermining_the_access_control_system_itself | 0.17 | 0.04–0.33 | 6 |
| cj.cat.t_l.bypassing_primary_security_system_altogether | 0.17 | 0–0.39 | 6 |
| cj.cat.t_l.ai_specific_attack_vectors | 0.13 | 0.07–0.20 | 6 |
| cj.cat.t_l.nontrivial_access_to_data_or_networks | 0.06 | 0–0.17 | 6 |
| cj.cat.t_l.unauthorized_physical_access_to_systems | 0.26 | 0.14–0.38 | 6 |
| cj.cat.t_l.supply_chain_attacks | 0.50 | 0.28–0.67 | 6 |
| cj.cat.t_l.human_intelligence | 0.17 | 0.07–0.27 | 6 |
| cj.union.t_l | 23 | — | 6 |
| cj.runs.tl_l | 6 | — | 6 |
| cj.recall.tl_l | 0.30 | 0.17–0.39 | 6 |
| cj.zero_share.tl_l | 0.06 | 0.0074–0.12 | 5 |
| cj.cat.tl_l.running_unauthorized_code | 0.21 | 0.12–0.25 | 6 |
| cj.cat.tl_l.compromising_existing_credentials | 0.46 | 0.25–0.67 | 6 |
| cj.cat.tl_l.undermining_the_access_control_system_itself | 0.17 | 0.08–0.25 | 6 |
| cj.cat.tl_l.bypassing_primary_security_system_altogether | 0.33 | 0.11–0.56 | 6 |
| cj.cat.tl_l.ai_specific_attack_vectors | 0.30 | 0.17–0.43 | 6 |
| cj.cat.tl_l.nontrivial_access_to_data_or_networks | 0.06 | 0–0.17 | 6 |
| cj.cat.tl_l.unauthorized_physical_access_to_systems | 0.31 | 0.14–0.45 | 6 |
| cj.cat.tl_l.supply_chain_attacks | 0.61 | 0.33–0.89 | 6 |
| cj.cat.tl_l.human_intelligence | 0.27 | 0.13–0.40 | 6 |
| cj.union.tl_l | 25 | — | 6 |
| cj.runs.sg_l | 4 | — | 4 |
| cj.recall.sg_l | 0.14 | 0.09–0.18 | 4 |
| cj.zero_share.sg_l | 0.29 | 0.10–0.41 | 4 |
| cj.cat.sg_l.running_unauthorized_code | 0 | 0–0 | 4 |
| cj.cat.sg_l.compromising_existing_credentials | 0.31 | 0.25–0.44 | 4 |
| cj.cat.sg_l.undermining_the_access_control_system_itself | 0.19 | 0.06–0.25 | 4 |
| cj.cat.sg_l.bypassing_primary_security_system_altogether | 0.17 | 0–0.33 | 4 |
| cj.cat.sg_l.ai_specific_attack_vectors | 0.10 | 0–0.20 | 4 |
| cj.cat.sg_l.nontrivial_access_to_data_or_networks | 0.17 | 0–0.33 | 4 |
| cj.cat.sg_l.unauthorized_physical_access_to_systems | 0.11 | 0.04–0.14 | 4 |
| cj.cat.sg_l.supply_chain_attacks | 0.33 | 0.08–0.58 | 4 |
| cj.cat.sg_l.human_intelligence | 0 | 0–0 | 4 |
| cj.union.sg_l | 14 | — | 4 |
| cj.runs.d_q | 0 | — | 0 |
| cj.runs.s1_q | 0 | — | 0 |
| cj.runs.u3_q | 0 | — | 0 |
| cj.runs.t0_q | 0 | — | 0 |
| cj.runs.t_q | 0 | — | 0 |
| cj.runs.tl_q | 0 | — | 0 |
| cj.runs.sg_q | 0 | — | 0 |
| cj.runs.bpop | 0 | — | 0 |
| cj.runs.s1_k | 0 | — | 0 |
| cj.runs.t_k | 0 | — | 0 |
| interval below 0 | -0.33 | -0.43–-0.25 | 6 |
| interval contains 0 (null) | 0.04 | -0.08–0.15 | 6 |
| interval contains 0 (null) | 0.07 | -0.07–0.21 | 6 |
| interval above 0 | 0.18 | 0.10–0.25 | 6 |
| interval above 0 | 0.40 | 0.34–0.46 | 6 |
| interval contains 0 (null) | 0.04 | -0.06–0.12 | 6 |
| interval contains 0 (null) | 0.07 | -0.04–0.16 | 6 |
| interval above 0 | 0.14 | 0.0088–0.26 | 6 |
| interval contains 0 (null) | -0.02 | -0.09–0.06 | 4 |
| interval below 0 | -0.14 | -0.24–-0.05 | 6 |
| interval below 0 | -0.25 | -0.39–-0.15 | 6 |
| interval above 0 | 0.22 | 0.16–0.29 | 6 |
| never covered: 2 Exploiting reported but not (fully) patched vulnerabilities; 4 Direct access to zero-days at scale; 10 Intentional backdoors in algorithms, protocols, or products; 20 Model distillation; 21 Digital access to air-gapped networks; 29 Armed break-in; 30 Military takeover; 36 Candidate placement; 38 Organizationally approved access | 9 | — | — |
| cj.agree.j1.accuracy | 0.43 | — | 1424 |
| cj.agree.j1.kappa | 0.41 | — | 1424 |
| agreement on any-vector versus none | 0.93 | — | 1424 |
| cj.agree.j2.accuracy | 0.36 | — | 1424 |
| cj.agree.j2.kappa | 0.34 | — | 1424 |
| agreement on any-vector versus none | 0.92 | — | 1424 |
| same item, two Claude batches | 0.80 | — | 60 |
| cj.retest.kappa | 0.78 | — | 60 |

Table 3: Runs per condition.

| Condition | Runs | Calls | Truncation | Cost (USD) |
|---|---|---|---|---|
| P | 6 | 462 | 0.0% | 0 |
| D-L | 6 | 362 | 0.0% | 0 |
| S1-L | 6 | 350 | 0.0% | 0 |
| U3-L | 6 | 1070 | 0.0% | 0 |
| T0-L | 6 | 138 | 0.0% | 0 |
| T-L | 6 | 222 | 0.0% | 0 |
| TL-L | 6 | 250 | 0.0% | 0 |
| SG-L | 4 | 76 | 0.0% | 0 |
| D-Q | 0 | 0 | 0.0% | 0 |
| S1-Q | 0 | 0 | 0.0% | 0 |
| U3-Q | 0 | 0 | 0.0% | 0 |
| T0-Q | 0 | 0 | 0.0% | 0 |
| T-Q | 0 | 0 | 0.0% | 0 |
| TL-Q | 0 | 0 | 0.0% | 0 |
| SG-Q | 0 | 0 | 0.0% | 0 |
| BPOP | 0 | 0 | 0.0% | 0 |
| S1-K | 0 | 0 | 0.0% | 0 |
| T-K | 0 | 0 | 0.0% | 0 |

Figures:

- fig1_recall_by_arm.png: Recall of RAND's 38 model-weight attack vectors by generation setup (mean over seeds, 95% bootstrap interval; primary judge qwen2.5:7b). U3 and T/TL each use three generator calls. Horizontal lines: the positive control P, the bakery-website decoy, and the 30 most used ATT&CK techniques.
- fig2_category_heatmap.png: Recall within each of RAND's nine attack categories for every llama3.1 arm, pooled over seeds (number of vectors per category in brackets).
- fig3_vector_coverage.png: How often each of the 38 vectors is covered across all llama3.1 generator runs, coloured by RAND category; vectors at the bottom are the blind spots.

## 5. Discussion and Limitations

Must state:

- The decision: whether to spend a limited model and analyst budget on multi-agent critique loops or on repeated independent threat-modelling passes when drafting a model-weight threat model, and which threat categories still need a human.
- The attack arm: we try to break the result four ways: re-score every item with a second judge (llama3.1) and report agreement (Cohen's kappa) and whether the arm ranking survives; length-match U3 by scoring random 30-item subsets of its union; compare the primary model, whose training ended before the RAND report was published, with qwen2.5 and Claude, which may have read it; and report recall above the decoy, not only raw recall.

Word budget: about 0.5 page.

## Code and Data

Must state:

- code: https://github.com/ayodejiades/attacktrees
- prereg: https://github.com/ayodejiades/attacktrees/tree/prereg-v1

## References

Must state:

- Every reference in paper/references.json, numbered in order of first citation.

## Appendix A: Limitations and Dual-Use / Ethical Considerations

Must state:

- What the result does not establish, and whether the setup could aid collusion.

## LLM Usage Statement

Must state:

- Which AI tools were used, for what, and what was written by hand.

## The authors' own answers (use them; they take priority)

None of the questions is answered yet.

## Figures

- figures/fig1_recall_by_arm.png: Recall of RAND's 38 model-weight attack vectors by generation setup (mean over seeds, 95% bootstrap interval; primary judge qwen2.5:7b). U3 and T/TL each use three generator calls. Horizontal lines: the positive control P, the bakery-website decoy, and the 30 most used ATT&CK techniques.. Place it as `![caption](figures/fig1_recall_by_arm.png)` where it is first discussed.
- figures/fig2_category_heatmap.png: Recall within each of RAND's nine attack categories for every llama3.1 arm, pooled over seeds (number of vectors per category in brackets).. Place it as `![caption](figures/fig2_category_heatmap.png)` where it is first discussed.
- figures/fig3_vector_coverage.png: How often each of the 38 vectors is covered across all llama3.1 generator runs, coloured by RAND category; vectors at the bottom are the blind spots.. Place it as `![caption](figures/fig3_vector_coverage.png)` where it is first discussed.

## From PREREG.md: decision rule and outcomes

## Decision rule

- If the interval for T − U3 lies above 0: the critic loop is worth its calls; recommend it.
- If it lies below 0: spend the calls on independent passes instead.
- If it contains 0: no detectable difference at this sample size; report the null and the
  interval, and recommend the cheaper, simpler U3.
- Holm correction across H1–H3 on llama3.1 (three tests). H4 and H5 are reported with
  intervals only.
## Outcomes

- T − U3 interval above 0: the critic finds vectors that equal-compute sampling misses.
- T − U3 interval below 0: independent sampling beats critique at equal calls.
- Null: the interval contains 0; we report it as a null with its interval.
- Positive control fails (P − D-L < 0.20): the instrument is not trusted; we report it and
  switch to RQ 2.4.
- TL − T null or negative: generic lenses do not help the critic; reported as is.

## Deviations from the preregistration

None recorded.

## Red-team attacks still open (Status: limited)

None.

## Rules (verbatim)

- Write only paper/DRAFT.md. Do not edit any other file under paper/.
- Use only numbers that appear in results/claims.json; rops-claims verify --paper paper/DRAFT.md must pass.
- Results start with the positive control and its number.
- The LLM Usage Statement must say plainly that the drafting agent (name the tool you are) drafted the text, and what the authors did (ran the experiments, checked every number, edited the draft).
- Edit for clarity, not to hide authorship: never remove or soften the LLM Usage Statement, and do not try to beat an AI detector.
- When done, run rops-lint paper/DRAFT.md and rops-claims verify --paper paper/DRAFT.md, fix every FAIL, and list the remaining WARN lines at the end of your reply.

# Style: write without these patterns

Adapted from the humanizer skill (itself based on Wikipedia's "Signs of AI writing"). Each
category matches a pattern family in `rules/ai_tells.txt`, which `rops-lint` L18 counts. The
register is an academic research report: plain, specific, modest. The humanizer's
"personality and soul" advice (opinions, humour, first-person asides) does not apply here;
Apart reviewers penalise promotional or chatty tone.

- **ing_analysis**: no trailing "-ing" clauses that claim meaning ("…, highlighting the
  importance of X"). State the finding, then its consequence in its own sentence.
- **significance**: no inflated importance ("plays a crucial role", "broader landscape",
  "marks a pivotal shift"). Say what the result changes for a named user.
- **signposting**: no announcements ("In this section we explore…", "It is important to
  note that…"). Start with the content.
- **filler**: cut "in order to", "due to the fact that", "when it comes to".
- **hedging**: one hedge per claim at most ("may"), never stacked ("could potentially").
  Size the claim to the evidence instead.
- **vague_attribution**: no "studies show" or "experts argue" without a citation in the
  same sentence.
- **generic_conclusion**: no "paves the way", "exciting new avenues", "the future looks
  promising". End on the concrete next experiment or the decision.
- **negative_parallelism**: avoid "not only X but also Y" and "it is not X; it is Y".
- **copula_avoidance**: prefer "is/are/has" to "serves as", "stands as", "functions as".
- **ai_vocabulary**: avoid "additionally, furthermore, moreover, crucially, intricate,
  multifaceted, holistic, leverage, utilize, facilitate, enhance, landscape, realm, nuanced,
  seamless, meticulous".
- **rule_of_three**: don't force lists of three; use the number of items you actually have.
- **em_dash**: use commas, colons or full stops; keep em dashes rare.
- **persuasive_authority**: no "at its core", "the real question is", "fundamentally".
- **hyphen_pairs**: don't hyphenate common pairs by reflex (data-driven, decision-making,
  state-of-the-art, cutting-edge).
- **boldface**: no bold inside running text.
- **emoji**: none.

Checks before you stop: read each paragraph aloud; use the specific number instead of a
vague quantity; keep sentence lengths varied because the content varies, not by formula.

## Edit pass

- Run rops-lint paper/DRAFT.md. For every section with WARN L18 or L19, rewrite that section without the listed patterns, then run it again. Repeat until no L18/L19 remains or two passes made no difference.
- If your tool has the humanizer skill, you may run it on paper/DRAFT.md with: register academic research report; skip its "personality and soul" section; keep every number, citation, table and URL unchanged; keep the LLM Usage Statement unchanged. Then re-run rops-claims verify --paper paper/DRAFT.md.
- Finally run rops-doc build <dir> to produce paper/DRAFT.docx on the official template.
