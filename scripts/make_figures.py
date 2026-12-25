"""Draw all figures: python scripts/make_figures.py. Output: figures/*.svg, *.png."""

from pathlib import Path

import matplotlib as mpl

mpl.use("Agg")
import matplotlib.pyplot as plt

import youthneeds as ys

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "figures"
BLUE, ORANGE = "#257de0", "#e0601f"
INK, MUTED, GREY = "#191919", "#666666", "#a3a3a3"
mpl.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 9, "axes.titlesize": 9.5, "axes.titleweight": "bold",
    "axes.titlelocation": "left", "axes.edgecolor": "#c2c2c2", "axes.labelcolor": INK,
    "text.color": INK, "xtick.color": MUTED, "ytick.color": MUTED, "axes.spines.top": False,
    "axes.spines.right": False, "axes.grid": True, "grid.color": "#e7e7e7", "grid.linewidth": 0.7,
    "axes.axisbelow": True, "legend.frameon": False, "legend.fontsize": 8.5, "lines.linewidth": 2,
    "svg.hashsalt": "youth", "figure.constrained_layout.use": True, "savefig.facecolor": "white"})
C = ys.load_claims()
# Samples that are not known exactly or not people
SKIP = ("brands_know",)


def save(fig, name):
    fig.savefig(OUT / f"{name}.svg", metadata={"Date": None})
    fig.savefig(OUT / f"{name}.png", dpi=300)
    plt.close(fig)
    print(name)


def margins():
    """Shares of people with a known number of answers, with 95% intervals."""
    keys = [k for k, r in C.items() if r["unit"] == "%" and r["n"] and k not in SKIP]
    keys.sort(key=lambda k: (C[k]["n"], C[k]["value"]))
    fig, ax = plt.subplots(figsize=(7.6, 0.9 + 0.3 * len(keys)))
    for i, k in enumerate(keys):
        p, n = C[k]["value"] / 100, C[k]["n"]
        lo, hi = ys.wilson(p, n)
        color = ORANGE if n < 500 else BLUE
        ax.plot([100 * lo, 100 * hi], [i, i], color=color, lw=2.5, solid_capstyle="round")
        ax.plot(100 * p, i, "o", color=color, ms=6, mec="white", mew=1)
        ax.text(103, i, f"{n:,.0f}", va="center", ha="right", fontsize=8, color=MUTED)
    names = [f"{C[k]['metric']} ({C[k]['region']}, {C[k]['group'].split(',')[0]})" for k in keys]
    ax.set_yticks(range(len(keys)), names, color=INK, fontsize=8)
    ax.text(103, len(keys) - 0.4, "answers", ha="right", fontsize=8, color=MUTED)
    ax.set(xlim=(0, 104), ylim=(-0.6, len(keys)), xlabel="Share (%), with 95% interval")
    ax.grid(axis="y", visible=False)
    save(fig, "margins")


def protein_knowledge():
    """What people say they know, what they know and what they eat."""
    rows = [("say they know their protein need", C["protein_know"]["value"], GREY),
            ("can name it correctly", C["protein_right"]["value"], BLUE),
            ("eat at least 41 g a day", 100 - C["protein_low"]["value"], BLUE)][::-1]
    fig, ax = plt.subplots(figsize=(7.2, 1.9))
    ax.barh([r[0] for r in rows], [r[1] for r in rows], 0.62, color=[r[2] for r in rows])
    for i, r in enumerate(rows):
        ax.text(r[1] + 1, i, f"{r[1]:.0f}%", va="center", fontsize=8.5)
    ax.set(xlim=(0, 100), xlabel="Share of 1,250 adults in five Indian cities (%)")
    ax.tick_params(axis="y", colors=INK, length=0)
    ax.grid(axis="y", visible=False)
    save(fig, "protein_knowledge")


if __name__ == "__main__":
    margins()
    protein_knowledge()
