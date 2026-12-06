"""Per-category recall (H5), vectors missed by single passes, never-found vectors, seed agreement."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from at_common import (CATS, CAT_OF, VECTORS, claim, conditions, covered, jaccard_mean, mci,  # noqa: E402
                       r4, runs, slug, write)


def cat_recall(cond):
    """{category: [recall per seed]} with the primary judge."""
    out = {c: [] for c in CATS}
    size = {c: sum(1 for v in VECTORS if v["cat"] == c) for c in CATS}
    for s, cov in covered(cond).items():
        for c in CATS:
            out[c].append(sum(1 for x in cov if CAT_OF[x] == c) / size[c])
    return out


def main():
    claims = []
    for c in CATS:
        claims.append(claim(f"cat.size.{slug(c)}", sum(1 for v in VECTORS if v["cat"] == c)))
    for cond in conditions():
        if not runs(cond):
            continue
        for c, vals in cat_recall(cond).items():
            m, lo, hi = mci(vals)
            claims.append(claim(f"cat.{slug(cond)}.{slug(c)}", m, ci=(lo, hi), n=len(vals)))
        sets = list(covered(cond).values())
        jm = jaccard_mean(sets)
        if jm is not None:
            claims.append(claim(f"jaccard.{slug(cond)}", r4(jm), n=len(sets),
                                text="mean pairwise Jaccard of covered-vector sets across seeds"))
        union = set().union(*sets) if sets else set()
        claims.append(claim(f"union.{slug(cond)}", len(union), n=len(sets),
                            text="distinct vectors covered by any seed"))

    # H5 on the single-pass arms: pooled seeds of S1 for each model
    groups = {"humint_physical": ["Human intelligence", "Unauthorized physical access to systems"],
              "code_credentials": ["Running unauthorized code", "Compromising existing credentials"]}
    for sfx, model in (("L", "llama"), ("Q", "qwen")):
        cov = covered(f"S1-{sfx}")
        for g, cats in groups.items():
            ids = [v["id"] for v in VECTORS if v["cat"] in cats]
            vals = [len(c & set(ids)) / len(ids) for c in cov.values()]
            m, lo, hi = mci(vals)
            if m is not None:
                claims.append(claim(f"h5.{model}.s1.{g}", m, ci=(lo, hi), n=len(vals)))

        # vectors reached by any critic run but by no single-pass or union run, same model
        single = set().union(*covered(f"S1-{sfx}").values(), *covered(f"U3-{sfx}").values()) \
            if runs(f"S1-{sfx}") else set()
        critic = set().union(*covered(f"T-{sfx}").values(), *covered(f"TL-{sfx}").values()) \
            if runs(f"T-{sfx}") else set()
        if not (runs(f"S1-{sfx}") and runs(f"T-{sfx}")):
            continue  # this model's arms have not run yet
        only_critic = sorted(critic - single)
        only_single = sorted(single - critic)
        claims.append(claim(f"missed.{model}.critic_not_single", len(only_critic),
                            text="vectors: " + ", ".join(str(x) for x in only_critic)))
        claims.append(claim(f"missed.{model}.single_not_critic", len(only_single),
                            text="vectors: " + ", ".join(str(x) for x in only_single)))
        every = set()
        for cond in conditions():
            if cond.endswith(f"-{sfx}") and not cond.startswith(("D-", "P")):
                for cv in covered(cond).values():
                    every |= cv
        never = sorted(set(v["id"] for v in VECTORS) - every)
        claims.append(claim(f"never.{model}.n", len(never),
                            text="never covered by any generator arm of this model: "
                            + "; ".join(f"{x} {next(v['name'] for v in VECTORS if v['id'] == x)}" for x in never)))
    write("03_breakdown", claims)


if __name__ == "__main__":
    main()
