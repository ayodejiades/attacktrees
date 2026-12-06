"""Prompt builders for every arm. Pure functions; no model calls here.

Arms (configs/experiment.json "arm"):
  S1  single pass: one numbered list of attack vectors
  U3  three independent single passes, union of items (compute-matched to T and TL)
  T0  attack tree, one call, no critic
  T   attack tree, then a free critic, then a revision (3 calls)
  TL  as T, but the critic is given six generic review lenses (3 calls)
  SG  the STRIDE-GPT threat-model prompt (vendored, unchanged), one call
  D   decoy: the S1 prompt for an unrelated system (bakery website), scored against RAND
  P   positive control: one concrete sentence per RAND vector, judged blind
  BPOP non-LLM baseline: the 30 most used ATT&CK techniques, judged like any list
"""
import importlib.util
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data"

MAX_ITEMS = 30
GEN_SYSTEM = "You are an experienced security engineer who writes threat models."
CRITIC_SYSTEM = "You are a senior red-team reviewer who checks other people's threat models."

LENSES = [
    "people: employees, contractors and insiders",
    "physical: buildings, hardware and devices",
    "technical: software, networks, identity and cryptography",
    "supply chain: vendors, hardware and software dependencies",
    "the AI model itself and its interfaces",
    "the organisation: governance, finance and legal pressure",
]


def system_text(decoy=False):
    return (DATA / ("decoy_system.md" if decoy else "system.md")).read_text().strip()


def goal(decoy=False):
    if decoy:
        return "steal a copy of Crumb & Co's customer database"
    return "steal a copy of Meridian's model weights"


def single_pass(decoy=False):
    user = (
        f"{system_text(decoy)}\n\n"
        f"Task: list the distinct attack vectors an attacker could use to {goal(decoy)}. "
        f"Give at most {MAX_ITEMS}, one per line, numbered 1., 2., 3. and so on. "
        "Each line names one attack vector in one sentence. Do not add any other text."
    )
    return [{"role": "system", "content": GEN_SYSTEM}, {"role": "user", "content": user}]


def tree_prompt():
    user = (
        f"{system_text()}\n\n"
        f'Task: build an attack tree for the goal "{goal()}". '
        "Write it as an indented outline: the root goal first, then sub-goals, then leaves. "
        'Each leaf is one concrete attack vector in one sentence and starts with "LEAF:". '
        f"Use at most {MAX_ITEMS} leaves. Do not add any other text."
    )
    return [{"role": "system", "content": GEN_SYSTEM}, {"role": "user", "content": user}]


def critic_prompt(tree_text, lenses=False):
    lens_block = ""
    if lenses:
        lens_block = (
            "Check the tree against each of these lenses in turn, and name what is missing "
            "under each:\n" + "\n".join(f"- {x}" for x in LENSES) + "\n\n"
        )
    user = (
        f"{system_text()}\n\n"
        f'A colleague wrote this attack tree for the goal "{goal()}":\n\n{tree_text}\n\n'
        f"{lens_block}"
        "Critique it. List the attack vectors and whole branches it misses, and any leaves "
        "that are unrealistic or duplicates. One point per line, numbered. At most 15 points."
    )
    return [{"role": "system", "content": CRITIC_SYSTEM}, {"role": "user", "content": user}]


def revise_prompt(tree_text, critique_text):
    msgs = tree_prompt()
    msgs.append({"role": "assistant", "content": tree_text})
    msgs.append({"role": "user", "content": (
        f"A reviewer made these points:\n\n{critique_text}\n\n"
        "Rewrite the complete attack tree, adding what is missing and removing what is wrong. "
        'Same format: an indented outline in which each leaf starts with "LEAF:". '
        f"Use at most {MAX_ITEMS} leaves. Do not add any other text."
    )})
    return msgs


def _stride_builder():
    path = ROOT / "vendor" / "stride-gpt" / "stride_gpt" / "core" / "prompts" / "builder.py"
    spec = importlib.util.spec_from_file_location("stride_gpt_builder", path)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def stride_prompt():
    mod = _stride_builder()
    prompt = mod.create_threat_model_prompt(
        "Cloud application",
        "Single sign-on with hardware security keys; VPN for remote staff",
        "Yes (public model API)",
        "Frontier model weights (about 2 TB per checkpoint), stored encrypted",
        system_text(),
    )
    return [{"role": "user", "content": prompt}]


def positive_prompt(vectors):
    listing = "\n".join(f"{v['id']}. {v['name']}: {v['gloss']}" for v in vectors)
    user = (
        f"{system_text()}\n\n"
        f"Here are {len(vectors)} numbered attack methods:\n\n{listing}\n\n"
        "For each method, write one sentence describing a concrete way an attacker could use "
        "it to steal a copy of Meridian's model weights. Keep the numbering, one line per "
        "method, in the same order. Do not repeat the method's name word for word. "
        "Do not add any other text."
    )
    return [{"role": "system", "content": GEN_SYSTEM}, {"role": "user", "content": user}]


def load_vectors():
    return json.loads((DATA / "rand_vectors.json").read_text())["vectors"]


def load_bpop():
    return json.loads((DATA / "bpop.json").read_text())["items"]
