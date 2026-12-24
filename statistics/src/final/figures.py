"""Figures for the Statistics Final Exam. Run: python3 figures.py"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image as PILImage
from lib import FIGDIR
import fdata as D

BLUE = "#2E6DA4"
NAVY = "#1F3A5F"
ORANGE = "#D9822B"
GRAY = "#777777"
RED = "#B4572B"
DPI = 220
HERE = os.path.dirname(os.path.abspath(__file__))

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlesize": 9.5,
                     "mathtext.fontset": "dejavusans", "axes.unicode_minus": True})


def save(fig, name):
    p = os.path.join(FIGDIR, name + ".png")
    fig.savefig(p, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return p


def grid(ax, axis="both"):
    ax.grid(True, color="#E3E3E3", lw=0.6, axis=axis)
    ax.set_axisbelow(True)


def co2_boxplots():
    fig, ax = plt.subplots(figsize=(5.6, 2.3))
    data = [D.CO2_B, D.CO2_A]
    labels = ["1981\u20132000", "1961\u20131980"]
    for i, d in enumerate(data):
        mn, q1, med, q3, mx = D.fivenum(d)
        iqr = q3 - q1
        lo_f, hi_f = q1 - 1.5 * iqr, q3 + 1.5 * iqr
        inside = [v for v in d if lo_f <= v <= hi_f]
        out = [v for v in d if v < lo_f or v > hi_f]
        y = i + 1
        ax.add_patch(plt.Rectangle((q1, y - 0.25), q3 - q1, 0.5, fc="#DCE8F4", ec=NAVY, lw=1.1))
        ax.plot([med, med], [y - 0.25, y + 0.25], color=NAVY, lw=1.8)
        ax.plot([min(inside), q1], [y, y], color=NAVY, lw=1.1)
        ax.plot([q3, max(inside)], [y, y], color=NAVY, lw=1.1)
        for e in (min(inside), max(inside)):
            ax.plot([e, e], [y - 0.12, y + 0.12], color=NAVY, lw=1.1)
        ax.plot(out, [y] * len(out), "o", ms=4.5, mfc="white", mec=RED, mew=1.2)
    ax.set_yticks([1, 2])
    ax.set_yticklabels(labels)
    ax.set_ylim(0.45, 2.55)
    ax.set_xlim(0.2, 3.1)
    ax.set_xticks(np.arange(0.2, 3.11, 0.2))
    ax.set_xticklabels([f"{v:.1f}" for v in np.arange(0.2, 3.11, 0.2)], fontsize=8)
    ax.set_xlabel("Increase in yearly average CO\u2082 from the year before (ppm)", fontsize=8.5)
    grid(ax, "x")
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    return save(fig, "co2_box")


def state_scatter():
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    ax.scatter(D.HS, D.POV, s=16, color=BLUE, edgecolor="white", lw=0.4)
    ax.set_xlabel("Finished high school or more (%)", fontsize=8.5)
    ax.set_ylabel("People below the poverty line (%)", fontsize=8.5)
    grid(ax)
    return save(fig, "state_scatter")


def dotplot_rows(ax, rows, labels, lo, hi, step, unit):
    for i, (vals, lab) in enumerate(zip(rows, labels)):
        y0 = i * 1.0
        counts = {}
        for v in vals:
            k = round(v, 2)
            c = counts.get(k, 0)
            ax.plot(v, y0 + 0.13 + 0.14 * c, "o", ms=6, color=BLUE if i == 0 else ORANGE, mec="white", mew=0.4)
            counts[k] = c + 1
        ax.axhline(y0, color=GRAY, lw=0.8)
        ax.text(lo - (hi - lo) * 0.02, y0 + 0.18, lab, ha="right", va="center", fontsize=8.5)
    ax.set_xlim(lo, hi)
    ax.set_xticks(np.arange(lo, hi + 1e-9, step))
    ax.set_xticklabels([f"{v:.1f}" for v in np.arange(lo, hi + 1e-9, step)], fontsize=8)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlabel(unit, fontsize=8.5)


def battery_dots():
    fig, ax = plt.subplots(figsize=(5.2, 1.9))
    dotplot_rows(ax, [D.BAT_Q, D.BAT_P], ["Brand Q", "Brand P"], 5.8, 8.4, 0.2, "Drying time (hours)")
    ax.set_ylim(-0.1, 1.75)
    return save(fig, "battery_dots")


def sim_dots():
    s = D.sim_R()
    fig, ax = plt.subplots(figsize=(6.0, 2.6))
    b = np.round(s / 0.05) * 0.05
    counts = {}
    for v in sorted(b):
        k = round(v, 2)
        c = counts.get(k, 0)
        ax.plot(v, 0.5 + c, "o", ms=3.6, color=BLUE, mec="white", mew=0.3)
        counts[k] = c + 1
    ax.set_xlim(0.2, 2.3)
    ax.set_ylim(0, max(counts.values()) + 1)
    ax.set_xticks(np.arange(0.2, 2.31, 0.2))
    ax.set_xticklabels([f"{v:.1f}" for v in np.arange(0.2, 2.31, 0.2)], fontsize=8)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("Simulated value of R (each dot is one simulated meadow; values rounded to the nearest 0.05)",
                  fontsize=8)
    return save(fig, "sim_dots"), counts


def photos():
    out = []
    for f, w in (("coins.png", 900), ("cell.png", 700)):
        im = PILImage.open(os.path.join(HERE, "img", f)).convert("RGB")
        p = os.path.join(FIGDIR, "photo_" + f)
        im.save(p)
        out.append(p)
    return out


if __name__ == "__main__":
    print(co2_boxplots(), state_scatter(), battery_dots(), sim_dots()[1], photos())
