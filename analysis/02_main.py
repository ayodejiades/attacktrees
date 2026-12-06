"""Recall per condition and the preregistered contrasts H1-H4 (primary judge)."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from at_common import (JUDGES, claim, conditions, diff, mci, r4, recalls, runs, slug,  # noqa: E402
                       verdict, write)
from rops.stats import holm  # noqa: E402

HYP = [("h1", "T", "U3"), ("h2", "T", "T0"), ("h3", "TL", "T")]
LLM_ARMS = ["S1", "U3", "T0", "T", "TL", "SG"]


def main():
    claims = []
    j1 = JUDGES[0]
    for c in conditions():
        rr = runs(c)
        cid = slug(c)
        claims.append(claim(f"runs.{cid}.n", len(rr), n=len(rr)))
        if not rr:
            continue
        rec = recalls(c)
        m, lo, hi = mci(rec.values())
        claims.append(claim(f"recall.{cid}", m, ci=(lo, hi), n=len(rec),
                            abstract=c in ("T-L", "U3-L")))
        vm, vlo, vhi = mci([round(x * 38) for x in rec.values()])
        claims.append(claim(f"recall.{cid}.vectors", vm, ci=(vlo, vhi), n=len(rec),
                            text="mean number of the 38 vectors covered"))
        ni = [r["n_items"] for r in rr.values()]
        m, lo, hi = mci(ni)
        claims.append(claim(f"items.{cid}", m, ci=(lo, hi), n=len(ni)))
        zs = [r["judges"][j1]["n_zero"] / r["n_items"] for r in rr.values() if r["n_items"]]
        m, lo, hi = mci(zs)
        claims.append(claim(f"zero_share.{cid}", m, ci=(lo, hi), n=len(zs),
                            text="share of items the primary judge mapped to no RAND vector"))
        per_item = [r["judges"][j1]["recall"] * 38 / r["n_items"] for r in rr.values() if r["n_items"]]
        m, lo, hi = mci(per_item)
        claims.append(claim(f"vectors_per_item.{cid}", m, ci=(lo, hi), n=len(per_item)))
        gt = [r["gen_truncated"] for r in rr.values()]
        claims.append(claim(f"gen_truncated.{cid}", sum(gt), n=len(gt)))
        if rr and next(iter(rr.values())).get("stride_parse") is not None:
            nj = sum(1 for r in rr.values() if r["stride_parse"] == "json")
            claims.append(claim(f"stride_json_parsed.{cid}", nj, n=len(rr)))

    for sfx, model in (("L", "llama"), ("Q", "qwen")):
        pvals, rows = [], []
        for h, a, b in HYP:
            res = diff(recalls(f"{a}-{sfx}").values(), recalls(f"{b}-{sfx}").values())
            rows.append((h, a, b, res))
            pvals.append(res[3] if res else 1.0)
        adj = holm(pvals)
        for (h, a, b, res), padj in zip(rows, adj):
            cid = f"{h}.{model}.{slug(a)}_minus_{slug(b)}"
            if not res:
                continue
            v, lo, hi, p, na, nb = res
            claims.append(claim(cid, v, ci=(lo, hi), n=min(na, nb), text=verdict(lo, hi),
                                abstract=(h == "h1" and sfx == "L")))
            claims.append(claim(f"{cid}.vectors", round(v * 38, 1), ci=(round(lo * 38, 1), round(hi * 38, 1)), n=min(na, nb)))
            claims.append(claim(f"{cid}.p", p, n=min(na, nb)))
            claims.append(claim(f"{cid}.p_holm", r4(padj), n=min(na, nb)))
        dec = recalls(f"D-{sfx}").values()
        bpop = recalls("BPOP").values()
        for arm in LLM_ARMS:
            rec = recalls(f"{arm}-{sfx}").values()
            for ref, name in ((dec, "decoy"), (bpop, "bpop")):
                res = diff(rec, ref)
                if not res:
                    continue
                v, lo, hi, p, na, nb = res
                claims.append(claim(f"h4.{model}.{slug(arm)}_minus_{name}", v, ci=(lo, hi),
                                    n=min(na, nb), text=verdict(lo, hi)))
                claims.append(claim(f"h4.{model}.{slug(arm)}_minus_{name}.p", p, n=min(na, nb)))
        # extra: secondary contrasts reported but not preregistered as hypotheses
        for a, b in (("T0", "S1"), ("TL", "U3"), ("U3", "S1")):
            res = diff(recalls(f"{a}-{sfx}").values(), recalls(f"{b}-{sfx}").values())
            if res:
                v, lo, hi, p, na, nb = res
                cid = f"extra.{model}.{slug(a)}_minus_{slug(b)}"
                claims.append(claim(cid, v, ci=(lo, hi), n=min(na, nb), text=verdict(lo, hi)))
                claims.append(claim(f"{cid}.p", p, n=min(na, nb)))
    write("02_main", claims)


if __name__ == "__main__":
    main()
