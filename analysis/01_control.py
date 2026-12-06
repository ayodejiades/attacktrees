"""Positive control (P vs decoy D-L) and the judges' accuracy on items with known labels."""
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from at_common import JUDGES, claim, diff, mci, r4, recalls, runs, write  # noqa: E402


def main():
    claims = []
    p, d = recalls("P"), recalls("D-L")
    m, lo, hi = mci(p.values())
    claims.append(claim("ctl.p.recall", m, ci=(lo, hi), n=len(p)))
    m, lo, hi = mci(d.values())
    claims.append(claim("ctl.dl.recall", m, ci=(lo, hi), n=len(d)))
    res = diff(p.values(), d.values())
    if res:
        v, lo, hi, pv, na, nb = res
        claims.append(claim("ctl.p_minus_dl", v, ci=(lo, hi), n=na,
                            text="positive control passes" if v >= 0.20 else "positive control fails",
                            abstract=True))
        claims.append(claim("ctl.p_minus_dl.p", pv, n=na))
    for j, tag in zip(JUDGES, ("j1", "j2")):
        acc = [r["judges"][j]["item_accuracy"] for r in runs("P").values()
               if r["judges"][j].get("item_accuracy") is not None]
        known = [r["judges"][j]["n_items_known"] for r in runs("P").values()]
        m, lo, hi = mci(acc)
        claims.append(claim(f"judge.{tag}.item_accuracy", m, ci=(lo, hi), n=len(acc),
                            text=f"{j}: share of P sentences labelled with their source vector"))
        if known:
            claims.append(claim(f"judge.{tag}.p_items_per_run", r4(sum(known) / len(known)), n=len(known)))
        rec2 = recalls("P", j)
        m, lo, hi = mci(rec2.values())
        claims.append(claim(f"ctl.p.recall.{tag}", m, ci=(lo, hi), n=len(rec2)))
        d2 = recalls("D-L", j)
        m, lo, hi = mci(d2.values())
        claims.append(claim(f"ctl.dl.recall.{tag}", m, ci=(lo, hi), n=len(d2)))
    write("01_control", claims)


if __name__ == "__main__":
    main()
