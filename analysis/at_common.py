"""Shared helpers for the analysis scripts. Functions only; nothing runs on import.

Pattern adapted from github.com/ayodejiades/threatintel analysis/ti_common.py (same owner).
"""
import inspect
import json
import os
import random
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, os.environ.get("ROPS_HOME", "/Users/nifemi/researchops"))
sys.path.insert(0, str(ROOT / "harness"))
from rops.stats import claim as _claim, mean_ci, perm_test  # noqa: E402

CFG = json.loads((ROOT / "configs" / "experiment.json").read_text())
SEEDS = tuple(CFG["seeds"])
JUDGES = tuple(CFG["judges"])          # (primary, secondary)
VECTORS = json.loads((ROOT / "data" / "rand_vectors.json").read_text())["vectors"]
N_VEC = len(VECTORS)
CATS = []
for _v in VECTORS:
    if _v["cat"] not in CATS:
        CATS.append(_v["cat"])
CAT_OF = {v["id"]: v["cat"] for v in VECTORS}
BOOT = 2000
PERM = 5000


def claim(*args, **kwargs):
    """rops.stats.claim with source.script taken from the caller's path."""
    if "script" not in kwargs:
        caller = Path(inspect.stack()[1].filename).resolve()
        kwargs["script"] = str(caller.relative_to(ROOT))
    return _claim(*args, **kwargs)


def r4(x):
    return None if x is None else round(float(x), 4)


def slug(text):
    return "".join(c if c.isalnum() else "_" for c in text.lower()).strip("_")


def runs(cond):
    """{seed: result} for the main-phase runs of a condition that finished."""
    out = {}
    for s in SEEDS:
        p = ROOT / "runs" / f"{cond}-s{s}" / "result.json"
        if p.exists():
            r = json.loads(p.read_text())
            if r.get("phase") == "main":
                out[s] = r
    return out


def conditions():
    return [c["id"] for c in CFG["conditions"]]


def recalls(cond, judge=None):
    judge = judge or JUDGES[0]
    return {s: r["judges"][judge]["recall"] for s, r in runs(cond).items()}


def covered(cond, judge=None):
    judge = judge or JUDGES[0]
    return {s: set(r["judges"][judge]["covered"]) for s, r in runs(cond).items()}


def mci(values):
    vals = list(values)
    if not vals:
        return None, None, None
    m, lo, hi = mean_ci(vals, n=BOOT, seed=0)
    return r4(m), r4(lo), r4(hi)


def diff(a, b, seed=0):
    """Unpaired difference of means a - b over seeds: (diff, lo, hi, p, n_a, n_b).

    Seeds are independent samples (no pairing), so the interval is a percentile bootstrap
    resampling each arm's seeds separately, and p is a two-sided permutation test.
    """
    a, b = list(a), list(b)
    if not a or not b:
        return None
    d = sum(a) / len(a) - sum(b) / len(b)
    rng = random.Random(seed)
    boots = []
    for _ in range(BOOT):
        ra = [rng.choice(a) for _ in a]
        rb = [rng.choice(b) for _ in b]
        boots.append(sum(ra) / len(ra) - sum(rb) / len(rb))
    boots.sort()
    lo, hi = boots[int(0.025 * BOOT)], boots[int(0.975 * BOOT) - 1]
    p = perm_test(a, b, n=PERM, seed=seed)
    return r4(d), r4(lo), r4(hi), r4(p), len(a), len(b)


def verdict(lo, hi):
    if lo is None:
        return "not run"
    if lo > 0:
        return "interval above 0"
    if hi < 0:
        return "interval below 0"
    return "interval contains 0 (null)"


def jaccard_mean(sets):
    sets = list(sets)
    pairs = [(i, j) for i in range(len(sets)) for j in range(i + 1, len(sets))]
    if not pairs:
        return None
    vals = []
    for i, j in pairs:
        u = sets[i] | sets[j]
        vals.append(len(sets[i] & sets[j]) / len(u) if u else 1.0)
    return sum(vals) / len(vals)


def write(name, claims):
    from rops.stats import write_claims
    write_claims(ROOT / "results" / "claims.partial" / f"{name}.json", claims)
    print(f"wrote {len(claims)} claims to results/claims.partial/{name}.json")
