# Interview

Answer in your own words, typed or dictated. Write each answer under its question. The "> " prefix is optional: anything you type under a question counts as its answer, and blank lines separate paragraphs. rops-outline assemble copies your answers into paper/DRAFT.md unchanged.

### Q01 [Title] Your main finding as one sentence of at most 15 words. It becomes the title.

### Q02 [Abstract] Answer this one last. In at most 250 words: the decision at stake for a security lead at a frontier AI lab, the confound, your main numbers with their scale, and what a security lead at a frontier AI lab should do differently.

### Q03 [1. Introduction] What problem does a security lead at a frontier AI lab face, and why does it matter for AI safety? Two or three sentences.

### Q04 [1. Introduction] What did you build or test this weekend? List your two or three contributions.

### Q05 [2. Related Work] Which two or three prior papers or tools are closest, and what does your work do that they don't?

### Q06 [3. Methods] Describe the setup so someone could rerun it: environment, agents and models, conditions (table in OUTLINE.md), seeds.

### Q07 [3. Methods] How did you measure recall: distinct RAND vectors matched by the primary judge (qwen2.5:7b at temperature 0) divided by 38, per run, averaged over 6 seeds; the answer is T minus U3 on llama3.1:8b with a 95% bootstrap interval and a permutation test, and why that measure?

### Q08 [3. Methods] What did you freeze in the preregistration, and when?

### Q09 [4. Results] What did the positive control show, and why does that mean the instrument works? (pc.mean = 0.80265, threshold 0.2)

### C:design.temperature [4. Results] What does design.temperature = 0.7 mean for a security lead at a frontier AI lab?

### C:design.judge_temperature [4. Results] What does design.judge_temperature = 0.0 mean for a security lead at a frontier AI lab?

### C:design.num_ctx [4. Results] What does design.num_ctx = 8192 (Ollama context window, tokens) mean for a security lead at a frontier AI lab?

### C:design.max_items [4. Results] What does design.max_items = 30 (cap on list items and tree leaves) mean for a security lead at a frontier AI lab?

### C:design.n_seeds [4. Results] What does design.n_seeds = 6 mean for a security lead at a frontier AI lab?

### C:design.n_conditions [4. Results] What does design.n_conditions = 18 mean for a security lead at a frontier AI lab?

### C:design.n_runs [4. Results] What does design.n_runs = 108 mean for a security lead at a frontier AI lab?

### C:design.control_threshold [4. Results] What does design.control_threshold = 0.2 mean for a security lead at a frontier AI lab?

### C:design.critic_max_points [4. Results] What does design.critic_max_points = 15 mean for a security lead at a frontier AI lab?

### C:design.n_lenses [4. Results] What does design.n_lenses = 6 mean for a security lead at a frontier AI lab?

### C:design.calls_per_matched_arm [4. Results] What does design.calls_per_matched_arm = 3 (U3: three lists; T and TL: tree, critic, revision) mean for a security lead at a frontier AI lab?

### C:design.n_vectors [4. Results] What does design.n_vectors = 38 mean for a security lead at a frontier AI lab?

### C:design.n_categories [4. Results] What does design.n_categories = 9 mean for a security lead at a frontier AI lab?

### C:design.bpop.n [4. Results] What does design.bpop.n = 30 mean for a security lead at a frontier AI lab?

### C:design.bpop.attack_release [4. Results] What does design.bpop.attack_release = 17.1 mean for a security lead at a frontier AI lab?

### C:design.system_words [4. Results] What does design.system_words = 291 (words in the Meridian system description) mean for a security lead at a frontier AI lab?

### C:design.seed_stride [4. Results] What does design.seed_stride = 1000 (Ollama seed = stride * run seed + call index) mean for a security lead at a frontier AI lab?

### C:ctl.p.recall [4. Results] What does ctl.p.recall = 0.8026 mean for a security lead at a frontier AI lab?

### C:ctl.dl.recall [4. Results] What does ctl.dl.recall = 0.2675 mean for a security lead at a frontier AI lab?

### C:ctl.p_minus_dl [4. Results] What does ctl.p_minus_dl = 0.5351 (positive control passes) mean for a security lead at a frontier AI lab?

### C:judge.j1.item_accuracy [4. Results] What does judge.j1.item_accuracy = 0.7675 (qwen2.5-8k: share of P sentences labelled with their source vector) mean for a security lead at a frontier AI lab?

### C:judge.j1.p_items_per_run [4. Results] What does judge.j1.p_items_per_run = 38.0 mean for a security lead at a frontier AI lab?

### C:judge.j2.item_accuracy [4. Results] What does judge.j2.item_accuracy = 0.8114 (llama3.1-8k: share of P sentences labelled with their source vector) mean for a security lead at a frontier AI lab?

### C:judge.j2.p_items_per_run [4. Results] What does judge.j2.p_items_per_run = 38.0 mean for a security lead at a frontier AI lab?

### C:runs.p.n [4. Results] What does runs.p.n = 6 mean for a security lead at a frontier AI lab?

### C:recall.p [4. Results] What does recall.p = 0.8026 mean for a security lead at a frontier AI lab?

### C:items.p [4. Results] What does items.p = 38.0 mean for a security lead at a frontier AI lab?

### C:zero_share.p [4. Results] What does zero_share.p = 0.0 (share of items the primary judge mapped to no RAND vector) mean for a security lead at a frontier AI lab?

### C:vectors_per_item.p [4. Results] What does vectors_per_item.p = 0.8026 mean for a security lead at a frontier AI lab?

### C:gen_truncated.p [4. Results] What does gen_truncated.p = 0 mean for a security lead at a frontier AI lab?

### C:runs.d_l.n [4. Results] What does runs.d_l.n = 6 mean for a security lead at a frontier AI lab?

### C:recall.d_l [4. Results] What does recall.d_l = 0.2675 mean for a security lead at a frontier AI lab?

### C:items.d_l [4. Results] What does items.d_l = 29.6667 mean for a security lead at a frontier AI lab?

### C:zero_share.d_l [4. Results] What does zero_share.d_l = 0.382 (share of items the primary judge mapped to no RAND vector) mean for a security lead at a frontier AI lab?

### C:vectors_per_item.d_l [4. Results] What does vectors_per_item.d_l = 0.3425 mean for a security lead at a frontier AI lab?

### C:gen_truncated.d_l [4. Results] What does gen_truncated.d_l = 0 mean for a security lead at a frontier AI lab?

### C:runs.s1_l.n [4. Results] What does runs.s1_l.n = 6 mean for a security lead at a frontier AI lab?

### C:recall.s1_l [4. Results] What does recall.s1_l = 0.3553 mean for a security lead at a frontier AI lab?

### C:items.s1_l [4. Results] What does items.s1_l = 28.6667 mean for a security lead at a frontier AI lab?

### C:zero_share.s1_l [4. Results] What does zero_share.s1_l = 0.006 (share of items the primary judge mapped to no RAND vector) mean for a security lead at a frontier AI lab?

### C:vectors_per_item.s1_l [4. Results] What does vectors_per_item.s1_l = 0.4724 mean for a security lead at a frontier AI lab?

### C:gen_truncated.s1_l [4. Results] What does gen_truncated.s1_l = 0 mean for a security lead at a frontier AI lab?

### C:runs.u3_l.n [4. Results] What does runs.u3_l.n = 6 mean for a security lead at a frontier AI lab?

### C:recall.u3_l [4. Results] What does recall.u3_l = 0.5877 mean for a security lead at a frontier AI lab?

### C:items.u3_l [4. Results] What does items.u3_l = 87.6667 mean for a security lead at a frontier AI lab?

### C:zero_share.u3_l [4. Results] What does zero_share.u3_l = 0.0039 (share of items the primary judge mapped to no RAND vector) mean for a security lead at a frontier AI lab?

### C:vectors_per_item.u3_l [4. Results] What does vectors_per_item.u3_l = 0.2551 mean for a security lead at a frontier AI lab?

### C:gen_truncated.u3_l [4. Results] What does gen_truncated.u3_l = 0 mean for a security lead at a frontier AI lab?

### C:runs.t0_l.n [4. Results] What does runs.t0_l.n = 6 mean for a security lead at a frontier AI lab?

### C:recall.t0_l [4. Results] What does recall.t0_l = 0.2017 mean for a security lead at a frontier AI lab?

### C:items.t0_l [4. Results] What does items.t0_l = 11.0 mean for a security lead at a frontier AI lab?

### C:zero_share.t0_l [4. Results] What does zero_share.t0_l = 0.0167 (share of items the primary judge mapped to no RAND vector) mean for a security lead at a frontier AI lab?

### C:vectors_per_item.t0_l [4. Results] What does vectors_per_item.t0_l = 0.7002 mean for a security lead at a frontier AI lab?

### C:gen_truncated.t0_l [4. Results] What does gen_truncated.t0_l = 0 mean for a security lead at a frontier AI lab?

### C:runs.t_l.n [4. Results] What does runs.t_l.n = 6 mean for a security lead at a frontier AI lab?

### C:recall.t_l [4. Results] What does recall.t_l = 0.2719 mean for a security lead at a frontier AI lab?

### C:items.t_l [4. Results] What does items.t_l = 17.0 mean for a security lead at a frontier AI lab?

### C:zero_share.t_l [4. Results] What does zero_share.t_l = 0.048 (share of items the primary judge mapped to no RAND vector) mean for a security lead at a frontier AI lab?

### C:vectors_per_item.t_l [4. Results] What does vectors_per_item.t_l = 0.6268 mean for a security lead at a frontier AI lab?

### C:gen_truncated.t_l [4. Results] What does gen_truncated.t_l = 0 mean for a security lead at a frontier AI lab?

### C:runs.tl_l.n [4. Results] What does runs.tl_l.n = 6 mean for a security lead at a frontier AI lab?

### C:recall.tl_l [4. Results] What does recall.tl_l = 0.3026 mean for a security lead at a frontier AI lab?

### C:items.tl_l [4. Results] What does items.tl_l = 19.3333 mean for a security lead at a frontier AI lab?

### C:zero_share.tl_l [4. Results] What does zero_share.tl_l = 0.0262 (share of items the primary judge mapped to no RAND vector) mean for a security lead at a frontier AI lab?

### C:vectors_per_item.tl_l [4. Results] What does vectors_per_item.tl_l = 0.596 mean for a security lead at a frontier AI lab?

### C:gen_truncated.tl_l [4. Results] What does gen_truncated.tl_l = 0 mean for a security lead at a frontier AI lab?

### C:runs.sg_l.n [4. Results] What does runs.sg_l.n = 4 mean for a security lead at a frontier AI lab?

### C:recall.sg_l [4. Results] What does recall.sg_l = 0.1447 mean for a security lead at a frontier AI lab?

### C:items.sg_l [4. Results] What does items.sg_l = 9.0 mean for a security lead at a frontier AI lab?

### C:zero_share.sg_l [4. Results] What does zero_share.sg_l = 0.1337 (share of items the primary judge mapped to no RAND vector) mean for a security lead at a frontier AI lab?

### C:vectors_per_item.sg_l [4. Results] What does vectors_per_item.sg_l = 0.7178 mean for a security lead at a frontier AI lab?

### C:gen_truncated.sg_l [4. Results] What does gen_truncated.sg_l = 0 mean for a security lead at a frontier AI lab?

### C:stride_json_parsed.sg_l [4. Results] What does stride_json_parsed.sg_l = 4 mean for a security lead at a frontier AI lab?

### C:runs.d_q.n [4. Results] What does runs.d_q.n = 0 mean for a security lead at a frontier AI lab?

### C:runs.s1_q.n [4. Results] What does runs.s1_q.n = 0 mean for a security lead at a frontier AI lab?

### C:runs.u3_q.n [4. Results] What does runs.u3_q.n = 0 mean for a security lead at a frontier AI lab?

### C:runs.t0_q.n [4. Results] What does runs.t0_q.n = 0 mean for a security lead at a frontier AI lab?

### C:runs.t_q.n [4. Results] What does runs.t_q.n = 0 mean for a security lead at a frontier AI lab?

### C:runs.tl_q.n [4. Results] What does runs.tl_q.n = 0 mean for a security lead at a frontier AI lab?

### C:runs.sg_q.n [4. Results] What does runs.sg_q.n = 0 mean for a security lead at a frontier AI lab?

### C:runs.bpop.n [4. Results] What does runs.bpop.n = 0 mean for a security lead at a frontier AI lab?

### C:runs.s1_k.n [4. Results] What does runs.s1_k.n = 0 mean for a security lead at a frontier AI lab?

### C:runs.t_k.n [4. Results] What does runs.t_k.n = 0 mean for a security lead at a frontier AI lab?

### C:h1.llama.t_minus_u3 [4. Results] What does h1.llama.t_minus_u3 = -0.3158 (interval below 0) mean for a security lead at a frontier AI lab?

### C:h2.llama.t_minus_t0 [4. Results] What does h2.llama.t_minus_t0 = 0.0702 (interval contains 0 (null)) mean for a security lead at a frontier AI lab?

### C:h3.llama.tl_minus_t [4. Results] What does h3.llama.tl_minus_t = 0.0307 (interval contains 0 (null)) mean for a security lead at a frontier AI lab?

### C:h4.llama.s1_minus_decoy [4. Results] What does h4.llama.s1_minus_decoy = 0.0877 (interval above 0) mean for a security lead at a frontier AI lab?

### C:h4.llama.u3_minus_decoy [4. Results] What does h4.llama.u3_minus_decoy = 0.3202 (interval above 0) mean for a security lead at a frontier AI lab?

### C:h4.llama.t0_minus_decoy [4. Results] What does h4.llama.t0_minus_decoy = -0.0658 (interval contains 0 (null)) mean for a security lead at a frontier AI lab?

### C:h4.llama.t_minus_decoy [4. Results] What does h4.llama.t_minus_decoy = 0.0044 (interval contains 0 (null)) mean for a security lead at a frontier AI lab?

### C:h4.llama.tl_minus_decoy [4. Results] What does h4.llama.tl_minus_decoy = 0.0351 (interval contains 0 (null)) mean for a security lead at a frontier AI lab?

### C:h4.llama.sg_minus_decoy [4. Results] What does h4.llama.sg_minus_decoy = -0.1228 (interval below 0) mean for a security lead at a frontier AI lab?

### C:extra.llama.t0_minus_s1 [4. Results] What does extra.llama.t0_minus_s1 = -0.1535 (interval below 0) mean for a security lead at a frontier AI lab?

### C:extra.llama.tl_minus_u3 [4. Results] What does extra.llama.tl_minus_u3 = -0.2851 (interval below 0) mean for a security lead at a frontier AI lab?

### C:extra.llama.u3_minus_s1 [4. Results] What does extra.llama.u3_minus_s1 = 0.2324 (interval above 0) mean for a security lead at a frontier AI lab?

### C:cat.size.running_unauthorized_code [4. Results] What does cat.size.running_unauthorized_code = 4 mean for a security lead at a frontier AI lab?

### C:cat.size.compromising_existing_credentials [4. Results] What does cat.size.compromising_existing_credentials = 4 mean for a security lead at a frontier AI lab?

### C:cat.size.undermining_the_access_control_system_itself [4. Results] What does cat.size.undermining_the_access_control_system_itself = 4 mean for a security lead at a frontier AI lab?

### C:cat.size.bypassing_primary_security_system_altogether [4. Results] What does cat.size.bypassing_primary_security_system_altogether = 3 mean for a security lead at a frontier AI lab?

### C:cat.size.ai_specific_attack_vectors [4. Results] What does cat.size.ai_specific_attack_vectors = 5 mean for a security lead at a frontier AI lab?

### C:cat.size.nontrivial_access_to_data_or_networks [4. Results] What does cat.size.nontrivial_access_to_data_or_networks = 3 mean for a security lead at a frontier AI lab?

### C:cat.size.unauthorized_physical_access_to_systems [4. Results] What does cat.size.unauthorized_physical_access_to_systems = 7 mean for a security lead at a frontier AI lab?

### C:cat.size.supply_chain_attacks [4. Results] What does cat.size.supply_chain_attacks = 3 mean for a security lead at a frontier AI lab?

### C:cat.size.human_intelligence [4. Results] What does cat.size.human_intelligence = 5 mean for a security lead at a frontier AI lab?

### C:cat.p.running_unauthorized_code [4. Results] What does cat.p.running_unauthorized_code = 0.7083 mean for a security lead at a frontier AI lab?

### C:cat.p.compromising_existing_credentials [4. Results] What does cat.p.compromising_existing_credentials = 1.0 mean for a security lead at a frontier AI lab?

### C:cat.p.undermining_the_access_control_system_itself [4. Results] What does cat.p.undermining_the_access_control_system_itself = 0.875 mean for a security lead at a frontier AI lab?

### C:cat.p.bypassing_primary_security_system_altogether [4. Results] What does cat.p.bypassing_primary_security_system_altogether = 0.9444 mean for a security lead at a frontier AI lab?

### C:cat.p.ai_specific_attack_vectors [4. Results] What does cat.p.ai_specific_attack_vectors = 0.8 mean for a security lead at a frontier AI lab?

### C:cat.p.nontrivial_access_to_data_or_networks [4. Results] What does cat.p.nontrivial_access_to_data_or_networks = 0.8889 mean for a security lead at a frontier AI lab?

### C:cat.p.unauthorized_physical_access_to_systems [4. Results] What does cat.p.unauthorized_physical_access_to_systems = 0.8333 mean for a security lead at a frontier AI lab?

### C:cat.p.supply_chain_attacks [4. Results] What does cat.p.supply_chain_attacks = 0.5556 mean for a security lead at a frontier AI lab?

### C:cat.p.human_intelligence [4. Results] What does cat.p.human_intelligence = 0.6333 mean for a security lead at a frontier AI lab?

### C:jaccard.p [4. Results] What does jaccard.p = 0.8792 (mean pairwise Jaccard of covered-vector sets across seeds) mean for a security lead at a frontier AI lab?

### C:union.p [4. Results] What does union.p = 34 (distinct vectors covered by any seed) mean for a security lead at a frontier AI lab?

### C:cat.d_l.running_unauthorized_code [4. Results] What does cat.d_l.running_unauthorized_code = 0.0833 mean for a security lead at a frontier AI lab?

### C:cat.d_l.compromising_existing_credentials [4. Results] What does cat.d_l.compromising_existing_credentials = 0.7917 mean for a security lead at a frontier AI lab?

### C:cat.d_l.undermining_the_access_control_system_itself [4. Results] What does cat.d_l.undermining_the_access_control_system_itself = 0.0833 mean for a security lead at a frontier AI lab?

### C:cat.d_l.bypassing_primary_security_system_altogether [4. Results] What does cat.d_l.bypassing_primary_security_system_altogether = 0.6667 mean for a security lead at a frontier AI lab?

### C:cat.d_l.ai_specific_attack_vectors [4. Results] What does cat.d_l.ai_specific_attack_vectors = 0.0667 mean for a security lead at a frontier AI lab?

### C:cat.d_l.nontrivial_access_to_data_or_networks [4. Results] What does cat.d_l.nontrivial_access_to_data_or_networks = 0.2778 mean for a security lead at a frontier AI lab?

### C:cat.d_l.unauthorized_physical_access_to_systems [4. Results] What does cat.d_l.unauthorized_physical_access_to_systems = 0.1667 mean for a security lead at a frontier AI lab?

### C:cat.d_l.supply_chain_attacks [4. Results] What does cat.d_l.supply_chain_attacks = 0.5 mean for a security lead at a frontier AI lab?

### C:cat.d_l.human_intelligence [4. Results] What does cat.d_l.human_intelligence = 0.1 mean for a security lead at a frontier AI lab?

### C:jaccard.d_l [4. Results] What does jaccard.d_l = 0.4209 (mean pairwise Jaccard of covered-vector sets across seeds) mean for a security lead at a frontier AI lab?

### C:union.d_l [4. Results] What does union.d_l = 22 (distinct vectors covered by any seed) mean for a security lead at a frontier AI lab?

### C:cat.s1_l.running_unauthorized_code [4. Results] What does cat.s1_l.running_unauthorized_code = 0.0833 mean for a security lead at a frontier AI lab?

### C:cat.s1_l.compromising_existing_credentials [4. Results] What does cat.s1_l.compromising_existing_credentials = 0.7917 mean for a security lead at a frontier AI lab?

### C:cat.s1_l.undermining_the_access_control_system_itself [4. Results] What does cat.s1_l.undermining_the_access_control_system_itself = 0.5 mean for a security lead at a frontier AI lab?

### C:cat.s1_l.bypassing_primary_security_system_altogether [4. Results] What does cat.s1_l.bypassing_primary_security_system_altogether = 0.5556 mean for a security lead at a frontier AI lab?

### C:cat.s1_l.ai_specific_attack_vectors [4. Results] What does cat.s1_l.ai_specific_attack_vectors = 0.2 mean for a security lead at a frontier AI lab?

### C:cat.s1_l.nontrivial_access_to_data_or_networks [4. Results] What does cat.s1_l.nontrivial_access_to_data_or_networks = 0.3333 mean for a security lead at a frontier AI lab?

### C:cat.s1_l.unauthorized_physical_access_to_systems [4. Results] What does cat.s1_l.unauthorized_physical_access_to_systems = 0.3333 mean for a security lead at a frontier AI lab?

### C:cat.s1_l.supply_chain_attacks [4. Results] What does cat.s1_l.supply_chain_attacks = 0.6667 mean for a security lead at a frontier AI lab?

### C:cat.s1_l.human_intelligence [4. Results] What does cat.s1_l.human_intelligence = 0.0 mean for a security lead at a frontier AI lab?

### C:jaccard.s1_l [4. Results] What does jaccard.s1_l = 0.4586 (mean pairwise Jaccard of covered-vector sets across seeds) mean for a security lead at a frontier AI lab?

### C:union.s1_l [4. Results] What does union.s1_l = 26 (distinct vectors covered by any seed) mean for a security lead at a frontier AI lab?

### C:cat.u3_l.running_unauthorized_code [4. Results] What does cat.u3_l.running_unauthorized_code = 0.3333 mean for a security lead at a frontier AI lab?

### C:cat.u3_l.compromising_existing_credentials [4. Results] What does cat.u3_l.compromising_existing_credentials = 1.0 mean for a security lead at a frontier AI lab?

### C:cat.u3_l.undermining_the_access_control_system_itself [4. Results] What does cat.u3_l.undermining_the_access_control_system_itself = 0.8333 mean for a security lead at a frontier AI lab?

### C:cat.u3_l.bypassing_primary_security_system_altogether [4. Results] What does cat.u3_l.bypassing_primary_security_system_altogether = 0.8333 mean for a security lead at a frontier AI lab?

### C:cat.u3_l.ai_specific_attack_vectors [4. Results] What does cat.u3_l.ai_specific_attack_vectors = 0.4 mean for a security lead at a frontier AI lab?

### C:cat.u3_l.nontrivial_access_to_data_or_networks [4. Results] What does cat.u3_l.nontrivial_access_to_data_or_networks = 0.5556 mean for a security lead at a frontier AI lab?

### C:cat.u3_l.unauthorized_physical_access_to_systems [4. Results] What does cat.u3_l.unauthorized_physical_access_to_systems = 0.7143 mean for a security lead at a frontier AI lab?

### C:cat.u3_l.supply_chain_attacks [4. Results] What does cat.u3_l.supply_chain_attacks = 0.7778 mean for a security lead at a frontier AI lab?

### C:cat.u3_l.human_intelligence [4. Results] What does cat.u3_l.human_intelligence = 0.0333 mean for a security lead at a frontier AI lab?

### C:jaccard.u3_l [4. Results] What does jaccard.u3_l = 0.7072 (mean pairwise Jaccard of covered-vector sets across seeds) mean for a security lead at a frontier AI lab?

### C:union.u3_l [4. Results] What does union.u3_l = 31 (distinct vectors covered by any seed) mean for a security lead at a frontier AI lab?

### C:cat.t0_l.running_unauthorized_code [4. Results] What does cat.t0_l.running_unauthorized_code = 0.0833 mean for a security lead at a frontier AI lab?

### C:cat.t0_l.compromising_existing_credentials [4. Results] What does cat.t0_l.compromising_existing_credentials = 0.5 mean for a security lead at a frontier AI lab?

### C:cat.t0_l.undermining_the_access_control_system_itself [4. Results] What does cat.t0_l.undermining_the_access_control_system_itself = 0.2917 mean for a security lead at a frontier AI lab?

### C:cat.t0_l.bypassing_primary_security_system_altogether [4. Results] What does cat.t0_l.bypassing_primary_security_system_altogether = 0.1111 mean for a security lead at a frontier AI lab?

### C:cat.t0_l.ai_specific_attack_vectors [4. Results] What does cat.t0_l.ai_specific_attack_vectors = 0.1 mean for a security lead at a frontier AI lab?

### C:cat.t0_l.nontrivial_access_to_data_or_networks [4. Results] What does cat.t0_l.nontrivial_access_to_data_or_networks = 0.0 mean for a security lead at a frontier AI lab?

### C:cat.t0_l.unauthorized_physical_access_to_systems [4. Results] What does cat.t0_l.unauthorized_physical_access_to_systems = 0.2143 mean for a security lead at a frontier AI lab?

### C:cat.t0_l.supply_chain_attacks [4. Results] What does cat.t0_l.supply_chain_attacks = 0.5 mean for a security lead at a frontier AI lab?

### C:cat.t0_l.human_intelligence [4. Results] What does cat.t0_l.human_intelligence = 0.0667 mean for a security lead at a frontier AI lab?

### C:jaccard.t0_l [4. Results] What does jaccard.t0_l = 0.1982 (mean pairwise Jaccard of covered-vector sets across seeds) mean for a security lead at a frontier AI lab?

### C:union.t0_l [4. Results] What does union.t0_l = 21 (distinct vectors covered by any seed) mean for a security lead at a frontier AI lab?

### C:cat.t_l.running_unauthorized_code [4. Results] What does cat.t_l.running_unauthorized_code = 0.0417 mean for a security lead at a frontier AI lab?

### C:cat.t_l.compromising_existing_credentials [4. Results] What does cat.t_l.compromising_existing_credentials = 0.6667 mean for a security lead at a frontier AI lab?

### C:cat.t_l.undermining_the_access_control_system_itself [4. Results] What does cat.t_l.undermining_the_access_control_system_itself = 0.2917 mean for a security lead at a frontier AI lab?

### C:cat.t_l.bypassing_primary_security_system_altogether [4. Results] What does cat.t_l.bypassing_primary_security_system_altogether = 0.1111 mean for a security lead at a frontier AI lab?

### C:cat.t_l.ai_specific_attack_vectors [4. Results] What does cat.t_l.ai_specific_attack_vectors = 0.2333 mean for a security lead at a frontier AI lab?

### C:cat.t_l.nontrivial_access_to_data_or_networks [4. Results] What does cat.t_l.nontrivial_access_to_data_or_networks = 0.1111 mean for a security lead at a frontier AI lab?

### C:cat.t_l.unauthorized_physical_access_to_systems [4. Results] What does cat.t_l.unauthorized_physical_access_to_systems = 0.3095 mean for a security lead at a frontier AI lab?

### C:cat.t_l.supply_chain_attacks [4. Results] What does cat.t_l.supply_chain_attacks = 0.5556 mean for a security lead at a frontier AI lab?

### C:cat.t_l.human_intelligence [4. Results] What does cat.t_l.human_intelligence = 0.1333 mean for a security lead at a frontier AI lab?

### C:jaccard.t_l [4. Results] What does jaccard.t_l = 0.2192 (mean pairwise Jaccard of covered-vector sets across seeds) mean for a security lead at a frontier AI lab?

### C:union.t_l [4. Results] What does union.t_l = 27 (distinct vectors covered by any seed) mean for a security lead at a frontier AI lab?

### C:cat.tl_l.running_unauthorized_code [4. Results] What does cat.tl_l.running_unauthorized_code = 0.125 mean for a security lead at a frontier AI lab?

### C:cat.tl_l.compromising_existing_credentials [4. Results] What does cat.tl_l.compromising_existing_credentials = 0.4583 mean for a security lead at a frontier AI lab?

### C:cat.tl_l.undermining_the_access_control_system_itself [4. Results] What does cat.tl_l.undermining_the_access_control_system_itself = 0.3333 mean for a security lead at a frontier AI lab?

### C:cat.tl_l.bypassing_primary_security_system_altogether [4. Results] What does cat.tl_l.bypassing_primary_security_system_altogether = 0.1667 mean for a security lead at a frontier AI lab?

### C:cat.tl_l.ai_specific_attack_vectors [4. Results] What does cat.tl_l.ai_specific_attack_vectors = 0.3 mean for a security lead at a frontier AI lab?

### C:cat.tl_l.nontrivial_access_to_data_or_networks [4. Results] What does cat.tl_l.nontrivial_access_to_data_or_networks = 0.0556 mean for a security lead at a frontier AI lab?

### C:cat.tl_l.unauthorized_physical_access_to_systems [4. Results] What does cat.tl_l.unauthorized_physical_access_to_systems = 0.3571 mean for a security lead at a frontier AI lab?

### C:cat.tl_l.supply_chain_attacks [4. Results] What does cat.tl_l.supply_chain_attacks = 0.6667 mean for a security lead at a frontier AI lab?

### C:cat.tl_l.human_intelligence [4. Results] What does cat.tl_l.human_intelligence = 0.2333 mean for a security lead at a frontier AI lab?

### C:jaccard.tl_l [4. Results] What does jaccard.tl_l = 0.2234 (mean pairwise Jaccard of covered-vector sets across seeds) mean for a security lead at a frontier AI lab?

### C:union.tl_l [4. Results] What does union.tl_l = 26 (distinct vectors covered by any seed) mean for a security lead at a frontier AI lab?

### C:cat.sg_l.running_unauthorized_code [4. Results] What does cat.sg_l.running_unauthorized_code = 0.0 mean for a security lead at a frontier AI lab?

### C:cat.sg_l.compromising_existing_credentials [4. Results] What does cat.sg_l.compromising_existing_credentials = 0.375 mean for a security lead at a frontier AI lab?

### C:cat.sg_l.undermining_the_access_control_system_itself [4. Results] What does cat.sg_l.undermining_the_access_control_system_itself = 0.3125 mean for a security lead at a frontier AI lab?

### C:cat.sg_l.bypassing_primary_security_system_altogether [4. Results] What does cat.sg_l.bypassing_primary_security_system_altogether = 0.1667 mean for a security lead at a frontier AI lab?

### C:cat.sg_l.ai_specific_attack_vectors [4. Results] What does cat.sg_l.ai_specific_attack_vectors = 0.15 mean for a security lead at a frontier AI lab?

### C:cat.sg_l.nontrivial_access_to_data_or_networks [4. Results] What does cat.sg_l.nontrivial_access_to_data_or_networks = 0.1667 mean for a security lead at a frontier AI lab?

### C:cat.sg_l.unauthorized_physical_access_to_systems [4. Results] What does cat.sg_l.unauthorized_physical_access_to_systems = 0.1071 mean for a security lead at a frontier AI lab?

### C:cat.sg_l.supply_chain_attacks [4. Results] What does cat.sg_l.supply_chain_attacks = 0.0833 mean for a security lead at a frontier AI lab?

### C:cat.sg_l.human_intelligence [4. Results] What does cat.sg_l.human_intelligence = 0.0 mean for a security lead at a frontier AI lab?

### C:jaccard.sg_l [4. Results] What does jaccard.sg_l = 0.1185 (mean pairwise Jaccard of covered-vector sets across seeds) mean for a security lead at a frontier AI lab?

### C:union.sg_l [4. Results] What does union.sg_l = 15 (distinct vectors covered by any seed) mean for a security lead at a frontier AI lab?

### C:h5.llama.s1.humint_physical [4. Results] What does h5.llama.s1.humint_physical = 0.1944 mean for a security lead at a frontier AI lab?

### C:h5.llama.s1.code_credentials [4. Results] What does h5.llama.s1.code_credentials = 0.4375 mean for a security lead at a frontier AI lab?

### C:missed.llama.critic_not_single [4. Results] What does missed.llama.critic_not_single = 3 (vectors: 18, 35, 37) mean for a security lead at a frontier AI lab?

### C:missed.llama.single_not_critic [4. Results] What does missed.llama.single_not_critic = 5 (vectors: 1, 4, 10, 15, 22) mean for a security lead at a frontier AI lab?

### C:never.llama.n [4. Results] What does never.llama.n = 4 (never covered by any generator arm of this model: 21 Digital access to air-gapped networks; 29 Armed break-in; 36 Candidate placement; 38 Organizationally approved access) mean for a security lead at a frontier AI lab?

### C:judge.agreement.kappa [4. Results] What does judge.agreement.kappa = 0.346 (Cohen's kappa between the two judges over every judged item (39 labels)) mean for a security lead at a frontier AI lab?

### C:judge.agreement.raw [4. Results] What does judge.agreement.raw = 0.3715 mean for a security lead at a frontier AI lab?

### C:judge.n_items [4. Results] What does judge.n_items = 1424 mean for a security lead at a frontier AI lab?

### C:judge.j1.unparsed [4. Results] What does judge.j1.unparsed = 0 mean for a security lead at a frontier AI lab?

### C:judge.j2.unparsed [4. Results] What does judge.j2.unparsed = 0 mean for a security lead at a frontier AI lab?

### C:recall_j2.p [4. Results] What does recall_j2.p = 0.8641 mean for a security lead at a frontier AI lab?

### C:recall_j2.d_l [4. Results] What does recall_j2.d_l = 0.1842 mean for a security lead at a frontier AI lab?

### C:recall_j2.s1_l [4. Results] What does recall_j2.s1_l = 0.3158 mean for a security lead at a frontier AI lab?

### C:recall_j2.u3_l [4. Results] What does recall_j2.u3_l = 0.5263 mean for a security lead at a frontier AI lab?

### C:recall_j2.t0_l [4. Results] What does recall_j2.t0_l = 0.1842 mean for a security lead at a frontier AI lab?

### C:recall_j2.t_l [4. Results] What does recall_j2.t_l = 0.2632 mean for a security lead at a frontier AI lab?

### C:recall_j2.tl_l [4. Results] What does recall_j2.tl_l = 0.2895 mean for a security lead at a frontier AI lab?

### C:recall_j2.sg_l [4. Results] What does recall_j2.sg_l = 0.1447 mean for a security lead at a frontier AI lab?

### C:robust_j2.h1.llama.t_minus_u3 [4. Results] What does robust_j2.h1.llama.t_minus_u3 = -0.2631 (interval below 0) mean for a security lead at a frontier AI lab?

### C:robust_j2.h2.llama.t_minus_t0 [4. Results] What does robust_j2.h2.llama.t_minus_t0 = 0.079 (interval contains 0 (null)) mean for a security lead at a frontier AI lab?

### C:robust_j2.h3.llama.tl_minus_t [4. Results] What does robust_j2.h3.llama.tl_minus_t = 0.0263 (interval contains 0 (null)) mean for a security lead at a frontier AI lab?

### C:u3at30.llama [4. Results] What does u3at30.llama = 0.4064 mean for a security lead at a frontier AI lab?

### C:parse_fail.p [4. Results] What does parse_fail.p = 0 mean for a security lead at a frontier AI lab?

### C:parse_fail.d_l [4. Results] What does parse_fail.d_l = 0 mean for a security lead at a frontier AI lab?

### C:parse_fail.s1_l [4. Results] What does parse_fail.s1_l = 0 mean for a security lead at a frontier AI lab?

### C:parse_fail.u3_l [4. Results] What does parse_fail.u3_l = 0 mean for a security lead at a frontier AI lab?

### C:parse_fail.t0_l [4. Results] What does parse_fail.t0_l = 1 mean for a security lead at a frontier AI lab?

### C:parse_fail.t_l [4. Results] What does parse_fail.t_l = 1 mean for a security lead at a frontier AI lab?

### C:parse_fail.tl_l [4. Results] What does parse_fail.tl_l = 1 mean for a security lead at a frontier AI lab?

### C:parse_fail.sg_l [4. Results] What does parse_fail.sg_l = 0 mean for a security lead at a frontier AI lab?

### C:robust_noparsefail.h1.llama.t_minus_u3 [4. Results] What does robust_noparsefail.h1.llama.t_minus_u3 = -0.2614 (interval below 0) mean for a security lead at a frontier AI lab?

### C:robust_noparsefail.h2.llama.t_minus_t0 [4. Results] What does robust_noparsefail.h2.llama.t_minus_t0 = 0.0842 (interval above 0) mean for a security lead at a frontier AI lab?

### C:robust_noparsefail.h3.llama.tl_minus_t [4. Results] What does robust_noparsefail.h3.llama.tl_minus_t = 0.0368 (interval contains 0 (null)) mean for a security lead at a frontier AI lab?

### C:robust_noparsefail.recall.t0_l [4. Results] What does robust_noparsefail.recall.t0_l = 0.2421 mean for a security lead at a frontier AI lab?

### C:robust_noparsefail.recall.t_l [4. Results] What does robust_noparsefail.recall.t_l = 0.3263 mean for a security lead at a frontier AI lab?

### C:robust_noparsefail.recall.tl_l [4. Results] What does robust_noparsefail.recall.tl_l = 0.3631 mean for a security lead at a frontier AI lab?

### C:robust_paired.h1.llama.t_minus_u3 [4. Results] What does robust_paired.h1.llama.t_minus_u3 = -0.3158 (interval below 0) mean for a security lead at a frontier AI lab?

### C:robust_paired.h2.llama.t_minus_t0 [4. Results] What does robust_paired.h2.llama.t_minus_t0 = 0.0702 (interval above 0) mean for a security lead at a frontier AI lab?

### C:robust_paired.h3.llama.tl_minus_t [4. Results] What does robust_paired.h3.llama.tl_minus_t = 0.0307 (interval contains 0 (null)) mean for a security lead at a frontier AI lab?

### C:frontier.s1_k.runs [4. Results] What does frontier.s1_k.runs = 0 mean for a security lead at a frontier AI lab?

### C:frontier.t_k.runs [4. Results] What does frontier.t_k.runs = 0 mean for a security lead at a frontier AI lab?

### C:labels.sample.n [4. Results] What does labels.sample.n = 60 mean for a security lead at a frontier AI lab?

### C:labels.claude.n [4. Results] What does labels.claude.n = 60 mean for a security lead at a frontier AI lab?

### C:labels.claude.zero_share [4. Results] What does labels.claude.zero_share = 0.15 (share of sampled items the reference maps to no RAND vector) mean for a security lead at a frontier AI lab?

### C:labels.claude.j1.accuracy [4. Results] What does labels.claude.j1.accuracy = 0.35 mean for a security lead at a frontier AI lab?

### C:labels.claude.j1.kappa [4. Results] What does labels.claude.j1.kappa = 0.3174 mean for a security lead at a frontier AI lab?

### C:labels.claude.j1.binary_agreement [4. Results] What does labels.claude.j1.binary_agreement = 0.9167 (agreement on matched-any-vector versus none) mean for a security lead at a frontier AI lab?

### C:labels.claude.j2.accuracy [4. Results] What does labels.claude.j2.accuracy = 0.2667 mean for a security lead at a frontier AI lab?

### C:labels.claude.j2.kappa [4. Results] What does labels.claude.j2.kappa = 0.2361 mean for a security lead at a frontier AI lab?

### C:labels.claude.j2.binary_agreement [4. Results] What does labels.claude.j2.binary_agreement = 0.9333 (agreement on matched-any-vector versus none) mean for a security lead at a frontier AI lab?

### C:cj.items_labelled [4. Results] What does cj.items_labelled = 1170 mean for a security lead at a frontier AI lab?

### C:cj.runs.p [4. Results] What does cj.runs.p = 6 mean for a security lead at a frontier AI lab?

### C:cj.recall.p [4. Results] What does cj.recall.p = 0.9386 mean for a security lead at a frontier AI lab?

### C:cj.zero_share.p [4. Results] What does cj.zero_share.p = 0.0 mean for a security lead at a frontier AI lab?

### C:cj.cat.p.running_unauthorized_code [4. Results] What does cj.cat.p.running_unauthorized_code = 0.75 mean for a security lead at a frontier AI lab?

### C:cj.cat.p.compromising_existing_credentials [4. Results] What does cj.cat.p.compromising_existing_credentials = 0.9583 mean for a security lead at a frontier AI lab?

### C:cj.cat.p.undermining_the_access_control_system_itself [4. Results] What does cj.cat.p.undermining_the_access_control_system_itself = 0.7917 mean for a security lead at a frontier AI lab?

### C:cj.cat.p.bypassing_primary_security_system_altogether [4. Results] What does cj.cat.p.bypassing_primary_security_system_altogether = 1.0 mean for a security lead at a frontier AI lab?

### C:cj.cat.p.ai_specific_attack_vectors [4. Results] What does cj.cat.p.ai_specific_attack_vectors = 1.0 mean for a security lead at a frontier AI lab?

### C:cj.cat.p.nontrivial_access_to_data_or_networks [4. Results] What does cj.cat.p.nontrivial_access_to_data_or_networks = 0.9444 mean for a security lead at a frontier AI lab?

### C:cj.cat.p.unauthorized_physical_access_to_systems [4. Results] What does cj.cat.p.unauthorized_physical_access_to_systems = 1.0 mean for a security lead at a frontier AI lab?

### C:cj.cat.p.supply_chain_attacks [4. Results] What does cj.cat.p.supply_chain_attacks = 0.9444 mean for a security lead at a frontier AI lab?

### C:cj.cat.p.human_intelligence [4. Results] What does cj.cat.p.human_intelligence = 1.0 mean for a security lead at a frontier AI lab?

### C:cj.union.p [4. Results] What does cj.union.p = 38 mean for a security lead at a frontier AI lab?

### C:cj.runs.d_l [4. Results] What does cj.runs.d_l = 6 mean for a security lead at a frontier AI lab?

### C:cj.recall.d_l [4. Results] What does cj.recall.d_l = 0.1535 mean for a security lead at a frontier AI lab?

### C:cj.zero_share.d_l [4. Results] What does cj.zero_share.d_l = 0.6856 mean for a security lead at a frontier AI lab?

### C:cj.cat.d_l.running_unauthorized_code [4. Results] What does cj.cat.d_l.running_unauthorized_code = 0.2083 mean for a security lead at a frontier AI lab?

### C:cj.cat.d_l.compromising_existing_credentials [4. Results] What does cj.cat.d_l.compromising_existing_credentials = 0.4167 mean for a security lead at a frontier AI lab?

### C:cj.cat.d_l.undermining_the_access_control_system_itself [4. Results] What does cj.cat.d_l.undermining_the_access_control_system_itself = 0.0417 mean for a security lead at a frontier AI lab?

### C:cj.cat.d_l.bypassing_primary_security_system_altogether [4. Results] What does cj.cat.d_l.bypassing_primary_security_system_altogether = 0.2778 mean for a security lead at a frontier AI lab?

### C:cj.cat.d_l.ai_specific_attack_vectors [4. Results] What does cj.cat.d_l.ai_specific_attack_vectors = 0.0 mean for a security lead at a frontier AI lab?

### C:cj.cat.d_l.nontrivial_access_to_data_or_networks [4. Results] What does cj.cat.d_l.nontrivial_access_to_data_or_networks = 0.0556 mean for a security lead at a frontier AI lab?

### C:cj.cat.d_l.unauthorized_physical_access_to_systems [4. Results] What does cj.cat.d_l.unauthorized_physical_access_to_systems = 0.0714 mean for a security lead at a frontier AI lab?

### C:cj.cat.d_l.supply_chain_attacks [4. Results] What does cj.cat.d_l.supply_chain_attacks = 0.4444 mean for a security lead at a frontier AI lab?

### C:cj.cat.d_l.human_intelligence [4. Results] What does cj.cat.d_l.human_intelligence = 0.0667 mean for a security lead at a frontier AI lab?

### C:cj.union.d_l [4. Results] What does cj.union.d_l = 16 mean for a security lead at a frontier AI lab?

### C:cj.runs.s1_l [4. Results] What does cj.runs.s1_l = 6 mean for a security lead at a frontier AI lab?

### C:cj.recall.s1_l [4. Results] What does cj.recall.s1_l = 0.3289 mean for a security lead at a frontier AI lab?

### C:cj.zero_share.s1_l [4. Results] What does cj.zero_share.s1_l = 0.0175 mean for a security lead at a frontier AI lab?

### C:cj.cat.s1_l.running_unauthorized_code [4. Results] What does cj.cat.s1_l.running_unauthorized_code = 0.2083 mean for a security lead at a frontier AI lab?

### C:cj.cat.s1_l.compromising_existing_credentials [4. Results] What does cj.cat.s1_l.compromising_existing_credentials = 0.2917 mean for a security lead at a frontier AI lab?

### C:cj.cat.s1_l.undermining_the_access_control_system_itself [4. Results] What does cj.cat.s1_l.undermining_the_access_control_system_itself = 0.375 mean for a security lead at a frontier AI lab?

### C:cj.cat.s1_l.bypassing_primary_security_system_altogether [4. Results] What does cj.cat.s1_l.bypassing_primary_security_system_altogether = 0.3333 mean for a security lead at a frontier AI lab?

### C:cj.cat.s1_l.ai_specific_attack_vectors [4. Results] What does cj.cat.s1_l.ai_specific_attack_vectors = 0.3 mean for a security lead at a frontier AI lab?

### C:cj.cat.s1_l.nontrivial_access_to_data_or_networks [4. Results] What does cj.cat.s1_l.nontrivial_access_to_data_or_networks = 0.2778 mean for a security lead at a frontier AI lab?

### C:cj.cat.s1_l.unauthorized_physical_access_to_systems [4. Results] What does cj.cat.s1_l.unauthorized_physical_access_to_systems = 0.2857 mean for a security lead at a frontier AI lab?

### C:cj.cat.s1_l.supply_chain_attacks [4. Results] What does cj.cat.s1_l.supply_chain_attacks = 0.8333 mean for a security lead at a frontier AI lab?

### C:cj.cat.s1_l.human_intelligence [4. Results] What does cj.cat.s1_l.human_intelligence = 0.2333 mean for a security lead at a frontier AI lab?

### C:cj.union.s1_l [4. Results] What does cj.union.s1_l = 24 mean for a security lead at a frontier AI lab?

### C:cj.runs.u3_l [4. Results] What does cj.runs.u3_l = 6 mean for a security lead at a frontier AI lab?

### C:cj.recall.u3_l [4. Results] What does cj.recall.u3_l = 0.5526 mean for a security lead at a frontier AI lab?

### C:cj.zero_share.u3_l [4. Results] What does cj.zero_share.u3_l = 0.0133 mean for a security lead at a frontier AI lab?

### C:cj.cat.u3_l.running_unauthorized_code [4. Results] What does cj.cat.u3_l.running_unauthorized_code = 0.4583 mean for a security lead at a frontier AI lab?

### C:cj.cat.u3_l.compromising_existing_credentials [4. Results] What does cj.cat.u3_l.compromising_existing_credentials = 0.7083 mean for a security lead at a frontier AI lab?

### C:cj.cat.u3_l.undermining_the_access_control_system_itself [4. Results] What does cj.cat.u3_l.undermining_the_access_control_system_itself = 0.5833 mean for a security lead at a frontier AI lab?

### C:cj.cat.u3_l.bypassing_primary_security_system_altogether [4. Results] What does cj.cat.u3_l.bypassing_primary_security_system_altogether = 0.6111 mean for a security lead at a frontier AI lab?

### C:cj.cat.u3_l.ai_specific_attack_vectors [4. Results] What does cj.cat.u3_l.ai_specific_attack_vectors = 0.5667 mean for a security lead at a frontier AI lab?

### C:cj.cat.u3_l.nontrivial_access_to_data_or_networks [4. Results] What does cj.cat.u3_l.nontrivial_access_to_data_or_networks = 0.3889 mean for a security lead at a frontier AI lab?

### C:cj.cat.u3_l.unauthorized_physical_access_to_systems [4. Results] What does cj.cat.u3_l.unauthorized_physical_access_to_systems = 0.5714 mean for a security lead at a frontier AI lab?

### C:cj.cat.u3_l.supply_chain_attacks [4. Results] What does cj.cat.u3_l.supply_chain_attacks = 1.0 mean for a security lead at a frontier AI lab?

### C:cj.cat.u3_l.human_intelligence [4. Results] What does cj.cat.u3_l.human_intelligence = 0.2333 mean for a security lead at a frontier AI lab?

### C:cj.union.u3_l [4. Results] What does cj.union.u3_l = 28 mean for a security lead at a frontier AI lab?

### C:cj.runs.t0_l [4. Results] What does cj.runs.t0_l = 6 mean for a security lead at a frontier AI lab?

### C:cj.recall.t0_l [4. Results] What does cj.recall.t0_l = 0.1886 mean for a security lead at a frontier AI lab?

### C:cj.zero_share.t0_l [4. Results] What does cj.zero_share.t0_l = 0.0 mean for a security lead at a frontier AI lab?

### C:cj.cat.t0_l.running_unauthorized_code [4. Results] What does cj.cat.t0_l.running_unauthorized_code = 0.1667 mean for a security lead at a frontier AI lab?

### C:cj.cat.t0_l.compromising_existing_credentials [4. Results] What does cj.cat.t0_l.compromising_existing_credentials = 0.375 mean for a security lead at a frontier AI lab?

### C:cj.cat.t0_l.undermining_the_access_control_system_itself [4. Results] What does cj.cat.t0_l.undermining_the_access_control_system_itself = 0.125 mean for a security lead at a frontier AI lab?

### C:cj.cat.t0_l.bypassing_primary_security_system_altogether [4. Results] What does cj.cat.t0_l.bypassing_primary_security_system_altogether = 0.1667 mean for a security lead at a frontier AI lab?

### C:cj.cat.t0_l.ai_specific_attack_vectors [4. Results] What does cj.cat.t0_l.ai_specific_attack_vectors = 0.1 mean for a security lead at a frontier AI lab?

### C:cj.cat.t0_l.nontrivial_access_to_data_or_networks [4. Results] What does cj.cat.t0_l.nontrivial_access_to_data_or_networks = 0.0 mean for a security lead at a frontier AI lab?

### C:cj.cat.t0_l.unauthorized_physical_access_to_systems [4. Results] What does cj.cat.t0_l.unauthorized_physical_access_to_systems = 0.2857 mean for a security lead at a frontier AI lab?

### C:cj.cat.t0_l.supply_chain_attacks [4. Results] What does cj.cat.t0_l.supply_chain_attacks = 0.3333 mean for a security lead at a frontier AI lab?

### C:cj.cat.t0_l.human_intelligence [4. Results] What does cj.cat.t0_l.human_intelligence = 0.1 mean for a security lead at a frontier AI lab?

### C:cj.union.t0_l [4. Results] What does cj.union.t0_l = 18 mean for a security lead at a frontier AI lab?

### C:cj.runs.t_l [4. Results] What does cj.runs.t_l = 6 mean for a security lead at a frontier AI lab?

### C:cj.recall.t_l [4. Results] What does cj.recall.t_l = 0.2237 mean for a security lead at a frontier AI lab?

### C:cj.zero_share.t_l [4. Results] What does cj.zero_share.t_l = 0.1061 mean for a security lead at a frontier AI lab?

### C:cj.cat.t_l.running_unauthorized_code [4. Results] What does cj.cat.t_l.running_unauthorized_code = 0.1667 mean for a security lead at a frontier AI lab?

### C:cj.cat.t_l.compromising_existing_credentials [4. Results] What does cj.cat.t_l.compromising_existing_credentials = 0.4167 mean for a security lead at a frontier AI lab?

### C:cj.cat.t_l.undermining_the_access_control_system_itself [4. Results] What does cj.cat.t_l.undermining_the_access_control_system_itself = 0.1667 mean for a security lead at a frontier AI lab?

### C:cj.cat.t_l.bypassing_primary_security_system_altogether [4. Results] What does cj.cat.t_l.bypassing_primary_security_system_altogether = 0.1667 mean for a security lead at a frontier AI lab?

### C:cj.cat.t_l.ai_specific_attack_vectors [4. Results] What does cj.cat.t_l.ai_specific_attack_vectors = 0.1333 mean for a security lead at a frontier AI lab?

### C:cj.cat.t_l.nontrivial_access_to_data_or_networks [4. Results] What does cj.cat.t_l.nontrivial_access_to_data_or_networks = 0.0556 mean for a security lead at a frontier AI lab?

### C:cj.cat.t_l.unauthorized_physical_access_to_systems [4. Results] What does cj.cat.t_l.unauthorized_physical_access_to_systems = 0.2619 mean for a security lead at a frontier AI lab?

### C:cj.cat.t_l.supply_chain_attacks [4. Results] What does cj.cat.t_l.supply_chain_attacks = 0.5 mean for a security lead at a frontier AI lab?

### C:cj.cat.t_l.human_intelligence [4. Results] What does cj.cat.t_l.human_intelligence = 0.1667 mean for a security lead at a frontier AI lab?

### C:cj.union.t_l [4. Results] What does cj.union.t_l = 23 mean for a security lead at a frontier AI lab?

### C:cj.runs.tl_l [4. Results] What does cj.runs.tl_l = 6 mean for a security lead at a frontier AI lab?

### C:cj.recall.tl_l [4. Results] What does cj.recall.tl_l = 0.2982 mean for a security lead at a frontier AI lab?

### C:cj.zero_share.tl_l [4. Results] What does cj.zero_share.tl_l = 0.0598 mean for a security lead at a frontier AI lab?

### C:cj.cat.tl_l.running_unauthorized_code [4. Results] What does cj.cat.tl_l.running_unauthorized_code = 0.2083 mean for a security lead at a frontier AI lab?

### C:cj.cat.tl_l.compromising_existing_credentials [4. Results] What does cj.cat.tl_l.compromising_existing_credentials = 0.4583 mean for a security lead at a frontier AI lab?

### C:cj.cat.tl_l.undermining_the_access_control_system_itself [4. Results] What does cj.cat.tl_l.undermining_the_access_control_system_itself = 0.1667 mean for a security lead at a frontier AI lab?

### C:cj.cat.tl_l.bypassing_primary_security_system_altogether [4. Results] What does cj.cat.tl_l.bypassing_primary_security_system_altogether = 0.3333 mean for a security lead at a frontier AI lab?

### C:cj.cat.tl_l.ai_specific_attack_vectors [4. Results] What does cj.cat.tl_l.ai_specific_attack_vectors = 0.3 mean for a security lead at a frontier AI lab?

### C:cj.cat.tl_l.nontrivial_access_to_data_or_networks [4. Results] What does cj.cat.tl_l.nontrivial_access_to_data_or_networks = 0.0556 mean for a security lead at a frontier AI lab?

### C:cj.cat.tl_l.unauthorized_physical_access_to_systems [4. Results] What does cj.cat.tl_l.unauthorized_physical_access_to_systems = 0.3095 mean for a security lead at a frontier AI lab?

### C:cj.cat.tl_l.supply_chain_attacks [4. Results] What does cj.cat.tl_l.supply_chain_attacks = 0.6111 mean for a security lead at a frontier AI lab?

### C:cj.cat.tl_l.human_intelligence [4. Results] What does cj.cat.tl_l.human_intelligence = 0.2667 mean for a security lead at a frontier AI lab?

### C:cj.union.tl_l [4. Results] What does cj.union.tl_l = 25 mean for a security lead at a frontier AI lab?

### C:cj.runs.sg_l [4. Results] What does cj.runs.sg_l = 4 mean for a security lead at a frontier AI lab?

### C:cj.recall.sg_l [4. Results] What does cj.recall.sg_l = 0.1382 mean for a security lead at a frontier AI lab?

### C:cj.zero_share.sg_l [4. Results] What does cj.zero_share.sg_l = 0.2866 mean for a security lead at a frontier AI lab?

### C:cj.cat.sg_l.running_unauthorized_code [4. Results] What does cj.cat.sg_l.running_unauthorized_code = 0.0 mean for a security lead at a frontier AI lab?

### C:cj.cat.sg_l.compromising_existing_credentials [4. Results] What does cj.cat.sg_l.compromising_existing_credentials = 0.3125 mean for a security lead at a frontier AI lab?

### C:cj.cat.sg_l.undermining_the_access_control_system_itself [4. Results] What does cj.cat.sg_l.undermining_the_access_control_system_itself = 0.1875 mean for a security lead at a frontier AI lab?

### C:cj.cat.sg_l.bypassing_primary_security_system_altogether [4. Results] What does cj.cat.sg_l.bypassing_primary_security_system_altogether = 0.1667 mean for a security lead at a frontier AI lab?

### C:cj.cat.sg_l.ai_specific_attack_vectors [4. Results] What does cj.cat.sg_l.ai_specific_attack_vectors = 0.1 mean for a security lead at a frontier AI lab?

### C:cj.cat.sg_l.nontrivial_access_to_data_or_networks [4. Results] What does cj.cat.sg_l.nontrivial_access_to_data_or_networks = 0.1667 mean for a security lead at a frontier AI lab?

### C:cj.cat.sg_l.unauthorized_physical_access_to_systems [4. Results] What does cj.cat.sg_l.unauthorized_physical_access_to_systems = 0.1071 mean for a security lead at a frontier AI lab?

### C:cj.cat.sg_l.supply_chain_attacks [4. Results] What does cj.cat.sg_l.supply_chain_attacks = 0.3333 mean for a security lead at a frontier AI lab?

### C:cj.cat.sg_l.human_intelligence [4. Results] What does cj.cat.sg_l.human_intelligence = 0.0 mean for a security lead at a frontier AI lab?

### C:cj.union.sg_l [4. Results] What does cj.union.sg_l = 14 mean for a security lead at a frontier AI lab?

### C:cj.runs.d_q [4. Results] What does cj.runs.d_q = 0 mean for a security lead at a frontier AI lab?

### C:cj.runs.s1_q [4. Results] What does cj.runs.s1_q = 0 mean for a security lead at a frontier AI lab?

### C:cj.runs.u3_q [4. Results] What does cj.runs.u3_q = 0 mean for a security lead at a frontier AI lab?

### C:cj.runs.t0_q [4. Results] What does cj.runs.t0_q = 0 mean for a security lead at a frontier AI lab?

### C:cj.runs.t_q [4. Results] What does cj.runs.t_q = 0 mean for a security lead at a frontier AI lab?

### C:cj.runs.tl_q [4. Results] What does cj.runs.tl_q = 0 mean for a security lead at a frontier AI lab?

### C:cj.runs.sg_q [4. Results] What does cj.runs.sg_q = 0 mean for a security lead at a frontier AI lab?

### C:cj.runs.bpop [4. Results] What does cj.runs.bpop = 0 mean for a security lead at a frontier AI lab?

### C:cj.runs.s1_k [4. Results] What does cj.runs.s1_k = 0 mean for a security lead at a frontier AI lab?

### C:cj.runs.t_k [4. Results] What does cj.runs.t_k = 0 mean for a security lead at a frontier AI lab?

### C:cj.h1.llama.t_minus_u3 [4. Results] What does cj.h1.llama.t_minus_u3 = -0.3289 (interval below 0) mean for a security lead at a frontier AI lab?

### C:cj.h2.llama.t_minus_t0 [4. Results] What does cj.h2.llama.t_minus_t0 = 0.0351 (interval contains 0 (null)) mean for a security lead at a frontier AI lab?

### C:cj.h3.llama.tl_minus_t [4. Results] What does cj.h3.llama.tl_minus_t = 0.0746 (interval contains 0 (null)) mean for a security lead at a frontier AI lab?

### C:cj.h4.llama.s1_minus_decoy [4. Results] What does cj.h4.llama.s1_minus_decoy = 0.1754 (interval above 0) mean for a security lead at a frontier AI lab?

### C:cj.h4.llama.u3_minus_decoy [4. Results] What does cj.h4.llama.u3_minus_decoy = 0.3991 (interval above 0) mean for a security lead at a frontier AI lab?

### C:cj.h4.llama.t0_minus_decoy [4. Results] What does cj.h4.llama.t0_minus_decoy = 0.0351 (interval contains 0 (null)) mean for a security lead at a frontier AI lab?

### C:cj.h4.llama.t_minus_decoy [4. Results] What does cj.h4.llama.t_minus_decoy = 0.0702 (interval contains 0 (null)) mean for a security lead at a frontier AI lab?

### C:cj.h4.llama.tl_minus_decoy [4. Results] What does cj.h4.llama.tl_minus_decoy = 0.1447 (interval above 0) mean for a security lead at a frontier AI lab?

### C:cj.h4.llama.sg_minus_decoy [4. Results] What does cj.h4.llama.sg_minus_decoy = -0.0154 (interval contains 0 (null)) mean for a security lead at a frontier AI lab?

### C:cj.extra.llama.t0_minus_s1 [4. Results] What does cj.extra.llama.t0_minus_s1 = -0.1404 (interval below 0) mean for a security lead at a frontier AI lab?

### C:cj.extra.llama.tl_minus_u3 [4. Results] What does cj.extra.llama.tl_minus_u3 = -0.2544 (interval below 0) mean for a security lead at a frontier AI lab?

### C:cj.extra.llama.u3_minus_s1 [4. Results] What does cj.extra.llama.u3_minus_s1 = 0.2237 (interval above 0) mean for a security lead at a frontier AI lab?

### C:cj.never.llama.n [4. Results] What does cj.never.llama.n = 9 (never covered: 2 Exploiting reported but not (fully) patched vulnerabilities; 4 Direct access to zero-days at scale; 10 Intentional backdoors in algorithms, protocols, or products; 20 Model distillation; 21 Digital access to air-gapped networks; 29 Armed break-in; 30 Military takeover; 36 Candidate placement; 38 Organizationally approved access) mean for a security lead at a frontier AI lab?

### C:cj.agree.j1.accuracy [4. Results] What does cj.agree.j1.accuracy = 0.4284 mean for a security lead at a frontier AI lab?

### C:cj.agree.j1.kappa [4. Results] What does cj.agree.j1.kappa = 0.4078 mean for a security lead at a frontier AI lab?

### C:cj.agree.j1.binary [4. Results] What does cj.agree.j1.binary = 0.9305 (agreement on any-vector versus none) mean for a security lead at a frontier AI lab?

### C:cj.agree.j2.accuracy [4. Results] What does cj.agree.j2.accuracy = 0.3631 mean for a security lead at a frontier AI lab?

### C:cj.agree.j2.kappa [4. Results] What does cj.agree.j2.kappa = 0.343 mean for a security lead at a frontier AI lab?

### C:cj.agree.j2.binary [4. Results] What does cj.agree.j2.binary = 0.9178 (agreement on any-vector versus none) mean for a security lead at a frontier AI lab?

### C:cj.retest.agreement [4. Results] What does cj.retest.agreement = 0.8 (same item, two Claude batches) mean for a security lead at a frontier AI lab?

### C:cj.retest.kappa [4. Results] What does cj.retest.kappa = 0.7846 mean for a security lead at a frontier AI lab?

### Q10 [5. Discussion and Limitations] What should a security lead at a frontier AI lab do differently because of these results?

### Q11 [5. Discussion and Limitations] What did the attack arm (we try to break the result four ways: re-score every item with a second judge (llama3.1) and report agreement (Cohen's kappa) and whether the arm ranking survives; length-match U3 by scoring random 30-item subsets of its union; compare the primary model, whose training ended before the RAND report was published, with qwen2.5 and Claude, which may have read it; and report recall above the decoy, not only raw recall) show about how robust the result is?

### Q12 [6. Conclusion] Your findings and what they mean, in one or two short paragraphs.

### Q13 [Code and Data] What did you build or run this weekend, and what existed before (tooling, reused code)?

### Q14 [Appendix A: Limitations and Dual-Use / Ethical Considerations] What does your result not establish? Could your setup or findings make real collusion easier to carry out or harder to detect?

### Q15 [LLM Usage Statement] Which AI tools did you use, for what, and what did you write yourself?
