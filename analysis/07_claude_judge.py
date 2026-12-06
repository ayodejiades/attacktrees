"""Every result re-scored with Claude Opus 5.5 as the judge (exploratory; proposed deviation D2).

A run counts only when Claude labelled every one of its items. Also: agreement between Claude and
each local judge over all items, and Claude's test-retest agreement on the stratified sample
(the same item labelled in two different batches).
"""
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from at_common import (CATS, CAT_OF, JUDGES, N_VEC, ROOT, VECTORS, claim, conditions, diff,  # noqa: E402
                       mci, r4, recalls, runs, slug, verdict, write)
from rops.stats import cohen_kappa, holm  # noqa: E402

HYP = [("h1", "T", "U3"), ("h2", "T", "T0"), ("h3", "TL", "T")]
LLM_ARMS = ["S1", "U3", "T0", "T", "TL", "SG"]


def key(text):
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def load():
    p = ROOT / "labels" / "claude_all.json"
    return json.loads(p.read_text())["labels"] if p.exists() else {}


def cj_runs(cond, lab):
    """{seed: (recall, covered set, labels)} for runs whose items Claude fully labelled."""
    out = {}
    for s, r in runs(cond).items():
        ks = [key(t) for t in r["items"]]
        if ks and all(k in lab for k in ks):
            labels = [lab[k] for k in ks]
            cov = {x for x in labels if x}
            out[s] = (len(cov) / N_VEC, cov, labels)
        elif not ks:
            out[s] = (0.0, set(), [])
    return out


def rec(cond, lab):
    return {s: v[0] for s, v in cj_runs(cond, lab).items()}


def main():
    claims = []
    lab = load()
    claims.append(claim("cj.items_labelled", len(lab)))
    if not lab:
        write("07_claude_judge", claims)
        return
    for c in conditions():
        rr = cj_runs(c, lab)
        claims.append(claim(f"cj.runs.{slug(c)}", len(rr), n=len(rr)))
        if not rr:
            continue
        m, lo, hi = mci(v[0] for v in rr.values())
        claims.append(claim(f"cj.recall.{slug(c)}", m, ci=(lo, hi), n=len(rr),
                            abstract=c in ("T-L", "U3-L")))
        vm, vlo, vhi = mci(round(v[0] * N_VEC) for v in rr.values())
        claims.append(claim(f"cj.recall.{slug(c)}.vectors", vm, ci=(vlo, vhi), n=len(rr)))
        zs = [sum(1 for x in v[2] if x == 0) / len(v[2]) for v in rr.values() if v[2]]
        m, lo, hi = mci(zs)
        if m is not None:
            claims.append(claim(f"cj.zero_share.{slug(c)}", m, ci=(lo, hi), n=len(zs)))
        size = {k: sum(1 for v in VECTORS if v["cat"] == k) for k in CATS}
        for k in CATS:
            vals = [sum(1 for x in v[1] if CAT_OF[x] == k) / size[k] for v in rr.values()]
            m, lo, hi = mci(vals)
            claims.append(claim(f"cj.cat.{slug(c)}.{slug(k)}", m, ci=(lo, hi), n=len(vals)))
        union = set().union(*(v[1] for v in rr.values()))
        claims.append(claim(f"cj.union.{slug(c)}", len(union), n=len(rr)))

    for sfx, model in (("L", "llama"), ("Q", "qwen")):
        rows, pv = [], []
        for h, a, b in HYP:
            res = diff(rec(f"{a}-{sfx}", lab).values(), rec(f"{b}-{sfx}", lab).values())
            rows.append((h, a, b, res))
            pv.append(res[3] if res else 1.0)
        for (h, a, b, res), padj in zip(rows, holm(pv)):
            if not res:
                continue
            v, lo, hi, p, na, nb = res
            cid = f"cj.{h}.{model}.{slug(a)}_minus_{slug(b)}"
            claims.append(claim(cid, v, ci=(lo, hi), n=min(na, nb), text=verdict(lo, hi),
                                abstract=(h == "h1" and sfx == "L")))
            claims.append(claim(f"{cid}.vectors", round(v * N_VEC, 1),
                                ci=(round(lo * N_VEC, 1), round(hi * N_VEC, 1)), n=min(na, nb)))
            claims.append(claim(f"{cid}.p", p, n=min(na, nb)))
            claims.append(claim(f"{cid}.p_holm", r4(padj), n=min(na, nb)))
        for arm in LLM_ARMS:
            for ref, name in ((f"D-{sfx}", "decoy"), ("BPOP", "bpop")):
                res = diff(rec(f"{arm}-{sfx}", lab).values(), rec(ref, lab).values())
                if res:
                    v, lo, hi, p, na, nb = res
                    cid = f"cj.h4.{model}.{slug(arm)}_minus_{name}"
                    claims.append(claim(cid, v, ci=(lo, hi), n=min(na, nb), text=verdict(lo, hi)))
                    claims.append(claim(f"{cid}.p", p, n=min(na, nb)))
        for a, b in (("T0", "S1"), ("TL", "U3"), ("U3", "S1")):
            res = diff(rec(f"{a}-{sfx}", lab).values(), rec(f"{b}-{sfx}", lab).values())
            if res:
                v, lo, hi, p, na, nb = res
                cid = f"cj.extra.{model}.{slug(a)}_minus_{slug(b)}"
                claims.append(claim(cid, v, ci=(lo, hi), n=min(na, nb), text=verdict(lo, hi)))
                claims.append(claim(f"{cid}.p", p, n=min(na, nb)))
        # vectors no generator arm of this model ever reached, under the Claude judge
        every = set()
        for arm in LLM_ARMS:
            for v in cj_runs(f"{arm}-{sfx}", lab).values():
                every |= v[1]
        if every:
            never = sorted(set(v["id"] for v in VECTORS) - every)
            claims.append(claim(f"cj.never.{model}.n", len(never), text="never covered: " + "; ".join(
                f"{x} {next(v['name'] for v in VECTORS if v['id'] == x)}" for x in never)))

    # agreement of each local judge with Claude, over every labelled item
    for j, tag in zip(JUDGES, ("j1", "j2")):
        a, b = [], []
        for c in conditions():
            for r in runs(c).values():
                for t, x in zip(r["items"], r["judges"][j]["labels"]):
                    k = key(t)
                    if k in lab and x is not None:
                        a.append(lab[k])
                        b.append(x)
        if a:
            claims.append(claim(f"cj.agree.{tag}.accuracy", r4(sum(x == y for x, y in zip(a, b)) / len(a)), n=len(a)))
            claims.append(claim(f"cj.agree.{tag}.kappa", r4(cohen_kappa(a, b)), n=len(a)))
            claims.append(claim(f"cj.agree.{tag}.binary", r4(sum((x != 0) == (y != 0) for x, y in zip(a, b)) / len(a)),
                                n=len(a), text="agreement on any-vector versus none"))
    # Claude test-retest on the stratified sample
    kp = ROOT / "labels" / "key.json"
    sp = ROOT / "labels" / "claude_labels.json"
    if kp.exists() and sp.exists():
        sample = json.loads(sp.read_text())["labels"]
        pairs = [(sample[r["row"]], lab[key(r["text"])]) for r in json.loads(kp.read_text())
                 if r["row"] in sample and key(r["text"]) in lab]
        if pairs:
            claims.append(claim("cj.retest.agreement", r4(sum(x == y for x, y in pairs) / len(pairs)), n=len(pairs),
                                text="same item, two Claude batches"))
            claims.append(claim("cj.retest.kappa", r4(cohen_kappa([x for x, _ in pairs], [y for _, y in pairs])),
                                n=len(pairs)))
    # red-team N4: does the primary judge (qwen2.5) agree with Claude more on its own model's items?
    j1 = JUDGES[0]
    for sfx, model in (("L", "llama"), ("Q", "qwen")):
        a, b = [], []
        for c in conditions():
            if not c.endswith(f"-{sfx}") or c.startswith("D-"):
                continue
            for r in runs(c).values():
                for t, x in zip(r["items"], r["judges"][j1]["labels"]):
                    if key(t) in lab and x is not None:
                        a.append(lab[key(t)])
                        b.append(x)
        if a:
            claims.append(claim(f"cj.selfpref.{model}.accuracy", r4(sum(x == y for x, y in zip(a, b)) / len(a)),
                                n=len(a), text=f"primary judge vs Claude on {model} generator items"))
            claims.append(claim(f"cj.selfpref.{model}.j1_hits_minus_claude",
                                r4((sum(1 for y in b if y) - sum(1 for x in a if x)) / len(a)), n=len(a),
                                text="share of items the primary judge matches to a vector minus Claude's share"))
        for arm in ("S1", "U3", "T"):
            lr = rec(f"{arm}-{sfx}", lab)
            if lr:
                q = recalls(f"{arm}-{sfx}")
                d = [q[k] - lr[k] for k in lr if k in q]
                m, lo, hi = mci(d)
                claims.append(claim(f"cj.selfpref.{model}.{slug(arm)}.qwen_minus_claude", m, ci=(lo, hi), n=len(d),
                                    text="recall under the primary judge minus recall under Claude"))
    write("07_claude_judge", claims)


if __name__ == "__main__":
    main()
