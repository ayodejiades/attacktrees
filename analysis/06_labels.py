"""Judge agreement with reference labels on the stratified sample (exploratory; proposed D1).

Reference 1: Claude Opus 5.5 labels (labels/claude_labels.json).
Reference 2: the owner's hand labels, when labels/sample.csv has its label column filled.
"""
import csv
import hashlib
import json
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from at_common import ROOT, claim, r4, write  # noqa: E402
from rops.stats import cohen_kappa, wilson_ci  # noqa: E402


def agree(claims, cid, rows, ref, field):
    pairs = [(ref[r["row"]], r[field]) for r in rows if r["row"] in ref and r[field] is not None]
    if not pairs:
        return
    k = sum(1 for a, b in pairs if a == b)
    p, lo, hi = wilson_ci(k, len(pairs))
    claims.append(claim(f"{cid}.accuracy", r4(p), ci=(r4(lo), r4(hi)), n=len(pairs)))
    claims.append(claim(f"{cid}.kappa", r4(cohen_kappa([a for a, _ in pairs], [b for _, b in pairs])),
                        n=len(pairs)))
    hit_ref = [a != 0 for a, _ in pairs]
    hit_j = [b != 0 for _, b in pairs]
    claims.append(claim(f"{cid}.binary_agreement", r4(sum(x == y for x, y in zip(hit_ref, hit_j)) / len(pairs)),
                        n=len(pairs), text="agreement on matched-any-vector versus none"))


def main():
    claims = []
    key = ROOT / "labels" / "key.json"
    if not key.exists():
        claims.append(claim("labels.sample.n", 0, text="no sample drawn"))
        write("06_labels", claims)
        return
    rows = json.loads(key.read_text())
    claims.append(claim("labels.sample.n", len(rows)))
    refs = {}
    cl = ROOT / "labels" / "claude_labels.json"
    if cl.exists():
        refs["claude"] = dict(json.loads(cl.read_text())["labels"])
    blind = {hashlib.sha256(r["row"].encode()).hexdigest()[:8]: r["row"] for r in rows}
    sheet = ROOT / "labels" / "owner_labels.csv"
    if sheet.exists():
        own = {}
        with open(sheet) as f:
            for row in csv.DictReader(f):
                val = (row.get("label (1-38 or 0)") or "").strip()
                if val.isdigit() and row["row"] in blind:
                    own[blind[row["row"]]] = int(val)
        if own:
            refs["owner"] = own
    for name, ref in refs.items():
        claims.append(claim(f"labels.{name}.n", len(ref)))
        zero = sum(1 for r in rows if ref.get(r["row"]) == 0)
        p, lo, hi = wilson_ci(zero, len(ref)) if ref else (None, None, None)
        claims.append(claim(f"labels.{name}.zero_share", r4(p), ci=(r4(lo), r4(hi)), n=len(ref),
                            text="share of sampled items the reference maps to no RAND vector"))
        agree(claims, f"labels.{name}.j1", rows, ref, "j1")
        agree(claims, f"labels.{name}.j2", rows, ref, "j2")
    if "claude" in refs and "owner" in refs:
        both = [r["row"] for r in rows if r["row"] in refs["claude"] and r["row"] in refs["owner"]]
        if both:
            claims.append(claim("labels.owner_vs_claude.kappa",
                                r4(cohen_kappa([refs["owner"][x] for x in both], [refs["claude"][x] for x in both])),
                                n=len(both)))
    write("06_labels", claims)


if __name__ == "__main__":
    main()
