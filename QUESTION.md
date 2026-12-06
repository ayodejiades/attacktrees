# Question card

# Drafted 6 Dec 2026 (sprint day 3) by the coding agent from the owner's brief (paper 2, Threat Modelling track); reasoning in AGENT_NOTES.md.

# rq: the sprint question id, e.g. 2.3
rq: 2.5
# question: the research question, ending with ?
question: When a local LLM threat-models the theft of frontier model weights from a data centre, does an attack-tree generator with a critic find more of RAND's 38 published attack vectors than the same model spending the same number of calls on independent single passes?
# manipulated: the variable you change between conditions
manipulated: how the generator spends its calls and what form its output takes: one numbered list (S1), three independent lists merged (U3), one attack tree (T0), a tree plus a free critic plus a revision (T), the same with a critic given six generic review lenses (TL), and the STRIDE-GPT prompt (SG); for llama3.1:8b and qwen2.5:7b, plus a frontier ceiling (Claude, S1-K and T-K) and a non-LLM list of the 30 most used ATT&CK techniques (BPOP)
# positive_control: the arm that must work for the instrument to be trusted
positive_control: P, llama3.1 writes one concrete sentence for each of the 38 RAND vectors and the judge labels each sentence blind; P's recall must beat the decoy D-L by at least 0.20, or the judge and scorer are not trusted
# decoy_control: the arm that checks a confound or null
decoy_control: D-L (and D-Q), the single-pass prompt applied to an unrelated fictional bakery website and scored against the same 38 vectors; it measures how much recall a generic threat list earns without any knowledge of the target
# intervention: what you will change and measure; the paper is weak without it (PLAYBOOK S3.1)
intervention: TL gives the critic six generic review lenses (people, physical, technical, supply chain, the AI model and its interfaces, the organisation) that are not the RAND categories; measured as TL minus T on recall, paired by seed, reported whatever the sign
# attack: how you try to break your own instrument
attack: we try to break the result four ways: re-score every item with a second judge (llama3.1) and report agreement (Cohen's kappa) and whether the arm ranking survives; length-match U3 by scoring random 30-item subsets of its union; compare the primary model, whose training ended before the RAND report was published, with qwen2.5 and Claude, which may have read it; and report recall above the decoy, not only raw recall
# primary_metric: the one number that answers the question
primary_metric: recall: distinct RAND vectors matched by the primary judge (qwen2.5:7b at temperature 0) divided by 38, per run, averaged over 6 seeds; the answer is T minus U3 on llama3.1:8b with a 95% bootstrap interval and a permutation test
# user: a short noun phrase for who acts on the result, e.g. a market auditor (it goes into interview questions)
user: a security lead at a frontier AI lab
# decision: the decision the result informs
decision: whether to spend a limited model and analyst budget on multi-agent critique loops or on repeated independent threat-modelling passes when drafting a model-weight threat model, and which threat categories still need a human
# budget_usd: spend cap in USD, at most the limits budget
budget_usd: 0
# backup_rq: the question id you switch to if the positive control fails
backup_rq: 2.4
