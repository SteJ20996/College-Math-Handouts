"""All figures for Statistics Handout 4. Run: python3 figures.py"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Ellipse, Rectangle
from lib import FIGDIR
from data4 import sim

BLUE = "#2E6DA4"
NAVY = "#1F3A5F"
ORANGE = "#D9822B"
GREEN = "#4E9A6A"
LIGHT = "#E8F0F8"
PEACH = "#FBEFE7"
LGREEN = "#E9F5EE"
GRAY = "#777777"
LGRAY = "#D5D5D5"
RED = "#B4572B"
DPI = 220

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlesize": 9.5,
                     "mathtext.fontset": "dejavusans", "axes.unicode_minus": True})


def save(fig, name):
    p = os.path.join(FIGDIR, name + ".png")
    fig.savefig(p, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return p


def blank(w, h):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(-0.015, 1.015)
    ax.set_ylim(-0.02, 1.02)
    ax.axis("off")
    return fig, ax


# ------------------------------------------------------------------ flowchart helpers
def bx(ax, x, y, text, w=0.15, h=0.12, fc=LIGHT, ec=NAVY, fs=8.2, bold=False):
    p = FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.008,rounding_size=0.02",
                       fc=fc, ec=ec, lw=1.0)
    ax.add_patch(p)
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color="#1a1a1a",
            fontweight="bold" if bold else "normal", linespacing=1.15)
    return (x, y, w, h)


def arrow(ax, b1, b2, color=NAVY):
    x1, y1, w1, h1 = b1
    x2, y2, w2, h2 = b2
    ax.annotate("", xy=(x2 - w2 / 2, y2), xytext=(x1 + w1 / 2, y1),
                arrowprops=dict(arrowstyle="-|>", color=color, lw=1.0, shrinkA=1, shrinkB=1, mutation_scale=9))


def crd(name, units, groups, response, title=None, w=7.2):
    """groups: list of (group text, treatment text)."""
    n = len(groups)
    h = 0.55 + 0.62 * n
    fig, ax = blank(w, h)
    ys = [0.5] if n == 1 else list(np.linspace(0.86, 0.14, n)) if n > 2 else [0.75, 0.25]
    bh = min(0.22, 0.62 / n)
    u = bx(ax, 0.08, 0.5, units, w=0.145, h=0.32, fc=PEACH, ec=RED)
    ra = bx(ax, 0.27, 0.5, "Random\nassignment", w=0.13, h=0.22, fc=LGREEN, ec=GREEN, bold=True)
    arrow(ax, u, ra)
    c = bx(ax, 0.91, 0.5, response, w=0.16, h=0.32, fc=PEACH, ec=RED)
    for y, (g, t) in zip(ys, groups):
        gb = bx(ax, 0.47, y, g, w=0.17, h=bh)
        tb = bx(ax, 0.69, y, t, w=0.18, h=bh)
        arrow(ax, ra, gb)
        arrow(ax, gb, tb)
        arrow(ax, tb, c)
    if title:
        ax.set_title(title, fontsize=9.5)
    return save(fig, name)


def block_design(name, units, blocks, response, w=7.4, row_h=0.5):
    """blocks: list of (block text, [(group, treatment), ...])."""
    rows = sum(len(g) for _, g in blocks) + 0.8 * (len(blocks) - 1)
    h = 0.5 + row_h * rows
    fig, ax = blank(w, h)
    ys_all = []
    pos = 0.0
    total = rows
    u_y = 0.5
    centers = []
    for bt, gl in blocks:
        ys = [1 - (pos + i + 0.5) / total for i in range(len(gl))]
        ys = [0.06 + 0.88 * y for y in ys]
        ys_all.append(ys)
        centers.append(sum(ys) / len(ys))
        pos += len(gl) + 0.8
    bh = min(0.17, 0.6 / rows)
    u = bx(ax, 0.065, u_y, units, w=0.12, h=0.3, fc=PEACH, ec=RED)
    for (bt, gl), ys, cy in zip(blocks, ys_all, centers):
        b = bx(ax, 0.205, cy, bt, w=0.125, fs=7.8, h=max(bh * 1.25, 0.14), fc="#FFFFFF", ec=NAVY, bold=True)
        arrow(ax, u, b)
        ra = bx(ax, 0.35, cy, "Random\nassignment", w=0.125, h=max(bh * 1.15, 0.14), fc=LGREEN, ec=GREEN, fs=7.8)
        arrow(ax, b, ra)
        comp = bx(ax, 0.92, cy, response, w=0.155, fs=7.8, h=max(bh * 1.25, 0.14), fc=PEACH, ec=RED)
        for y, (g, t) in zip(ys, gl):
            gb = bx(ax, 0.53, y, g, w=0.16, h=bh)
            tb = bx(ax, 0.72, y, t, w=0.17, h=bh)
            arrow(ax, ra, gb)
            arrow(ax, gb, tb)
            arrow(ax, tb, comp)
    return save(fig, name)


def matched(name, units, step2, rows, response, w=7.2):
    """rows: list of (text1, text2) pairs for the two branches."""
    fig, ax = blank(w, 1.85)
    u = bx(ax, 0.08, 0.5, units, w=0.145, h=0.5, fc=PEACH, ec=RED)
    r = bx(ax, 0.29, 0.5, step2, w=0.17, h=0.5, fc=LGREEN, ec=GREEN)
    arrow(ax, u, r)
    c = bx(ax, 0.91, 0.5, response, w=0.16, h=0.5, fc=PEACH, ec=RED)
    for y, (t1, t2) in zip([0.79, 0.21], rows):
        a = bx(ax, 0.505, y, t1, w=0.17, h=0.34)
        b = bx(ax, 0.71, y, t2, w=0.17, h=0.34)
        arrow(ax, r, a)
        arrow(ax, a, b)
        arrow(ax, b, c)
    return save(fig, name)


# ------------------------------------------------------------------ Part 1
def pop_sample():
    fig, ax = blank(6.6, 2.4)
    ax.set_aspect("auto")
    rng = np.random.default_rng(1)
    ax.add_patch(Ellipse((0.25, 0.5), 0.44, 0.86, fc=LIGHT, ec=NAVY, lw=1.2))
    pts = []
    while len(pts) < 140:
        x, y = rng.uniform(0.04, 0.46), rng.uniform(0.1, 0.9)
        if ((x - 0.25) / 0.2) ** 2 + ((y - 0.5) / 0.39) ** 2 < 1:
            pts.append((x, y))
    pts = np.array(pts)
    pick = rng.choice(len(pts), 14, replace=False)
    ax.plot(pts[:, 0], pts[:, 1], "o", ms=3.2, color="#9DBEDD", mec="none")
    ax.plot(pts[pick, 0], pts[pick, 1], "o", ms=4.2, color=ORANGE, mec="white", mew=0.4)
    ax.text(0.25, 0.97, "Population: all the individuals we want to know about", ha="center", fontsize=8.5,
            color=NAVY, fontweight="bold")
    ax.text(0.25, 0.02, "parameter (a fixed number, usually unknown)", ha="center", fontsize=8, color=NAVY)
    ax.add_patch(Ellipse((0.8, 0.5), 0.22, 0.48, fc=PEACH, ec=RED, lw=1.2))
    rng2 = np.random.default_rng(5)
    ax.plot(0.8 + rng2.uniform(-0.07, 0.07, 14), 0.5 + rng2.uniform(-0.15, 0.15, 14), "o", ms=4.2,
            color=ORANGE, mec="white", mew=0.4)
    ax.text(0.8, 0.8, "Sample: the individuals\nwe actually measure", ha="center", fontsize=8.5, color=RED,
            fontweight="bold")
    ax.text(0.8, 0.18, "statistic (computed\nfrom the sample)", ha="center", va="top", fontsize=8, color=RED)
    ax.annotate("", xy=(0.685, 0.6), xytext=(0.47, 0.6),
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.1, mutation_scale=10))
    ax.text(0.578, 0.64, "choose a sample", ha="center", fontsize=8)
    ax.annotate("", xy=(0.47, 0.43), xytext=(0.685, 0.43),
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.1, mutation_scale=10, ls="--"))
    ax.text(0.578, 0.39, "use the statistic to\nestimate the parameter", ha="center", va="top", fontsize=8,
            color=GREEN)
    return save(fig, "pop_sample")


# ------------------------------------------------------------------ Part 3 sampling diagrams
def stratified():
    fig, ax = plt.subplots(figsize=(3.3, 2.5))
    ax.axis("off")
    rng = np.random.default_rng(3)
    names = ["Grade 9", "Grade 10", "Grade 11", "Grade 12"]
    for i, nm in enumerate(names):
        y0 = 3 - i
        ax.add_patch(Rectangle((0, y0), 10, 0.86, fc=LIGHT if i % 2 == 0 else "#F4F8FC", ec=NAVY, lw=0.8))
        ax.text(-0.25, y0 + 0.43, nm, ha="right", va="center", fontsize=8)
        xs = np.arange(0.5, 10, 0.75)[:13]
        ys = np.full(13, y0 + 0.43)
        pk = rng.choice(13, 3, replace=False)
        ax.plot(xs, ys, "o", ms=4.5, color="#9DBEDD", mec="none")
        ax.plot(xs[pk], ys[pk], "o", ms=5.5, color=ORANGE, mec="white", mew=0.4)
    ax.set_xlim(-2.4, 10.2)
    ax.set_ylim(-0.1, 4.0)
    ax.set_title("Stratified: an SRS from every stratum", fontsize=8.8)
    return save(fig, "stratified")


def cluster():
    fig, ax = plt.subplots(figsize=(3.3, 2.5))
    ax.axis("off")
    chosen = {(0, 2), (1, 0), (2, 3)}
    for r in range(3):
        for c in range(4):
            on = (r, c) in chosen
            ax.add_patch(Rectangle((c * 2.5, (2 - r) * 1.3), 2.2, 1.1, fc=PEACH if on else LIGHT,
                                   ec=RED if on else NAVY, lw=1.3 if on else 0.8))
            for k in range(6):
                ax.plot(c * 2.5 + 0.35 + (k % 3) * 0.75, (2 - r) * 1.3 + 0.3 + (k // 3) * 0.5, "o", ms=4.3,
                        color=ORANGE if on else "#9DBEDD", mec="white" if on else "none", mew=0.4)
    ax.set_xlim(-0.2, 10)
    ax.set_ylim(-0.2, 3.8)
    ax.set_title("Cluster: choose whole groups at random", fontsize=8.8)
    return save(fig, "cluster")


def systematic():
    fig, ax = plt.subplots(figsize=(6.4, 1.25))
    ax.axis("off")
    for i in range(40):
        on = (i + 1) % 8 == 3
        ax.add_patch(Rectangle((i * 1.0, 0), 0.85, 0.85, fc=PEACH if on else LIGHT, ec=RED if on else NAVY,
                               lw=1.2 if on else 0.6))
        if on or i in (0, 7, 39):
            ax.text(i + 0.425, -0.45, str(i + 1), ha="center", fontsize=7.5, color=RED if on else GRAY)
    ax.annotate("random start: 3", xy=(2.4, 0.95), xytext=(2.4, 1.75), ha="center", fontsize=8, color=RED,
                arrowprops=dict(arrowstyle="-|>", color=RED, lw=0.9, mutation_scale=8))
    for a in (3, 11, 19, 27):
        ax.annotate("", xy=(a + 8 - 0.5, 1.0), xytext=(a - 0.5, 1.0),
                    arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=0.8, mutation_scale=7,
                                    connectionstyle="arc3,rad=-0.35"))
    ax.text(11.0, 1.95, "then every 8th", fontsize=8, color=GREEN, ha="center")
    ax.set_xlim(-0.5, 40.5)
    ax.set_ylim(-0.8, 2.3)
    return save(fig, "systematic")


# ------------------------------------------------------------------ Part 4 bias and variability
def dotstack(ax, vals, color=BLUE, step=0.01, ms=3.2):
    vals = np.round(np.asarray(vals) / step) * step
    u, c = np.unique(np.round(vals, 6), return_counts=True)
    for x, k in zip(u, c):
        ax.plot([x] * k, np.arange(1, k + 1), "o", ms=ms, color=color, mec="none")
    return c.max()


def bias_var():
    rng = np.random.default_rng(11)
    true = 0.60
    cases = [("Low bias, low variability", 0.60, 600), ("High bias, low variability", 0.69, 600),
             ("Low bias, high variability", 0.60, 60), ("High bias, high variability", 0.69, 60)]
    fig, axs = plt.subplots(2, 2, figsize=(7.0, 3.7), sharex=True)
    for ax, (t, p, n) in zip(axs.flat, cases):
        v = rng.binomial(n, p, 80) / n
        top = dotstack(ax, v, ms=2.4)
        ax.axvline(true, color=ORANGE, lw=1.4, ls="--")
        ax.set_title(t, fontsize=8.8)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.set_ylim(0, max(top, 10) + 2)
        ax.set_xlim(0.38, 0.88)
    for ax in axs[1]:
        ax.set_xlabel("value of the sample proportion $\\hat{p}$")
    axs[0, 0].text(0.40, axs[0, 0].get_ylim()[1] * 0.8, "dashed line:\ntrue p = 0.60", color=ORANGE, fontsize=7.5)
    fig.tight_layout(h_pad=1.2)
    return save(fig, "bias_var")


def sample_size():
    rng = np.random.default_rng(21)
    fig, axs = plt.subplots(2, 1, figsize=(6.4, 2.9), sharex=True)
    for ax, n in zip(axs, (25, 200)):
        v = rng.binomial(n, 0.4, 100) / n
        top = dotstack(ax, v, step=0.02 if n == 25 else 0.01, ms=2.8)
        ax.axvline(0.4, color=ORANGE, lw=1.3, ls="--")
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.set_ylim(0, top + 2)
        ax.set_title(f"100 random samples of size n = {n}", fontsize=8.8)
    axs[1].set_xlabel("sample proportion $\\hat{p}$ (true p = 0.40, dashed line)")
    axs[1].set_xlim(0.1, 0.72)
    fig.tight_layout()
    return save(fig, "sample_size")


def cp43():
    from data4 import WEEKLY
    fig, ax = plt.subplots(figsize=(7.6, 2.05))
    stages = [(1, "20 students met on\ncampus at 9 p.m.", BLUE, "o"), (9, "80 students met on\ncampus at 9 p.m.", GREEN, "s"),
              (17, "SRS of 80 students from\nthe college's list", NAVY, "D")]
    for start, lab, col, mk in stages:
        x = np.arange(start, start + 8)
        ax.plot(x, WEEKLY[start - 1:start + 7], mk, ms=4.6, color=col, mec="none")
        ax.text(start + 3.5, 1.0, lab, ha="center", va="top", fontsize=8, color=col, linespacing=1.15)
    for x in (8.5, 16.5):
        ax.axvline(x, color="#999999", lw=0.8)
    ax.axhline(0.35, color=ORANGE, lw=1.4, ls="--")
    ax.text(24.7, 0.355, "p = 0.35", color=ORANGE, fontsize=8, va="center", ha="left")
    ax.set_xlim(0.3, 24.6)
    ax.set_ylim(0.15, 1.02)
    ax.set_yticks([0.2, 0.4, 0.6, 0.8])
    ax.set_xticks([1, 4, 8, 9, 12, 16, 17, 20, 24])
    ax.tick_params(labelsize=7.6)
    ax.set_xlabel("week", fontsize=8)
    ax.set_ylabel("estimate $\\hat{p}$", fontsize=8)
    fig.tight_layout()
    return save(fig, "cp43")


# ------------------------------------------------------------------ Part 5 confounding
def confound(name, xlab, ylab, zlab):
    fig, ax = blank(5.2, 1.9)
    x = bx(ax, 0.17, 0.25, xlab, w=0.28, h=0.3)
    y = bx(ax, 0.83, 0.25, ylab, w=0.28, h=0.3)
    z = bx(ax, 0.5, 0.8, zlab, w=0.34, h=0.3, fc=PEACH, ec=RED)
    ax.annotate("", xy=(0.69, 0.25), xytext=(0.31, 0.25),
                arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.1, ls="--", mutation_scale=10))
    ax.text(0.5, 0.31, "association seen", ha="center", fontsize=8)
    ax.text(0.5, 0.11, "cause?", ha="center", fontsize=8, color=GRAY)
    ax.annotate("", xy=(0.2, 0.41), xytext=(0.36, 0.66),
                arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.1, mutation_scale=10))
    ax.annotate("", xy=(0.8, 0.41), xytext=(0.64, 0.66),
                arrowprops=dict(arrowstyle="-|>", color=RED, lw=1.1, mutation_scale=10))
    return save(fig, name)


# ------------------------------------------------------------------ Part 9 simulations
def simplot(name, key, xlabel, obs_label):
    diffs, obs, count = sim(key)
    from data4 import SIMS
    t, n, x1, _ = SIMS[key]
    fig, ax = plt.subplots(figsize=(6.2, 2.9))
    u, c = np.unique(np.round(diffs, 6), return_counts=True)
    for x, k in zip(u, c):
        col = ORANGE if x >= obs - 1e-5 else BLUE
        ax.plot([x] * k, np.arange(1, k + 1), "o", ms=3.6, color=col, mec="white", mew=0.3)
    ax.axvline(obs, color=RED, lw=1.1, ls="--", zorder=0)
    ax.text(obs + 0.015, c.max() * 0.95, obs_label, color=RED, fontsize=8, va="top")
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_ylim(0, c.max() + 2)
    ax.set_xlabel(xlabel)
    tk = sorted({(2 * x - t) / n for x in range(0, n + 1) if 0 <= t - x <= n})
    tk = [v for v in tk if -0.75 <= v <= 0.8]
    ax.set_xticks(tk)
    ax.set_xticklabels([f"{v:.1f}" if n == 10 else f"{v:.2f}" for v in tk], fontsize=7.5)
    ax.set_xlim(-0.78, 0.82)
    fig.tight_layout()
    return save(fig, name)


def main():
    pop_sample()
    stratified()
    cluster()
    systematic()
    bias_var()
    sample_size()
    cp43()
    confound("confound_generic", "Explanatory variable", "Response variable",
             "Other variable\n(linked to both)")
    confound("confound_music", "Music lessons", "School grades", "Family income")
    crd("crd_tomato", "60 tomato\nplants", [("Group 1\n20 plants", "Fertilizer A"),
                                            ("Group 2\n20 plants", "Fertilizer B"),
                                            ("Group 3\n20 plants", "No fertilizer\n(control)")],
        "Compare\ntomato weight\nper plant")
    block_design("block_exercise", "100\nvolunteers",
                 [("40\nmen", [("Group 1\n20 men", "New program"), ("Group 2\n20 men", "Usual routine")]),
                  ("60\nwomen", [("Group 3\n30 women", "New program"), ("Group 4\n30 women", "Usual routine")])],
                 "Compare\nweight loss")
    matched("matched_sunscreen", "6 volunteers\n(each uses\nboth creams)",
            "One random\ndigit for each\nperson: even\nor odd?",
            [("Even: A on left\narm, B on right", "Measure\nredness of\nboth arms"),
             ("Odd: A on right\narm, B on left", "Measure\nredness of\nboth arms")],
            "Compare\nredness:\nA \u2212 B for\neach person")
    simplot("sim_ex91", "ex91", "simulated difference in proportions improved (drug \u2212 placebo)",
            "observed 0.5")
    simplot("sim_cp92", "cp92", "simulated difference in proportions passing (new \u2212 old)",
            "observed 0.47")
    simplot("sim_cp93", "cp93", "simulated difference in proportions (group 1 \u2212 group 2)",
            "observed 0.13")
    # answer figures
    crd("ans_cp74", "40\nvolunteers", [("Group 1\n20 people", "Mint gum"), ("Group 2\n20 people", "No gum")],
        "Compare\nmemory test\nscores")
    block_design("ans_cp84", "36 plots\nof land",
                 [("12 sunny\nplots", [("4 plots", "Corn A"), ("4 plots", "Corn B"), ("4 plots", "Corn C")]),
                  ("24 shady\nplots", [("8 plots", "Corn A"), ("8 plots", "Corn B"), ("8 plots", "Corn C")])],
                 "Compare\ncorn yield", row_h=0.38)
    crd("ans_m9", "50\nvolunteers", [("Group 1\n25 students", "Study app"),
                                      ("Group 2\n25 students", "Word lists\n(usual way)")],
        "Compare\nvocabulary\ntest scores")
    block_design("ans_m10", "60 runners",
                 [("20\nbeginners", [("10 runners", "Program X"), ("10 runners", "Program Y")]),
                  ("40\nexperienced", [("20 runners", "Program X"), ("20 runners", "Program Y")])],
                 "Compare 5 km\ntime change", row_h=0.38)
    matched("ans_m11", "30 runners\n(each tests\nboth shoes)", "For each runner,\nflip a coin to\npick the order",
            [("Shoe A\nfirst week", "Shoe B\nsecond week"), ("Shoe B\nfirst week", "Shoe A\nsecond week")],
            "Compare\nA \u2212 B for\neach runner")


if __name__ == "__main__":
    main()
    print("figures done")
