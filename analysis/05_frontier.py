"""Claude ceiling arms (exploratory; contamination-exposed). Never pooled with local results."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from at_common import claim, diff, mci, recalls, runs, verdict, write  # noqa: E402


def main():
    claims = []
    for cond, cid in (("S1-K", "s1_k"), ("T-K", "t_k")):
        rr = runs(cond)
        claims.append(claim(f"frontier.{cid}.runs", len(rr), n=len(rr)))
        rec = recalls(cond)
        if rec:
            m, lo, hi = mci(rec.values())
            claims.append(claim(f"frontier.{cid}.recall", m, ci=(lo, hi), n=len(rec)))
    res = diff(recalls("T-K").values(), recalls("S1-K").values())
    if res:
        v, lo, hi, p, na, nb = res
        claims.append(claim("frontier.t_k_minus_s1_k", v, ci=(lo, hi), n=min(na, nb), text=verdict(lo, hi)))
        claims.append(claim("frontier.t_k_minus_s1_k.p", p, n=min(na, nb)))
    for local in ("T-L", "U3-L"):
        res = diff(recalls("T-K").values(), recalls(local).values())
        if res:
            v, lo, hi, p, na, nb = res
            cid = "frontier.t_k_minus_" + local.lower().replace("-", "_")
            claims.append(claim(cid, v, ci=(lo, hi), n=min(na, nb), text=verdict(lo, hi)))
    write("05_frontier", claims)


if __name__ == "__main__":
    main()
