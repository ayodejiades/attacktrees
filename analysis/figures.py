"""Figures and captions from results/claims.partial and runs/.

Run: make figures  (uv run --with matplotlib python3 analysis/figures.py)
"""
import glob
import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

sys.path.insert(0, str(Path(__file__).resolve().parent))
from at_common import CATS, ROOT, VECTORS, covered, runs, slug  # noqa: E402

ARMS = [("S1", "S1 single pass"), ("U3", "U3 3 passes merged"), ("T0", "T0 tree, no critic"),
        ("T", "T tree + critic"), ("TL", "TL tree + lens critic"), ("SG", "SG STRIDE-GPT")]
MODEL = {"L": ("llama3.1:8b", "#c0392b"), "Q": ("qwen2.5:7b", "#2c7fb8")}
SHORT_CAT = {
    "Running unauthorized code": "Unauthorized code",
    "Compromising existing credentials": "Credentials",
    "Undermining the access control system itself": "Access control",
    "Bypassing primary security system altogether": "Bypass",
    "AI-specific attack vectors": "AI-specific",
    "Nontrivial access to data or networks": "Networks / signals",
    "Unauthorized physical access to systems": "Physical access",
    "Supply chain attacks": "Supply chain",
    "Human intelligence": "Human intelligence",
}


def claims():
    out = {}
    for f in sorted(glob.glob(str(ROOT / "results/claims.partial/*.json"))):
        for c in json.loads(Path(f).read_text()):
            out[c["id"]] = c
    return out


def get(C, cid):
    c = C.get(cid)
    if not c:
        return None, None, None
    ci = c.get("ci") or [None, None]
    return c["value"], ci[0], ci[1]


def fig1(C):
    fig, ax = plt.subplots(figsize=(8, 4.2))
    for k, (sfx, (name, col)) in enumerate(MODEL.items()):
        xs, ys, los, his = [], [], [], []
        for i, (arm, _) in enumerate(ARMS):
            v, lo, hi = get(C, f"recall.{slug(arm + '-' + sfx)}")
            if v is None:
                continue
            xs.append(i + (k - 0.5) * 0.28)
            ys.append(v)
            los.append(v - lo)
            his.append(hi - v)
        ax.errorbar(xs, ys, yerr=[los, his], fmt="o", color=col, capsize=3, label=name)
    refs = [("recall.d_l", "decoy (bakery site), llama3.1", "#7f7f7f", "--"),
            ("recall.bpop", "30 most used ATT&CK techniques", "#7f7f7f", ":"),
            ("recall.p", "positive control P", "#2ca02c", "-.")]
    for cid, label, col, ls in refs:
        v, _, _ = get(C, cid)
        if v is not None:
            ax.axhline(v, color=col, ls=ls, lw=1, label=label)
    ax.set_xticks(range(len(ARMS)))
    ax.set_xticklabels([a[1] for a in ARMS], rotation=20, ha="right", fontsize=8)
    ax.set_ylabel("recall of RAND's 38 vectors")
    ax.set_ylim(0, 1)
    ax.legend(fontsize=7, loc="upper left", ncol=2, frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(ROOT / "figures/fig1_recall_by_arm.png", dpi=200)
    plt.close(fig)


def fig2():
    rows = [(f"{arm}-L", f"{arm} (llama3.1)") for arm, _ in ARMS] + [("D-L", "decoy (llama3.1)"),
                                                                    ("BPOP", "ATT&CK top 30")]
    rows = [(c, lab) for c, lab in rows if runs(c)]
    size = {c: sum(1 for v in VECTORS if v["cat"] == c) for c in CATS}
    mat = []
    for cond, _ in rows:
        cov = list(covered(cond).values())
        mat.append([sum(sum(1 for v in VECTORS if v["cat"] == c and v["id"] in s) for s in cov)
                    / (size[c] * len(cov)) for c in CATS])
    fig, ax = plt.subplots(figsize=(8, 3.6))
    im = ax.imshow(mat, cmap="Blues", vmin=0, vmax=1, aspect="auto")
    for i, row in enumerate(mat):
        for j, x in enumerate(row):
            ax.text(j, i, f"{x:.2f}", ha="center", va="center", fontsize=6.5,
                    color="white" if x > 0.6 else "black")
    ax.set_xticks(range(len(CATS)))
    ax.set_xticklabels([f"{SHORT_CAT[c]} ({size[c]})" for c in CATS], rotation=30, ha="right", fontsize=7)
    ax.set_yticks(range(len(rows)))
    ax.set_yticklabels([lab for _, lab in rows], fontsize=7)
    fig.colorbar(im, ax=ax, fraction=0.025, label="recall within category")
    fig.tight_layout()
    fig.savefig(ROOT / "figures/fig2_category_heatmap.png", dpi=200)
    plt.close(fig)


def fig3():
    conds = [f"{arm}-L" for arm, _ in ARMS if runs(f"{arm}-L")]
    freq = []
    for v in VECTORS:
        hits = sum(1 for c in conds for s in covered(c).values() if v["id"] in s)
        total = sum(len(covered(c)) for c in conds)
        freq.append(hits / total if total else 0)
    order = sorted(range(len(VECTORS)), key=lambda i: freq[i])
    fig, ax = plt.subplots(figsize=(7, 7.5))
    cols = plt.get_cmap("tab10")
    ax.barh(range(len(order)), [freq[i] for i in order],
            color=[cols(CATS.index(VECTORS[i]["cat"])) for i in order])
    ax.set_yticks(range(len(order)))
    ax.set_yticklabels([f"{VECTORS[i]['id']}. {VECTORS[i]['name'][:48]}" for i in order], fontsize=6)
    ax.set_xlabel("share of llama3.1 generator runs (all six arms) that cover the vector")
    ax.set_xlim(0, 1)
    handles = [plt.Rectangle((0, 0), 1, 1, color=cols(k)) for k in range(len(CATS))]
    ax.legend(handles, [SHORT_CAT[c] for c in CATS], fontsize=6, loc="lower right", frameon=False)
    ax.spines[["top", "right"]].set_visible(False)
    fig.tight_layout()
    fig.savefig(ROOT / "figures/fig3_vector_coverage.png", dpi=200)
    plt.close(fig)


def main():
    (ROOT / "figures").mkdir(exist_ok=True)
    C = claims()
    fig1(C)
    fig2()
    fig3()
    captions = {
        "fig1_recall_by_arm.png": "Recall of RAND's 38 model-weight attack vectors by generation setup "
        "(mean over seeds, 95% bootstrap interval; primary judge qwen2.5:7b). U3 and T/TL each use three "
        "generator calls. Horizontal lines: the positive control P, the bakery-website decoy, and the "
        "30 most used ATT&CK techniques.",
        "fig2_category_heatmap.png": "Recall within each of RAND's nine attack categories for every "
        "llama3.1 arm, pooled over seeds (number of vectors per category in brackets).",
        "fig3_vector_coverage.png": "How often each of the 38 vectors is covered across all llama3.1 "
        "generator runs, coloured by RAND category; vectors at the bottom are the blind spots.",
    }
    (ROOT / "figures/captions.json").write_text(json.dumps(captions, indent=1) + "\n")
    print("figures written")


if __name__ == "__main__":
    main()
