"""Attack on our own instrument: second judge, judge agreement, and length-matched U3@30."""
import random
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import itertools  # noqa: E402
from at_common import (JUDGES, N_VEC, claim, conditions, covered, diff, mci, r4, recalls, runs,  # noqa: E402
                       slug, verdict, write)
from rops.stats import cohen_kappa  # noqa: E402

HYP = [("h1", "T", "U3"), ("h2", "T", "T0"), ("h3", "TL", "T")]


def main():
    claims = []
    j1, j2 = JUDGES
    a, b = [], []
    for cond in conditions():
        for r in runs(cond).values():
            for x, y in zip(r["judges"][j1]["labels"], r["judges"][j2]["labels"]):
                a.append(-1 if x is None else x)
                b.append(-1 if y is None else y)
    if a:
        claims.append(claim("judge.agreement.kappa", r4(cohen_kappa(a, b)), n=len(a),
                            text="Cohen's kappa between the two judges over every judged item (39 labels)"))
        claims.append(claim("judge.agreement.raw", r4(sum(x == y for x, y in zip(a, b)) / len(a)), n=len(a)))
        claims.append(claim("judge.n_items", len(a)))
        unp = sum(1 for x in a if x == -1), sum(1 for y in b if y == -1)
        claims.append(claim("judge.j1.unparsed", unp[0], n=len(a)))
        claims.append(claim("judge.j2.unparsed", unp[1], n=len(a)))

    for cond in conditions():
        rec = recalls(cond, j2)
        if rec:
            m, lo, hi = mci(rec.values())
            claims.append(claim(f"recall_j2.{slug(cond)}", m, ci=(lo, hi), n=len(rec)))

    for sfx, model in (("L", "llama"), ("Q", "qwen")):
        for h, x, y in HYP:
            res = diff(recalls(f"{x}-{sfx}", j2).values(), recalls(f"{y}-{sfx}", j2).values())
            if res:
                v, lo, hi, p, na, nb = res
                cid = f"robust_j2.{h}.{model}.{slug(x)}_minus_{slug(y)}"
                claims.append(claim(cid, v, ci=(lo, hi), n=min(na, nb), text=verdict(lo, hi)))
                claims.append(claim(f"{cid}.p", p, n=min(na, nb)))

        # U3@30: mean recall of 200 random 30-item subsets of each U3 union (primary judge)
        rng = random.Random(0)
        per_seed = []
        for r in runs(f"U3-{sfx}").values():
            labels = r["judges"][j1]["labels"]
            k = min(30, len(labels))
            vals = []
            for _ in range(200):
                sub = rng.sample(labels, k)
                vals.append(len({z for z in sub if z}) / N_VEC)
            per_seed.append(sum(vals) / len(vals))
        if per_seed:
            m, lo, hi = mci(per_seed)
            claims.append(claim(f"u3at30.{model}", m, ci=(lo, hi), n=len(per_seed)))
            res = diff(recalls(f"T-{sfx}").values(), per_seed)
            if res:
                v, lo, hi, p, na, nb = res
                claims.append(claim(f"u3at30.{model}.t_minus_u3at30", v, ci=(lo, hi),
                                    n=min(na, nb), text=verdict(lo, hi)))
                claims.append(claim(f"u3at30.{model}.t_minus_u3at30.p", p, n=min(na, nb)))
    # parse failures: runs whose output yielded no items (the tree had no "LEAF:" markers)
    for cond in conditions():
        rr = runs(cond)
        if rr:
            nf = sum(1 for r in rr.values() if r["n_items"] == 0)
            claims.append(claim(f"parse_fail.{slug(cond)}", nf, n=len(rr)))
    # sensitivity: H1-H3 with parse-failure runs dropped (primary judge)
    for sfx, model in (("L", "llama"), ("Q", "qwen")):
        for h, x, y in HYP:
            ax = [r["judges"][j1]["recall"] for r in runs(f"{x}-{sfx}").values() if r["n_items"]]
            ay = [r["judges"][j1]["recall"] for r in runs(f"{y}-{sfx}").values() if r["n_items"]]
            res = diff(ax, ay)
            if res:
                v, lo, hi, p, na, nb = res
                cid = f"robust_noparsefail.{h}.{model}.{slug(x)}_minus_{slug(y)}"
                claims.append(claim(cid, v, ci=(lo, hi), n=min(na, nb), text=verdict(lo, hi)))
                claims.append(claim(f"{cid}.p", p, n=min(na, nb)))
        for arm in ("T0", "T", "TL"):
            vals = [r["judges"][j1]["recall"] for r in runs(f"{arm}-{sfx}").values() if r["n_items"]]
            m, lo, hi = mci(vals)
            if m is not None:
                claims.append(claim(f"robust_noparsefail.recall.{slug(arm)}_{sfx.lower()}", m, ci=(lo, hi), n=len(vals)))
    # paired by seed (arms that share a seed share their first call): mean of per-seed
    # differences, bootstrap interval, exact two-sided sign-flip test over all 2^n sign patterns
    for sfx, model in (("L", "llama"), ("Q", "qwen")):
        for h, x, y in HYP:
            ax, ay = recalls(f"{x}-{sfx}"), recalls(f"{y}-{sfx}")
            seeds = sorted(set(ax) & set(ay))
            if len(seeds) < 2:
                continue
            d = [ax[k] - ay[k] for k in seeds]
            m, lo, hi = mci(d)
            obs = abs(sum(d))
            flips = [abs(sum(sg * v for sg, v in zip(signs, d)))
                     for signs in itertools.product((1, -1), repeat=len(d))]
            p = sum(1 for f in flips if f >= obs - 1e-12) / len(flips)
            cid = f"robust_paired.{h}.{model}.{slug(x)}_minus_{slug(y)}"
            claims.append(claim(cid, m, ci=(lo, hi), n=len(d), text=verdict(lo, hi)))
            claims.append(claim(f"{cid}.p", r4(p), n=len(d), text="exact sign-flip test"))
    # red-team N1: decoy merged like U3 -- union of three decoy runs, over all 3-seed subsets
    for sfx, model in (("L", "llama"), ("Q", "qwen")):
        cov = covered(f"D-{sfx}")
        if len(cov) >= 3:
            trip = [len(set().union(*(cov[k] for k in c))) / N_VEC
                    for c in itertools.combinations(sorted(cov), 3)]
            m, lo, hi = mci(trip)
            claims.append(claim(f"decoy3.{model}", m, ci=(lo, hi), n=len(trip),
                                text="recall of the union of three decoy runs, all 3-seed subsets"))
            res = diff(recalls(f"U3-{sfx}").values(), trip)
            if res:
                v, lo, hi, p, na, nb = res
                claims.append(claim(f"decoy3.{model}.u3_minus_decoy3", v, ci=(lo, hi), n=min(na, nb),
                                    text=verdict(lo, hi)))
                claims.append(claim(f"decoy3.{model}.u3_minus_decoy3.p", p, n=min(na, nb)))
    # red-team N2: U3 cut to the critic tree's own item count, seed by seed (primary judge)
    for sfx, model in (("L", "llama"), ("Q", "qwen")):
        rng = random.Random(1)
        t_runs, u_runs = runs(f"T-{sfx}"), runs(f"U3-{sfx}")
        per_seed, diffs = [], []
        for k in sorted(set(t_runs) & set(u_runs)):
            n_t = t_runs[k]["n_items"]
            labels = u_runs[k]["judges"][j1]["labels"]
            if n_t == 0:
                continue
            vals = [len({z for z in rng.sample(labels, min(n_t, len(labels))) if z}) / N_VEC
                    for _ in range(200)]
            u = sum(vals) / len(vals)
            per_seed.append(u)
            diffs.append(t_runs[k]["judges"][j1]["recall"] - u)
        if per_seed:
            m, lo, hi = mci(per_seed)
            claims.append(claim(f"u3atT.{model}", m, ci=(lo, hi), n=len(per_seed),
                                text="U3 cut to the critic tree's item count of the same seed (parsed seeds)"))
            m, lo, hi = mci(diffs)
            claims.append(claim(f"u3atT.{model}.t_minus_u3atT", m, ci=(lo, hi), n=len(diffs),
                                text=verdict(lo, hi) + "; paired by seed"))
            obs = abs(sum(diffs))
            flips = [abs(sum(sg * v for sg, v in zip(signs, diffs)))
                     for signs in itertools.product((1, -1), repeat=len(diffs))]
            claims.append(claim(f"u3atT.{model}.t_minus_u3atT.p",
                                r4(sum(1 for f in flips if f >= obs - 1e-12) / len(flips)), n=len(diffs),
                                text="exact sign-flip test"))
    write("04_robustness", claims)


if __name__ == "__main__":
    main()
