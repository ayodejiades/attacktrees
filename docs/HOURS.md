# Hours

```
H0   Sun 06 Dec 13:50  Intake
H3   Sun 06 Dec 16:50  Question locked
H5   Sun 06 Dec 18:50  Prereg review
H6   Sun 06 Dec 19:50  Prereg frozen
H16  Mon 07 Dec 05:50  Kill switch 1: positive control
H26  Mon 07 Dec 15:50  Kill switch 2: observational freeze (AFTER DEADLINE)
H38  Tue 08 Dec 03:50  Kill switch 3: code freeze (AFTER DEADLINE)
H50  Tue 08 Dec 15:50  Red team (AFTER DEADLINE)
H60  Wed 09 Dec 01:50  PDF (AFTER DEADLINE)
H62  Wed 09 Dec 03:50  Submit (AFTER DEADLINE)
Deadline: Mon 07 Dec 12:59 Lagos · Sun 06 Dec 23:59 AoE
now: H0.3 — in "Intake" — next: "Question locked" at Sun 06 Dec 16:50
```

## Compressed plan for this project (the default 62-hour plan does not fit; written 6 Dec 14:40)

Paper 2 started at H0 = Sun 06 Dec 13:50 Lagos with about 23 hours to the deadline. Gates:

| Gate | Lagos time | What must be true |
|---|---|---|
| Question locked | Sun 14:40 | `rops-question check` passes (done) |
| Prereg frozen | Sun 15:45 | `rops-prereg freeze` tagged and pushed if the remote exists |
| Kill switch 1: positive control | Sun 16:30 | `results/positive_control.json` pass; else switch to backup RQ 2.4 |
| Kill switch 2: clock stop on the grid | Mon 01:00 | runs not finished are cut by the clock (`clock_stop` in the config) and reported as missing; never cut on an arm's own result |
| Claims and figures | Mon 02:00 | `make analyze`, `figures.py`, `rops-claims build` |
| Paper draft in the Doc | Mon 06:00 | every number traceable to `results/claims.json` |
| Red team answered | Mon 08:00 | `rops-redteam check` passes |
| Preflight 0 FAIL | Mon 10:00 | `rops-preflight` on the pulled PDF |
| Final 0 FAIL, owner submits | Mon 12:00 | an hour of slack before 12:59 |
