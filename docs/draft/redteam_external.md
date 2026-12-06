Below are five new attacks in REDTEAM.md format, then the voice audit. None of them repeats A1–A13. I've set every Status to `limited` because the paper as it stands doesn't answer any of them. The attacks that existing data can settle could move to `fixed` once you run the check in their Response.

```
### N1: Is the decoy floor matched to U3's item count, or does a three-run merged bakery list also reach ~0.5?
Status: limited
Response: U3 merges three runs (87.7 items), but it is compared with one bakery run (about 29 items). With a judge that gives every item one vector, more generic security items reach more distinct vectors, even from a bakery. So "U3 beats the decoy by 0.32" and Discussion's "recall above the decoy" check do not test the same thing. Merge three D-L seeds the way U3 is merged and report U3 minus the merged decoy. This uses existing runs and needs no new calls.

### N2: Discussion says the merged lists were "cut to the critic tree's length", but Results cuts them to 30 items while the critic tree has 17. At 17 items, does the gap survive or reverse?
Status: limited
Response: At 30 items the gap shrinks from -0.32 to -0.13. The critic tree is the denser format (0.63 vectors per item against 0.47 for a list). If the gap closes or flips at 17 items, the headline finding is "the tree prompt makes llama3.1 write fewer items", not "critique loses to sampling", and the title and abstract need to say that. Rerun the subset analysis at the tree's per-seed item count, and correct the Discussion sentence either way.

### N3: Does the 30-item cap stop the revision from adding branches, so the critic can only swap leaves while U3 can emit 90?
Status: limited
Response: The revision call is capped at 30 items, like every other list or tree. qwen2.5 trees already average 28.3 leaves, so its critic has about two free slots. That alone could produce the null on H2/H3 for qwen2.5 and part of its gap. The design matches calls but gives U3 three times the item budget. Either rerun T and TL with the cap raised to the U3 budget (local, cheap), or state in the abstract and Methods that the cap binds the revision.

### N4: Do the judges favour their own generator, given that qwen2.5 judges qwen2.5's lists and Claude judges Claude's ceiling arms?
Status: limited
Response: The primary judge is also the second generator, the second judge is the primary generator, and in D2 Claude scores its own S1-K/T-K output. Claude also refused 40 leaves of its own critic trees, and those seeds were dropped. That loss of data depends on the content, so it isn't random. Report a generator × judge agreement matrix from the existing labels, and treat the four-seed Claude critic arm as missing-not-at-random rather than a plain smaller sample.

### N5: The Claude ceiling ran through the Claude Code CLI, with its own system prompt, no temperature setting and no seed. What makes its "seeds" seeds, and why does the abstract compare 1 call with 3?
Status: limited
Response: S1-K and T-K don't share the Ollama settings in Methods (temperature 0.7, fixed seed per call), so their intervals measure repeated CLI calls under an unknown agent prompt, not seeded samples. The -0.10 in the abstract compares a 3-call loop with a 1-call list, which breaks the paper's own equal-calls rule; there is no U3-K arm. Either add U3-K or move the Claude sentence out of the abstract, and state the CLI settings that were used.
```

---

## Voice audit: what makes the paper read as generated

The rops-lint L18/L19 checks found nothing; these tells are structural. The paper also states the answer to A13 itself: the LLM Usage Statement says Claude drafted every section and the author edited it. No paragraph is marked as rewritten by a human, and there is no VOICE_SAMPLE.md to compare against.

- **"Agent frameworks for threat modelling now pair…"** (Abstract): Each sentence has the same shape, "X reached a, Y reached b, difference c [CI] (p)". It reads like claims.json turned into prose. Sentences are about the same length and none of them hedges.
- **"A security lead at a frontier AI lab…"**: It opens with an invented persona, and the persona returns in the Discussion and Conclusion. The neat setup and twist ("That comparison is easy to rig in the critic's favour") sounds like a template.
- **"We ran the comparison at equal calls."**: A short punchy sentence followed by exposition, a rhythm the paper repeats about ten times. The emphasis in "for exactly this goal" is unneeded.
- **"The main contrast is a tree with a critic…"**: One sentence lists all ten arms with uniform commas, like a catalogue.
- **"Our contributions are four."**: A stock First/Second/Third/Fourth list. "Survives a second judge, a stronger judge and length matching" is a rule-of-three that comes back almost word for word three more times.
- **"LLM threat modelling has mostly been evaluated…"**: One paper per sentence, then a "None of these…" gap sentence. This is the textbook generated related-work pattern.
- **"Outside security, intrinsic self-correction…"**: Built on "coverage, not correctness". The "X, not Y" frame recurs across the paper ("format, not…", "part of the gap, not all of it", "absences of evidence…, not evidence of no effect").
- **"What is new this weekend."**: First of many paragraphs that open with a bold-style label ("Reference system and answer key.", "Generators and arms.", "Why the loop loses.", "What no setup covers."). The structure is too regular for hand-written prose.
- **"Reference system and answer key." through "Preregistration and deviations."** (Methods): Even density, no friction, no "we first tried". "The very tree" appears here and again in 4.3.
- **"The positive control passed."** (4.1): A one-clause verdict, then numbers. Every Results subsection opens this way. "The floor every arm should be read against" is a phrase that sounds wise but adds little.
- **"At three calls each…"** (4.2): Repeats the abstract almost word for word.
- **"The trees are the denser format…"**: Long sentences stacked with brackets, followed by the "explains part of the gap, not all of it" frame.
- **"Against the tree it revises…"** (4.3): Ends on a balanced antithesis, "The critic does improve its own tree a little; the lenses do not", which restates the section heading.
- **"A single pass beats the bakery decoy…"** (4.4) and **"Single passes cover human intelligence…"** (4.5): Lists of intervals with no interpretation in between. The four-item lists of unreached vectors are repeated nearly verbatim in 4.6, 4.8, the Discussion and the Conclusion.
- **"With qwen2.5 as the generator…"** (4.6): The same template as 4.2, with only the numbers changed.
- **"Claude Opus 5.5 reached 0.50…"** (4.7): A tidy closing caveat ("they say little about what it infers…") that sounds like a model qualifying itself.
- **"The two local judges agree…"** (4.8): Leads to the aphorism "mostly find the right neighbourhood but often pick the wrong vector within it."
- **"The preregistered decision rule settles…"**: "We tried to break that result four ways… It survived each." The short dramatic closing line is a strong tell.
- **"What the security lead should do."**: Brings the persona back. A concessive turn ("The critic loop is not useless: … But…").
- **"Why the loop loses."**: Framed as "two forces", then a neat ratio ("about three times as much"). It reads as explaining the result rather than reporting it.
- **"How to evaluate such tools."**: "Two lessons… First… Second…" repeats the contributions template.
- **"At three calls each, an attack tree…"** (Conclusion): A third retelling of the abstract, ending on a stock "The next experiment is…".
- **"Collusion."** (Appendix A): Boilerplate that answers the sprint theme rather than anything in this study. It's the clearest sign of a template being filled in.

Across the whole paper: there is no "I" from a sole author, no typos, the register never changes, the same handful of phrases recur, and no paragraph is longer or messier than its neighbours.