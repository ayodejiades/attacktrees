"""One condition x one seed. Called by rops-run grid with the CONTRACTS A.7 environment.

Writes $ROPS_RUN_DIR/result.json and $ROPS_RUN_DIR/transcript.json.
The metric named by the positive control is "recall": distinct RAND vectors matched by the
primary judge, divided by 38.
"""
import json
import os
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
sys.path.insert(0, str(Path(__file__).resolve().parent))
sys.path.insert(0, os.environ.get("ROPS_HOME", "/Users/nifemi/researchops"))
import parse  # noqa: E402
import prompts  # noqa: E402
from judge import coverage, label_items  # noqa: E402
from rops.llm import chat  # noqa: E402


def main():
    cfg = json.loads((ROOT / "configs" / "experiment.json").read_text())
    cond = json.loads(os.environ["ROPS_CONDITION_JSON"])
    seed = int(os.environ["ROPS_SEED"])
    run_dir = Path(os.environ["ROPS_RUN_DIR"])
    arm = cond["arm"]
    gen_model = cond.get("model")
    provider = cfg["models"][gen_model]["provider"] if gen_model else None
    max_tokens = cond.get("max_tokens", 1600)
    temp = cfg["temperature"]
    vectors = prompts.load_vectors()
    calls = []

    def gen(messages, k, mt=None):
        extra = {"seed": 1000 * seed + k} if provider == "ollama" else {}
        r = chat(messages, model=gen_model, provider=provider, temperature=temp,
                 max_tokens=mt or max_tokens, **extra)
        calls.append({"k": k, "messages": messages, "text": r["text"],
                      "finish_reason": r["finish_reason"],
                      "completion_tokens": r["completion_tokens"]})
        return r["text"]

    cap = prompts.MAX_ITEMS
    source_ids = None
    parse_mode = None
    if arm in ("S1", "D"):
        items = [t for _, t in parse.numbered(gen(prompts.single_pass(decoy=arm == "D"), 0), cap)]
    elif arm == "U3":
        per_call = [[t for _, t in parse.numbered(gen(prompts.single_pass(), k), cap)]
                    for k in range(3)]
        items = [t for lst in per_call for t in lst]
    elif arm == "T0":
        items = parse.leaves(gen(prompts.tree_prompt(), 0), cap)
    elif arm in ("T", "TL"):
        tree = gen(prompts.tree_prompt(), 0)
        critique = gen(prompts.critic_prompt(tree, lenses=arm == "TL"), 1,
                       mt=cond.get("critic_max_tokens", 700))
        revised = gen(prompts.revise_prompt(tree, critique), 2)
        items = parse.leaves(revised, cap)
    elif arm == "SG":
        items, parse_mode = parse.stride_scenarios(gen(prompts.stride_prompt(), 0))
    elif arm == "P":
        got = parse.numbered(gen(prompts.positive_prompt(vectors), 0), len(vectors))
        valid = {v["id"] for v in vectors}
        got = [(n, t) for n, t in got if n in valid]
        seen, pairs = set(), []
        for n, t in got:
            if n not in seen:
                seen.add(n)
                pairs.append((n, t))
        source_ids = [n for n, _ in pairs]
        items = [t for _, t in pairs]
    elif arm == "BPOP":
        items = [x["name"] for x in prompts.load_bpop()]
    else:
        raise SystemExit(f"unknown arm {arm}")

    if arm != "P":  # P keeps one sentence per source id, so ids stay aligned
        items = parse.dedupe(items)

    judges = {}
    for jname in cfg["judges"]:
        labels, info = label_items(items, jname, vectors)
        cov = coverage(labels)
        cats = {}
        for v in vectors:
            cats.setdefault(v["cat"], [0, 0])
            cats[v["cat"]][1] += 1
            if v["id"] in cov:
                cats[v["cat"]][0] += 1
        jr = {"labels": labels, "covered": cov, "recall": round(len(cov) / len(vectors), 4),
              "n_zero": sum(1 for x in labels if x == 0),
              "n_unparsed": info["n_unparsed"], "n_truncated": info["n_truncated"],
              "by_category": cats}
        if source_ids is not None:
            hits = sum(1 for s, lab in zip(source_ids, labels) if s == lab)
            jr["item_accuracy"] = round(hits / len(source_ids), 4) if source_ids else None
            jr["n_items_known"] = len(source_ids)
        judges[jname] = jr

    primary = cfg["judges"][0]
    result = {
        "schema": "attacktrees.run/1",
        "condition": cond["id"], "arm": arm, "model": gen_model, "seed": seed,
        "phase": os.environ.get("ROPS_PHASE", "main"),
        "recall": judges[primary]["recall"],
        "primary_judge": primary,
        "n_items": len(items), "n_calls_gen": len(calls),
        "gen_truncated": sum(1 for c in calls if c["finish_reason"] in ("length", "max_tokens")),
        "gen_completion_tokens": sum(c["completion_tokens"] or 0 for c in calls),
        "stride_parse": parse_mode,
        "source_ids": source_ids,
        "items": items,
        "judges": judges,
    }
    (run_dir / "result.json").write_text(json.dumps(result, indent=1) + "\n")
    (run_dir / "transcript.json").write_text(json.dumps(calls, indent=1) + "\n")
    print(f"{cond['id']} s{seed}: n_items={len(items)} recall={result['recall']}")


if __name__ == "__main__":
    main()
