"""Re-label every distinct item of every finished main-phase run with Claude (proposed deviation D2).

  python3 harness/rejudge_claude.py      -> labels/claude_all.json  {sha256(text)[:16]: label}

Exploratory robustness judge. The preregistered primary judge (qwen2.5:7b) is unchanged.
Items are deduplicated by exact text, shuffled by hash (so a batch mixes arms and models),
and sent BATCH at a time with blind ids; the prompt is the local judges' 38-vector prompt with
a multi-item reply format. Resumable: labelled items are skipped. Every call goes through rops.llm.
"""
import hashlib
import json
import os
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, os.environ.get("ROPS_HOME", "/Users/nifemi/researchops"))
from judge import judge_system  # noqa: E402
from prompts import load_vectors  # noqa: E402

BATCH = 40
OUT = ROOT / "labels" / "claude_all.json"


def key(text):
    return hashlib.sha256(text.encode()).hexdigest()[:16]


def all_items():
    cfg = json.loads((ROOT / "configs" / "experiment.json").read_text())
    texts = {}
    for c in cfg["conditions"]:
        for s in cfg["seeds"]:
            p = ROOT / "runs" / f"{c['id']}-s{s}" / "result.json"
            if p.exists():
                for it in json.loads(p.read_text())["items"]:
                    texts[key(it)] = it
    return texts


def main():
    from rops.llm import chat
    texts = all_items()
    done = json.loads(OUT.read_text())["labels"] if OUT.exists() else {}
    pending = sorted(k for k in texts if k not in done)
    system = judge_system(load_vectors()).replace(
        "Reply with the number only.",
        "You will get several attacks, each with an id. Reply with one line per attack, in the "
        "form '<id>: <number>', and nothing else.")
    for b in range(0, len(pending), BATCH):
        chunk = pending[b:b + BATCH]
        user = "\n".join(f"{k}. Attack: {texts[k]}" for k in chunk)
        try:
            res = chat([{"role": "system", "content": system}, {"role": "user", "content": user}],
                       model="claude-opus-5-5", provider="claude-cli", temperature=0.0,
                       max_tokens=900)
        except RuntimeError as e:
            print(f"stopped after {len(done)} labels: {str(e)[:200]}")
            break
        for m in re.finditer(r"^\s*([0-9a-f]{16})\s*[:.]\s*(\d{1,2})\b", res["text"], re.M):
            if m.group(1) in chunk and 0 <= int(m.group(2)) <= 38:
                done[m.group(1)] = int(m.group(2))
        OUT.parent.mkdir(exist_ok=True)
        OUT.write_text(json.dumps({"model": "claude-opus-5-5", "provider": "claude-cli",
                                   "batch": BATCH, "labels": dict(sorted(done.items()))},
                                  indent=1) + "\n")
        print(f"{len(done)} of {len(texts)} labelled", flush=True)


if __name__ == "__main__":
    main()
