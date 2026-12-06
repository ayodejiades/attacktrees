# Submission

## Project title

Evaluating Self-Critique Loops in Automated Attack-Tree Generation

## Project summary

Agent frameworks for automated threat modeling often pair an attack-tree generator with a critic to catch missing threats. We test whether a generator–critic loop recovers more of RAND's 38 frontier model-weight theft vectors than independent single passes under equal call budgets. Two local models (llama3.1:8b, predating the final RAND report, and qwen2.5:7b) threat-modeled a fictional AI lab, scored by local judges and re-checked by Claude Opus 5.5 (validated between a 0.80 positive control and a 0.27 bakery decoy floor). At three calls, llama3.1:8b's critic tree reached 0.27 recall versus 0.59 for three merged single passes (-0.32 [-0.44, -0.22], Holm-adjusted p = 0.0042), a deficit replicated across judges (Claude judge: 0.55 versus 0.22), qwen2.5:7b (-0.27), and frontier scale (Claude -0.10). Matching lists to critic-tree length erased the gap (-0.00 [-0.03, 0.03]): self-critique loses on output volume, not quality. Under small budgets, independent passes beat critic loops, with unreached vectors requiring human analysts.

Words: 151/250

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

checked (sha256 02bb12e40253)

## Before you press submit

- [ ] Read this file against the paper once more.
- [ ] Confirm the Google Doc is shared as "Anyone with the link: Viewer".
- [ ] Confirm the code and preregistration links open in a private window.
- [ ] Upload the PDF if the form asks for one.
- [ ] Submit on the sprint form yourself. This tool does not submit anything.
