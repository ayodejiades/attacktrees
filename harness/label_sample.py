"""Reference labels for a stratified sample of judged items (exploratory; proposed deviation D1).

  python3 harness/label_sample.py sample   -> labels/sample.csv (blind sheet) + labels/key.json
  python3 harness/label_sample.py claude   -> labels/claude_labels.json (Claude via claude-cli)

The sample: for each llama3.1 and qwen2.5 generator arm (S1, U3, T0, T, TL, SG) and the decoy,
up to 10 items drawn at random (seed 0) from the pooled main-phase runs; 140 items at most.
The sheet hides the arm, model and both judges' labels. Every Claude call goes through rops.llm.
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
    cfg = json.loads((ROOT / "configs" / "experiment.json").read_text())
    rng = random.Random(0)
    rows = []
    for sfx in ("L", "Q"):
        for arm in ARMS:
            pool = []
            for s in cfg["seeds"]:
                p = ROOT / "runs" / f"{arm}-{sfx}-s{s}" / "result.json"
                if p.exists():
                    r = json.loads(p.read_text())
                    for i, it in enumerate(r["items"]):
                        pool.append({"cond": f"{arm}-{sfx}", "seed": s, "idx": i, "text": it,
                                     "j1": r["judges"][cfg["judges"][0]]["labels"][i],
                                     "j2": r["judges"][cfg["judges"][1]]["labels"][i]})
            rows += rng.sample(pool, min(PER_ARM, len(pool)))
    rng.shuffle(rows)
    for k, row in enumerate(rows, 1):
        row["row"] = k
    return rows


def cmd_sample():
    LABELS.mkdir(exist_ok=True)
    rows = draw()
    (LABELS / "key.json").write_text(json.dumps(rows, indent=1) + "\n")
    with open(LABELS / "sample.csv", "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["row", "attack", "label (1-38 or 0)"])
        for r in rows:
            w.writerow([r["row"], r["text"], ""])
    print(f"wrote {len(rows)} rows to labels/sample.csv and labels/key.json")


def cmd_claude():
    from rops.llm import chat
    rows = json.loads((LABELS / "key.json").read_text())
    vectors = load_vectors()
    system = judge_system(vectors).replace(
        "Reply with the number only.",
        "You will get several numbered attacks. Reply with one line per attack, in the form "
        "'<row>: <number>', and nothing else.")
    out = {}
    for b in range(0, len(rows), BATCH):
        chunk = rows[b:b + BATCH]
        user = "\n".join(f"{r['row']}. Attack: {r['text']}" for r in chunk)
        res = chat([{"role": "system", "content": system}, {"role": "user", "content": user}],
                   model="claude-opus-5-5", provider="claude-cli", temperature=0.0, max_tokens=400)
        for m in re.finditer(r"^\s*(\d+)\s*[:.]\s*(\d{1,2})\b", res["text"], re.M):
            row, lab = int(m.group(1)), int(m.group(2))
            if 0 <= lab <= 38:
                out[row] = lab
    (LABELS / "claude_labels.json").write_text(json.dumps(
        {"model": "claude-opus-5-5", "provider": "claude-cli", "batch": BATCH,
         "labels": {str(k): v for k, v in sorted(out.items())}}, indent=1) + "\n")
    print(f"claude labelled {len(out)} of {len(rows)} rows")


if __name__ == "__main__":
    {"sample": cmd_sample, "claude": cmd_claude}[sys.argv[1]]()
