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


def fig4(C):
    """Study design: the five generation setups, their calls, and how every item is scored."""
    from matplotlib.patches import FancyBboxPatch
    n_lens = int(get(C, "design.n_lenses")[0])
    max_items = int(get(C, "design.max_items")[0])
    n_vec = int(get(C, "design.n_vectors")[0])
    fig, ax = plt.subplots(figsize=(8, 4.4))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 62)
    ax.axis("off")
    colors = {"list": "#fde0c5", "tree": "#d4e6f1", "critic": "#f9d5d3", "out": "#e8f6e3"}

    def box(x, y, w, h, text, kind, fs=7):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0.4,rounding_size=1.2",
                                    fc=colors[kind], ec="#555555", lw=0.8))
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center", fontsize=fs)

    def arrow(x0, x1, y):
        ax.annotate("", xy=(x1, y), xytext=(x0, y), arrowprops=dict(arrowstyle="->", lw=0.8, color="#555555"))

    rows = [
        ("S1", "single pass", [("list call", "list")], "1 call"),
        ("U3", "independent passes", [("list call\n×3, merged", "list")], "3 calls"),
        ("T0", "tree, no critic", [("tree call", "tree")], "1 call"),
        ("T", "tree + critic", [("tree call", "tree"), ("critic", "critic"), ("revision", "tree")], "3 calls"),
        ("TL", "tree + lens critic", [("tree call", "tree"), (f"critic with\n{n_lens} lenses", "critic"),
                                      ("revision", "tree")], "3 calls"),
    ]
    ys = [52, 41, 30, 19, 8]
    for (arm, name, steps, calls), y in zip(rows, ys):
        ax.text(1, y + 2.5, arm, fontsize=9, fontweight="bold", va="center")
        ax.text(8, y + 3.6, name, fontsize=7, va="center")
        ax.text(8, y + 1.2, calls, fontsize=6.5, va="center", color="#555555")
        x = 27
        for k, (label, kind) in enumerate(steps):
            box(x, y, 11, 5, label, kind, fs=6.5)
            if k < len(steps) - 1:
                arrow(x + 11.8, x + 13.6, y + 2.5)
            x += 14.5
        arrow(x - 2.7, 70.5, y + 2.5)
    box(71.5, 6, 12, 51, f"items, capped\nat {max_items} per list\nor tree\n\n"
        f"each item\nlabelled by\na judge with\none of {n_vec}\nRAND vectors\nor none", "out", fs=6.8)
    arrow(84.3, 87.5, 31.5)
    box(88, 25, 11, 13, "recall:\nshare of\nthe vectors\ncovered", "out", fs=6.8)
    fig.tight_layout()
    fig.savefig(ROOT / "figures/fig4_design.png", dpi=200)
    plt.close(fig)


def fig5():
    """Recall against the number of items a run wrote, with the merged lists cut to every length."""
    import random
    from at_common import JUDGES, N_VEC
    j1 = JUDGES[0]
    shapes = {"S1": "o", "U3": "s", "T0": "v", "T": "^", "TL": "D"}
    cols = {"S1": "#e6550d", "U3": "#a63603", "T0": "#6baed6", "T": "#2171b5", "TL": "#08306b"}
    fig, axes = plt.subplots(1, 2, figsize=(8, 3.6), sharey=True)
    for ax, (sfx, (name, _)) in zip(axes, MODEL.items()):
        u3 = [r["judges"][j1]["labels"] for r in runs(f"U3-{sfx}").values()]
        if u3:
            rng = random.Random(0)
            top = min(len(x) for x in u3 if x)
            ks = list(range(1, top + 1))
            curve = []
            for k in ks:
                vals = []
                for labels in u3:
                    if len(labels) >= k:
                        vals += [len({z for z in rng.sample(labels, k) if z}) / N_VEC for _ in range(50)]
                curve.append(sum(vals) / len(vals) if vals else None)
            pts = [(k, c) for k, c in zip(ks, curve) if c is not None]
            ax.plot([p[0] for p in pts], [p[1] for p in pts], color="#999999", lw=1.2,
                    label="merged lists cut to k items")
        for arm in shapes:
            rr = runs(f"{arm}-{sfx}")
            if rr:
                ax.scatter([r["n_items"] for r in rr.values()], [r["judges"][j1]["recall"] for r in rr.values()],
                           marker=shapes[arm], color=cols[arm], s=22, label=arm, zorder=3)
        ax.set_title(f"generator {name}", fontsize=8)
        ax.set_xlabel("items the run wrote", fontsize=8)
        ax.set_xlim(0, 100)
        ax.set_ylim(0, 1)
        ax.tick_params(labelsize=7)
        ax.spines[["top", "right"]].set_visible(False)
    axes[0].set_ylabel("recall of RAND's 38 vectors", fontsize=8)
    axes[1].legend(fontsize=6.5, frameon=False, loc="upper left")
    fig.tight_layout()
    fig.savefig(ROOT / "figures/fig5_recall_vs_items.png", dpi=200)
    plt.close(fig)


def main():
    (ROOT / "figures").mkdir(exist_ok=True)
    C = claims()
    fig1(C)
    fig2()
    fig3()
    fig4(C)
    fig5()
    captions = {
        "fig1_recall_by_arm.png": "Recall of RAND's 38 model-weight attack vectors by generation setup "
        "(mean over seeds, 95% bootstrap interval; primary judge qwen2.5:7b). U3 and T/TL each use three "
        "generator calls. Horizontal lines: the positive control P, the bakery-website decoy, and the "
        "30 most used ATT&CK techniques.",
        "fig2_category_heatmap.png": "Recall within each of RAND's nine attack categories for every "
        "llama3.1 arm, pooled over seeds (number of vectors per category in brackets).",
        "fig3_vector_coverage.png": "How often each of the 38 vectors is covered across all llama3.1 "
        "generator runs, coloured by RAND category; vectors at the bottom are the blind spots.",
        "fig4_design.png": "The five generation setups. U3, T and TL each use three generator calls; "
        "every item any setup writes is labelled by the same judges, and recall is the share of RAND's "
        "vectors covered.",
        "fig5_recall_vs_items.png": "Recall of each run against the number of items it wrote (primary judge). "
        "The grey line is the merged lists cut at random to k items: the tree "
        "runs sit on it, so they lose by writing fewer items, not by writing worse ones.",
    }
    (ROOT / "figures/captions.json").write_text(json.dumps(captions, indent=1) + "\n")
    print("figures written")


if __name__ == "__main__":
    main()
