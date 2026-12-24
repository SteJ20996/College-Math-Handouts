"""Figures for Statistics Midterm 2. Run: python3 figures.py
Photos come from images/ (public domain or CC0, see the credits page). Graphs of the exam's own data are drawn here."""
import os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from PIL import Image
from lib import FIGDIR
import data as D
from stat10 import reg

HERE = os.path.dirname(os.path.abspath(__file__))
BLUE = "#2E6DA4"; NAVY = "#1F3A5F"; ORANGE = "#D9822B"; GRAY = "#777777"
DPI = 220
plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlesize": 9.5,
                     "mathtext.fontset": "dejavusans", "axes.unicode_minus": True})


def save(fig, name):
    p = os.path.join(FIGDIR, name + ".png")
    fig.savefig(p, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def grid(ax, axis="both"):
    ax.grid(True, axis=axis, color="#E3E3E3", lw=0.6)
    ax.set_axisbelow(True)


def dotplot(ax, vals, step, color=BLUE, size=16):
    vals = np.round(np.array(vals) / step).astype(int)
    seen = {}
    for v in vals:
        seen[v] = seen.get(v, 0) + 1
        ax.scatter(v * step, seen[v], s=size, color=color, edgecolor="white", linewidth=0.4, zorder=3)
    return max(seen.values())


def photos():
    """Copy the sourced photos into the build folder (trimmed and resized, nothing else changed)."""
    for src, name, box in [("coffee.png", "ph_coffee", None), ("hubble_deep_field.jpg", "ph_hubble", None),
                           ("rocket.jpg", "ph_rocket", None), ("chelsea.png", "ph_cat", None)]:
        im = Image.open(os.path.join(HERE, "images", src)).convert("RGB")
        if box:
            im = im.crop(box)
        im.save(os.path.join(FIGDIR, name + ".png"))


def q3_dot():
    d = np.round(np.array(D.Q3_LOW) - np.array(D.Q3_REF), 2)
    fig, ax = plt.subplots(figsize=(4.8, 1.25))
    top = dotplot(ax, d, 0.1, size=22)
    ax.set_xlim(-0.45, 0.95)
    ax.set_ylim(0.4, top + 0.7)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    t = np.round(np.arange(-0.4, 0.95, 0.2), 1)
    ax.set_xticks(t)
    ax.set_xticks(np.round(np.arange(-0.4, 0.95, 0.1), 1), minor=True)
    ax.set_xticklabels(["0" if abs(v) < 1e-9 else f"{v:.1f}".replace("-", "\u2212") for v in t], fontsize=8)
    ax.set_xlabel("Difference (low-cost \u2212 reference), \u00b0C")
    save(fig, "q3_dot")


def q5_plots():
    x = np.array(D.Q5_X); y = np.array(D.Q5_Y)
    r = reg(x, y)
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.25))
    ax = axs[0]
    ax.scatter(x, y, s=18, color=BLUE, zorder=3)
    xs = np.array([32, 72])
    ax.plot(xs, r["a"] + r["b"] * xs, color=ORANGE, lw=1.4)
    ax.set_xlabel("Open hours per week")
    ax.set_ylabel("Visits per week (hundreds)")
    ax.set_title("(a) Scatterplot with the least-squares line")
    ax.set_xlim(30, 74); ax.set_ylim(6, 27)
    grid(ax)
    ax = axs[1]
    ax.scatter(x, r["res"], s=18, color=BLUE, zorder=3)
    ax.axhline(0, color=GRAY, lw=0.9)
    ax.set_xlabel("Open hours per week")
    ax.set_ylabel("Residual")
    ax.set_title("(b) Residual plot")
    ax.set_xlim(30, 74); ax.set_ylim(-7.5, 7.5)
    grid(ax)
    fig.tight_layout(w_pad=2.5)
    save(fig, "q5_plots")


def q5_sim():
    sims = D.sim_slopes()
    fig, ax = plt.subplots(figsize=(6.3, 2.55))
    top = dotplot(ax, sims, 0.01, size=9)
    ax.set_xlim(-0.32, 0.32)
    ax.set_ylim(0, top + 1.5)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    t = np.round(np.arange(-0.30, 0.31, 0.05), 2)
    ax.set_xticks(t)
    ax.set_xticklabels([f"{abs(v) if abs(v) < 1e-9 else v:.2f}".replace("-", "\u2212") for v in t], fontsize=8)
    ax.set_xlabel("Simulated slope (hundreds of visits per open hour)")
    ax.set_title("200 simulated slopes when there is no association", fontsize=9.5)
    grid(ax, "x")
    save(fig, "q5_sim")


if __name__ == "__main__":
    photos(); q3_dot(); q5_plots(); q5_sim()
    print("figures done")
