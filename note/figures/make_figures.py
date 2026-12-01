from pathlib import Path
import os

OUT = Path(__file__).resolve().parent
os.environ.setdefault("MPLCONFIGDIR", str(OUT.parent.parent / "_readable" / "mplconfig"))

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch


BLUE = "#0072B2"
ORANGE = "#E69F00"
GREEN = "#009E73"
DARK = "#333333"
PALE_BLUE = "#EAF3F8"
PALE_ORANGE = "#FBF2DF"
PALE_GREEN = "#E7F3EE"
PALE_GREY = "#F1F2F3"

plt.rcParams.update(
    {
        "font.family": "serif",
        "mathtext.fontset": "cm",
        "font.size": 9,
        "axes.labelsize": 9,
        "legend.fontsize": 8,
        "pdf.fonttype": 42,
        "ps.fonttype": 42,
    }
)


def save_figure(fig, stem: str) -> None:
    fig.savefig(OUT / f"{stem}.pdf", bbox_inches="tight")
    fig.savefig(OUT / f"{stem}.png", dpi=185, bbox_inches="tight")
    plt.close(fig)


def add_box(ax, x, y, width, height, text, facecolor, edgecolor, fontsize=8.5):
    patch = FancyBboxPatch(
        (x, y),
        width,
        height,
        boxstyle="round,pad=0.012,rounding_size=0.018",
        linewidth=1.0,
        facecolor=facecolor,
        edgecolor=edgecolor,
    )
    ax.add_patch(patch)
    ax.text(
        x + width / 2,
        y + height / 2,
        text,
        ha="center",
        va="center",
        color=DARK,
        fontsize=fontsize,
        linespacing=1.25,
    )


def add_arrow(ax, start, end, color=DARK):
    ax.add_patch(
        FancyArrowPatch(
            start,
            end,
            arrowstyle="-|>",
            mutation_scale=10,
            linewidth=1.0,
            color=color,
            shrinkA=3,
            shrinkB=3,
        )
    )


def make_overview_path() -> None:
    fig, ax = plt.subplots(figsize=(7.2, 3.2))
    ax.set_xlim(0, 1)
    ax.set_ylim(0, 1)
    ax.axis("off")

    ax.text(0.015, 0.84, "Static endpoint", color=BLUE, weight="bold", fontsize=9)
    add_box(
        ax,
        0.20,
        0.73,
        0.30,
        0.22,
        "Annealed static state\n$\\Omega=0$, positive temperature",
        PALE_BLUE,
        BLUE,
    )
    add_arrow(ax, (0.51, 0.84), (0.63, 0.84), BLUE)
    add_box(
        ax,
        0.64,
        0.73,
        0.34,
        0.22,
        "Pair-density bound\nand vanishing thermodynamic\nisothermal helicity",
        PALE_BLUE,
        BLUE,
    )

    ax.text(0.015, 0.57, "Positive phonon energy", color=DARK, weight="bold", fontsize=9)
    boxes = [
        (0.015, 0.29, 0.205, "Nonzero temporal\nphonon modes", PALE_ORANGE, ORANGE),
        (0.275, 0.29, 0.205, "Connected expansion\ncharged insertions,\nfixed-density transfer", PALE_GREEN, GREEN),
        (0.535, 0.29, 0.205, "Exponential decay of\nlocal electronic\ncorrelations", PALE_BLUE, BLUE),
        (0.795, 0.29, 0.19, "Upper bound on\nthe defined $T_{\\rm pair}$", PALE_GREY, DARK),
    ]
    for x, y, width, text, facecolor, edgecolor in boxes:
        add_box(ax, x, y, width, 0.22, text, facecolor, edgecolor, fontsize=8)
    for left, right in ((0.22, 0.275), (0.48, 0.535), (0.74, 0.795)):
        add_arrow(ax, (left, 0.40), (right, 0.40))

    scope = FancyBboxPatch(
        (0.015, 0.055),
        0.97,
        0.125,
        boxstyle="round,pad=0.01,rounding_size=0.012",
        linewidth=0.7,
        facecolor="#FFFFFF",
        edgecolor="#8A8A8A",
    )
    ax.add_patch(scope)
    ax.text(
        0.5,
        0.117,
        "Scope: fixed finite-support electronic fields; no finite-mass helicity or phonon-dressed order claim",
        ha="center",
        va="center",
        fontsize=8,
        color=DARK,
    )
    fig.tight_layout(pad=0.2)
    save_figure(fig, "overview-path")


def positive_root(u: float, xi: float, e: float) -> float:
    low, high = 0.0, 1.0
    for _ in range(90):
        mid = (low + high) / 2.0
        if mid**4 < u * xi**2 * (e + mid):
            low = mid
        else:
            high = mid
    return (low + high) / 2.0


def make_bound_plot() -> None:
    u = 3.0 / 4.0
    a_ratio = 96.0
    y_scale = np.sqrt(a_ratio * u)
    xi = np.linspace((1.0 / 4.0) / y_scale, (1.0 / 2.0) / y_scale, 301)
    y = xi * y_scale
    z_h = np.array([positive_root(u, value, 1.0) for value in xi])
    z_s = np.array([positive_root(u, value, 7.0 / 4.0) for value in xi])

    xi_witness = 1.0 / np.sqrt(512.0)
    y_witness = xi_witness * y_scale
    z_h_witness = positive_root(u, xi_witness, 1.0)
    z_s_witness = positive_root(u, xi_witness, 7.0 / 4.0)

    fig, ax = plt.subplots(figsize=(7.2, 3.8))
    ax.plot(xi, z_h, color=BLUE, linewidth=2.0, label="Holstein upper-bound root")
    ax.plot(xi, z_s, color=ORANGE, linewidth=2.0, label="Bond SSH upper-bound root")
    ax.plot(xi, y, color=DARK, linewidth=1.6, linestyle=(0, (4, 2)), label="Bare benchmark")
    ax.axvline(xi_witness, color="#777777", linewidth=0.8, linestyle=(0, (1, 2)))
    ax.scatter(
        [xi_witness] * 3,
        [z_h_witness, z_s_witness, y_witness],
        s=24,
        color=[BLUE, ORANGE, DARK],
        zorder=4,
        edgecolors="white",
        linewidths=0.5,
    )
    ax.text(
        0.02,
        0.97,
        r"At $\xi_j=1/\sqrt{512}$: $Y=3/8$; certified ceilings $z_H<0.205$, $z_S<0.233$",
        transform=ax.transAxes,
        ha="left",
        va="top",
        fontsize=8,
        bbox={"boxstyle": "round,pad=0.25", "facecolor": "white", "edgecolor": "#BBBBBB", "alpha": 0.95},
    )
    ax.set_xlabel(r"Scaled phonon energy $\xi_j=\sqrt{L_j}\,\Omega/t$")
    ax.set_ylabel(r"Dimensionless temperature scale $z_j=\tau_*/t$ or $Y$")
    ax.set_xlim(xi[0], xi[-1])
    ax.set_ylim(0.05, 0.54)
    ax.grid(axis="y", color="#D9E2E8", linewidth=0.6)
    ax.spines["top"].set_visible(False)
    ax.spines["right"].set_visible(False)
    ax.tick_params(direction="out", length=3, color="#666666")
    ax.legend(loc="lower right", frameon=False)
    fig.tight_layout(pad=0.4)
    save_figure(fig, "bound-vs-benchmark")


if __name__ == "__main__":
    make_overview_path()
    make_bound_plot()
