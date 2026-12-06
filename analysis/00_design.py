"""Design facts the paper states, read from the config, the data files and the prompts."""
import json
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
from at_common import CATS, CFG, N_VEC, ROOT, claim, write  # noqa: E402
import prompts  # noqa: E402


def main():
    claims = []
    conds = CFG["conditions"]
    claims.append(claim("design.temperature", CFG["temperature"]))
    claims.append(claim("design.judge_temperature", CFG["judge"]["temperature"]))
    claims.append(claim("design.num_ctx", CFG["num_ctx"], text="Ollama context window, tokens"))
    claims.append(claim("design.max_items", CFG["max_items"], text="cap on list items and tree leaves"))
    claims.append(claim("design.n_seeds", len(CFG["seeds"])))
    claims.append(claim("design.n_conditions", len(conds)))
    claims.append(claim("design.n_runs", len(conds) * len(CFG["seeds"])))
    claims.append(claim("design.control_threshold", CFG["positive_control"]["threshold"]))
    m = re.search(r"At most (\d+) points", prompts.critic_prompt("x")[1]["content"])
    claims.append(claim("design.critic_max_points", int(m.group(1))))
    claims.append(claim("design.n_lenses", len(prompts.LENSES)))
    claims.append(claim("design.calls_per_matched_arm", 3, text="U3: three lists; T and TL: tree, critic, revision"))
    claims.append(claim("design.n_vectors", N_VEC))
    claims.append(claim("design.n_categories", len(CATS)))
    bpop = json.loads((ROOT / "data" / "bpop.json").read_text())
    claims.append(claim("design.bpop.n", len(bpop["items"])))
    rel = re.search(r"v(\d+\.\d+)", bpop["source"]).group(1)
    claims.append(claim("design.bpop.attack_release", float(rel)))
    words = len((ROOT / "data" / "system.md").read_text().split())
    claims.append(claim("design.system_words", words, text="words in the Meridian system description"))
    src = (ROOT / "harness" / "run_one.py").read_text()
    stride = int(re.search(r'"seed":\s*(\d+)\s*\*\s*seed\s*\+\s*k', src).group(1))
    claims.append(claim("design.seed_stride", stride, text="Ollama seed = stride * run seed + call index"))
    write("00_design", claims)


if __name__ == "__main__":
    main()
