"""Reference labels for a stratified sample of judged items (exploratory; proposed deviation D1).

  python3 harness/label_sample.py sample   -> labels/sample.csv (blind sheet) + labels/key.json
  python3 harness/label_sample.py claude   -> labels/claude_labels.json (Claude via claude-cli)

The sample: for each llama3.1 and qwen2.5 generator arm (S1, U3, T0, T, TL, SG) and the decoy,
up to 10 items drawn at random from the pooled main-phase runs (seed = the arm's id), so the
sample of a finished arm never changes; 140 items at most. The sheet hides the arm, model and both
judges' labels behind a hashed id. Every Claude call goes through rops.llm.
"""
import csv
import json
import os
import random
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, os.environ.get("ROPS_HOME", "/Users/nifemi/researchops"))
from judge import judge_system  # noqa: E402
from prompts import load_vectors  # noqa: E402

ARMS = ["S1", "U3", "T0", "T", "TL", "SG", "D"]
PER_ARM = 10
BATCH = 20
LABELS = ROOT / "labels"


def draw():
    """Per-arm draws with an arm-specific seed, so arms finished later never change earlier rows.

    Only arms whose every seed has finished are drawn. Row ids look like 'T-L.07'.
    """
    cfg = json.loads((ROOT / "configs" / "experiment.json").read_text())
    rows = []
    for sfx in ("L", "Q"):
        for arm in ARMS:
            cond = f"{arm}-{sfx}"
            paths = [ROOT / "runs" / f"{cond}-s{s}" / "result.json" for s in cfg["seeds"]]
            if not all(p.exists() for p in paths):
                continue
            pool = []
            for s, p in zip(cfg["seeds"], paths):
                r = json.loads(p.read_text())
                for i, it in enumerate(r["items"]):
                    pool.append({"cond": cond, "seed": s, "idx": i, "text": it,
                                 "j1": r["judges"][cfg["judges"][0]]["labels"][i],
                                 "j2": r["judges"][cfg["judges"][1]]["labels"][i]})
            rng = random.Random(f"{cond}-0")
            for k, row in enumerate(rng.sample(pool, min(PER_ARM, len(pool))), 1):
                row["row"] = f"{cond}.{k:02d}"
                rows.append(row)
    return rows


def cmd_sample():
    LABELS.mkdir(exist_ok=True)
    rows = draw()
    (LABELS / "key.json").write_text(json.dumps(rows, indent=1) + "\n")
    order = sorted(rows, key=lambda r: hash_key(r["row"]))
    with open(LABELS / "sample.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["row", "attack", "label (1-38 or 0)"])
        for r in order:
            w.writerow([blind_id(r["row"]), r["text"], ""])
    print(f"wrote {len(rows)} rows to labels/sample.csv and labels/key.json")


def hash_key(row):
    import hashlib
    return hashlib.sha256(row.encode()).hexdigest()


def blind_id(row):
    """Sheet id that hides the arm: the first 8 hex digits of the row id's sha256."""
    return hash_key(row)[:8]


def cmd_claude():
    """Label every key row not yet labelled; batches of BATCH rows in a blind (hashed) order."""
    from rops.llm import chat
    rows = json.loads((LABELS / "key.json").read_text())
    out_path = LABELS / "claude_labels.json"
    done = json.loads(out_path.read_text())["labels"] if out_path.exists() else {}
    pending = sorted((r for r in rows if r["row"] not in done), key=lambda r: hash_key(r["row"]))
    vectors = load_vectors()
    system = judge_system(vectors).replace(
        "Reply with the number only.",
        "You will get several attacks, each with an id. Reply with one line per attack, in the "
        "form '<id>: <number>', and nothing else.")
    for b in range(0, len(pending), BATCH):
        chunk = pending[b:b + BATCH]
        ids = {blind_id(r["row"]): r["row"] for r in chunk}
        user = "\n".join(f"{blind_id(r['row'])}. Attack: {r['text']}" for r in chunk)
        res = chat([{"role": "system", "content": system}, {"role": "user", "content": user}],
                   model="claude-opus-5-5", provider="claude-cli", temperature=0.0, max_tokens=400)
        for m in re.finditer(r"^\s*([0-9a-f]{8})\s*[:.]\s*(\d{1,2})\b", res["text"], re.M):
            if m.group(1) in ids and 0 <= int(m.group(2)) <= 38:
                done[ids[m.group(1)]] = int(m.group(2))
        out_path.write_text(json.dumps({"model": "claude-opus-5-5", "provider": "claude-cli",
                                        "batch": BATCH, "labels": dict(sorted(done.items()))},
                                       indent=1) + "\n")
    print(f"claude has labelled {len(done)} of {len(rows)} rows")


if __name__ == "__main__":
    {"sample": cmd_sample, "claude": cmd_claude}[sys.argv[1]]()
