# Submission

## Project title

Resampling Beats Critique: LLM Attack Trees with a Critic Find Fewer of RAND's Model-Weight Theft Vectors Because They Write Fewer Items

## Project summary

Agent frameworks for threat modelling now pair an attack-tree generator with a critic that looks for gaps. We ask whether, at the same number of model calls, such a loop finds more of the 38 attack vectors that RAND lists for stealing frontier model weights than independent single passes do. Two local models, llama3.1:8b (whose training data predates the final RAND report) and qwen2.5:7b, threat-modelled a fictional AI developer; local judges mapped each item to RAND's list, and Claude Opus 5.5 re-judged every item as an exploratory check. A positive control passed: lists written from the vectors reached 0.80 of them, against 0.27 for a decoy that threat-models a bakery. At three calls each, llama3.1's attack tree with a critic reached 0.27 of the vectors and three merged single passes reached 0.59, a difference of -0.32 [-0.44, -0.22] (Holm-adjusted p = 0.0042). The gap held under a second judge and under Claude (0.55 against 0.22, -0.33), and qwen2.5 showed it too (-0.27). It vanished when each merged list was cut to the critic tree's own length (-0.00 [-0.03, 0.03]): the loop loses because it writes fewer items for the same calls, not worse ones. The critic improved the tree it revised by 0.07, and generic review lenses added nothing measurable. Claude's critic loop, whose trees were full length, lost to Claude's single list (-0.10). For a security lead with a small budget, independent passes are the better use of calls, and several of RAND's vectors still need an analyst.

Words: 249/250

## Tracks

Threat Modelling (RQ 2.5)

## Team

discreet, Lagos, Nigeria

## Members

- Ayodeji Adesegun — Independent researcher

## Links

- Code: https://github.com/ayodejiades/attacktrees
- Preregistration: https://github.com/ayodejiades/attacktrees/tree/prereg-v1

## PDF

checked (sha256 73d8a40fd8d7)

## Before you press submit

- [ ] Read this file against the paper once more.
- [ ] Confirm the Google Doc is shared as "Anyone with the link: Viewer".
- [ ] Confirm the code and preregistration links open in a private window.
- [ ] Upload the PDF if the form asks for one.
- [ ] Submit on the sprint form yourself. This tool does not submit anything.
