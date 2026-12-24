"""All figures for Statistics Handout 2. Run: python3 figures.py"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import norm, beta
from lib import FIGDIR

BLUE = "#2E6DA4"
NAVY = "#1F3A5F"
ORANGE = "#D9822B"
GREEN = "#4E9A6A"
SHADE = "#9DBEDD"
GRAY = "#777777"
DPI = 220

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlesize": 9.5,
                     "mathtext.fontset": "dejavusans"})


def save(fig, name):
    p = os.path.join(FIGDIR, name + ".png")
    fig.savefig(p, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return p


# ------------------------------------------------------------------ helpers
def normal_axes(ax, mu, sd, ticks_k=(-3, -2, -1, 0, 1, 2, 3), lim=3.6, labels=None, ylabel=False,
                tick_fmt="{:g}"):
    x = np.linspace(mu - lim * sd, mu + lim * sd, 600)
    y = norm.pdf(x, mu, sd)
    ax.plot(x, y, color=NAVY, lw=1.6)
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xlim(mu - lim * sd, mu + lim * sd)
    ax.set_ylim(0, y.max() * 1.25)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ticks = [mu + k * sd for k in ticks_k]
    ax.set_xticks(ticks)
    if labels is None:
        labels = [tick_fmt.format(round(t, 6)).replace("-", "\u2212") for t in ticks]
    ax.set_xticklabels(labels)
    return x, y


def shade(ax, mu, sd, a, b, color=SHADE, alpha=1.0):
    a = max(a, mu - 3.6 * sd)
    b = min(b, mu + 3.6 * sd)
    xs = np.linspace(a, b, 300)
    ax.fill_between(xs, norm.pdf(xs, mu, sd), color=color, alpha=alpha, lw=0)


def vline(ax, mu, sd, x, label=None, color=ORANGE, y_text=None, ha="center"):
    h = norm.pdf(x, mu, sd)
    ax.plot([x, x], [0, h], color=color, lw=1.2, ls="--")


def area_label(ax, x, y, text, color=NAVY, size=9, weight="bold"):
    ax.text(x, y, text, ha="center", va="center", color=color, fontsize=size, fontweight=weight)


def normal_panel(name_or_ax, mu, sd, shade_ranges, cut_labels, title=None, area_text=None, area_xy=None,
                 ticks_k=(-3, -2, -1, 0, 1, 2, 3), extra_ticks=(), figsize=(5.6, 2.3), unit=None,
                 tick_fmt="{:g}", xticks=None, cut_label_offset=0.06):
    own = isinstance(name_or_ax, str)
    if own:
        fig, ax = plt.subplots(figsize=figsize)
    else:
        ax = name_or_ax
    normal_axes(ax, mu, sd, ticks_k, tick_fmt=tick_fmt)
    if xticks is not None:
        ax.set_xticks([t for t, _ in xticks])
        ax.set_xticklabels([l for _, l in xticks])
    for a, b in shade_ranges:
        shade(ax, mu, sd, a, b)
    ymax = ax.get_ylim()[1]
    for xv, lab in cut_labels:
        ax.plot([xv, xv], [0, norm.pdf(xv, mu, sd)], color=ORANGE, lw=1.3)
        if not lab:
            continue
        if abs(xv - mu) < 1e-9:
            dx, ha = 0, "center"
        elif xv < mu:
            dx, ha = -0.12 * sd, "right"
        else:
            dx, ha = 0.12 * sd, "left"
        ax.text(xv + dx, norm.pdf(xv, mu, sd) + cut_label_offset * ymax, lab, ha=ha, va="bottom", color=ORANGE,
                fontsize=8.5, fontweight="bold")
    if area_text:
        ax.text(area_xy[0], area_xy[1] * ymax, area_text, ha="center", va="center", color=NAVY, fontsize=9,
                fontweight="bold")
    if title:
        ax.set_title(title)
    if unit:
        ax.set_xlabel(unit)
    if own:
        return save(fig, name_or_ax)


# ------------------------------------------------------------------ Part 1
def ogive(name, edges, counts, xlabel, title, guides=(), figsize=(5.6, 3.2)):
    cum = np.cumsum(counts) / np.sum(counts)
    xs = np.array(edges)
    ys = np.concatenate([[0], cum])
    fig, ax = plt.subplots(figsize=figsize)
    ax.plot(xs, ys, color=BLUE, lw=1.8, marker="o", ms=4.5)
    ax.set_xticks(edges)
    ax.set_yticks(np.linspace(0, 1, 11))
    ax.set_yticklabels([f"{int(round(v*100))}%" for v in np.linspace(0, 1, 11)])
    ax.set_ylim(0, 1.04)
    ax.set_xlim(edges[0], edges[-1] + (edges[1] - edges[0]) * 0.15)
    ax.grid(True, color="#DDDDDD", lw=0.6)
    ax.set_axisbelow(True)
    ax.set_xlabel(xlabel)
    ax.set_ylabel("Cumulative relative frequency")
    ax.set_title(title)
    for gx, gy in guides:
        ax.plot([edges[0], gx], [gy, gy], color=ORANGE, lw=1.1, ls="--")
        ax.plot([gx, gx], [0, gy], color=ORANGE, lw=1.1, ls="--")
    return save(fig, name)


def fig_ogive_commute():
    edges = [0, 10, 20, 30, 40, 50, 60, 70]
    counts = [8, 18, 24, 14, 9, 5, 2]
    return ogive("ogive_commute", edges, counts, "Commute time (minutes)", "Commute times of 80 workers",
                 guides=[(40, 0.80), (20 + 10 * 0.175 / 0.30, 0.5)])


def fig_ogive_run():
    edges = [15, 20, 25, 30, 35, 40, 45, 50]
    counts = [6, 18, 36, 30, 18, 9, 3]
    return ogive("ogive_run", edges, counts, "Finishing time (minutes)", "Finishing times of 120 runners", figsize=(4.0, 3.0))


# ------------------------------------------------------------------ Part 2
def fig_zscale():
    fig, ax = plt.subplots(figsize=(5.8, 1.7))
    ax.axhline(0, color="black", lw=0.9)
    for k in range(-3, 4):
        x = 78 + 6 * k
        ax.plot([x, x], [-0.12, 0.12], color="black", lw=0.9)
        ax.text(x, -0.35, f"{x}", ha="center", va="top", fontsize=9)
        ax.text(x, 0.55, f"z = {k}".replace("-", "\u2212"), ha="center", va="bottom", fontsize=8.5, color=BLUE)
    for x, nm, col in [(90, "Ari", ORANGE), (72, "Bea", GREEN), (78, "Cal", NAVY)]:
        ax.plot(x, 0, "o", color=col, ms=8, zorder=3)
        ax.text(x, 0.28 if nm != "Cal" else -0.0, "", fontsize=8)
    for x, nm, col, yl in [(90, "Ari (90)", ORANGE, -1.05), (72, "Bea (72)", GREEN, -1.05), (78, "Cal (78)", NAVY, -1.55)]:
        ax.plot([x, x], [-0.72, yl + 0.12], color=col, lw=0.8)
        ax.text(x, yl, nm, ha="center", va="top", color=col, fontsize=9, fontweight="bold")
    ax.text(57, 0.55, "z-score:", ha="right", va="bottom", fontsize=8.5, color=BLUE)
    ax.text(57, -0.35, "score:", ha="right", va="top", fontsize=9)
    ax.set_xlim(52, 104)
    ax.set_ylim(-2.0, 1.1)
    ax.axis("off")
    return save(fig, "zscale")


# ------------------------------------------------------------------ Part 3
def dotrow(ax, data, y0, color):
    vals, cnts = np.unique(data, return_counts=True)
    for v, c in zip(vals, cnts):
        for j in range(c):
            ax.plot(v, y0 + 0.35 * j, "o", color=color, ms=6.5)


def fig_transform():
    d = np.array([18, 22, 25, 25, 30, 36])
    fig, axes = plt.subplots(3, 1, figsize=(5.8, 3.9), sharex=True)
    sets = [(d, "Original times:  mean 26,  SD 6.3", BLUE),
            (d + 10, "Add 10 to every value:  mean 36,  SD 6.3", GREEN),
            (2 * d, "Multiply every value by 2:  mean 52,  SD 12.6", ORANGE)]
    for ax, (vals, t, col) in zip(axes, sets):
        dotrow(ax, vals, 0, col)
        ax.set_ylim(-0.3, 1.2)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.set_title(t, loc="left", fontsize=9, fontweight="bold", color=col)
        m = vals.mean()
        ax.plot([m, m], [-0.25, 0.9], color=NAVY, lw=1, ls=":")
        ax.text(m, 0.95, "mean", ha="center", fontsize=7.5, color=NAVY)
    axes[-1].set_xticks(range(10, 81, 10))
    axes[-1].set_xlim(12, 78)
    axes[-1].set_xlabel("Value")
    fig.tight_layout()
    return save(fig, "transform")


# ------------------------------------------------------------------ Part 4
def fig_hist_to_curve():
    rng = np.random.default_rng(3)
    data = rng.gamma(4.0, 2.0, 1000)
    fig, axes = plt.subplots(1, 2, figsize=(6.4, 2.4), sharey=True)
    bins = np.arange(0, 31, 2)
    for ax in axes:
        ax.hist(data, bins=bins, density=True, color=BLUE, edgecolor="white", alpha=0.85 if ax is axes[0] else 0.35)
        ax.set_xlim(0, 30)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.set_xlabel("Value")
    x = np.linspace(0, 30, 400)
    from scipy.stats import gamma
    axes[1].plot(x, gamma.pdf(x, 4, scale=2), color=NAVY, lw=2)
    axes[0].set_title("Histogram of 1,000 values")
    axes[1].set_title("A smooth density curve on top")
    fig.tight_layout()
    return save(fig, "hist_curve")


def fig_uniform_bus():
    fig, ax = plt.subplots(figsize=(5.6, 2.3))
    ax.fill_between([0, 12], [1 / 12, 1 / 12], color="white", edgecolor=NAVY, lw=1.6)
    ax.fill_between([4, 10], [1 / 12, 1 / 12], color=SHADE)
    ax.plot([0, 0, 12, 12], [0, 1 / 12, 1 / 12, 0], color=NAVY, lw=1.6)
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xlim(-1, 13.5)
    ax.set_ylim(0, 0.12)
    ax.set_xticks(range(0, 13, 2))
    ax.set_yticks([1 / 12])
    ax.set_yticklabels(["1/12"])
    ax.text(7, 1 / 24, "area = 6 × (1/12)\n= 0.5", ha="center", va="center", color=NAVY, fontsize=9, fontweight="bold")
    ax.set_xlabel("Waiting time (minutes)")
    ax.set_title("Uniform density curve from 0 to 12 minutes")
    return save(fig, "uniform_bus")


def fig_skew_curves():
    from scipy.stats import lognorm
    fig, axes = plt.subplots(1, 3, figsize=(6.8, 2.4))
    ln = lognorm(0.8)
    sym = (lambda x: norm.pdf(x, 2.5, 0.8), 2.5, 2.5)
    right = (lambda x: ln.pdf(x), ln.median(), ln.mean())
    left = (lambda x: ln.pdf(5.5 - x), 5.5 - ln.median(), 5.5 - ln.mean())
    x = np.linspace(0.001, 5.499, 600)
    for ax, (f, med, mean), t in zip(axes, [sym, right, left], ["Symmetric", "Skewed right", "Skewed left"]):
        y = f(x)
        ax.plot(x, y, color=NAVY, lw=1.6)
        ax.fill_between(x, y, color=SHADE, alpha=0.45)
        ax.axhline(0, color="black", lw=0.8)
        ax.set_ylim(-y.max() * 0.42, y.max() * 1.25)
        ax.set_xlim(0, 5.5)
        ax.spines["bottom"].set_visible(False)
        if abs(mean - med) < 1e-6:
            ax.plot([mean, mean], [0, f(mean)], color=ORANGE, lw=1.4)
            ax.text(mean, f(mean) + 0.08 * y.max(), "mean = median", ha="center", fontsize=7.5, color=ORANGE,
                    fontweight="bold")
        else:
            ax.plot([med, med], [0, f(med)], color=GREEN, lw=1.4)
            ax.plot([mean, mean], [0, f(mean)], color=ORANGE, lw=1.4, ls="--")
            for xv, lab, col, yy in [(med, "median", GREEN, -0.07), (mean, "mean", ORANGE, -0.24)]:
                ax.text(xv, y.max() * yy, lab, ha="center", va="top", fontsize=7.5, color=col, fontweight="bold")
        ax.set_xticks([])
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.set_title(t)
    fig.tight_layout()
    return save(fig, "skew_curves")


def fig_which_density():
    fig, axes = plt.subplots(1, 4, figsize=(6.8, 2.0))
    def finish(ax, xt, yt, ylim, t):
        ax.axhline(0, color="black", lw=0.8)
        ax.set_xticks(xt)
        ax.set_yticks(yt)
        ax.set_ylim(*ylim)
        ax.set_title(t)
    a = axes[0]
    a.plot([0, 0, 4, 4], [0, 0.25, 0.25, 0], color=NAVY, lw=1.6)
    a.set_xlim(-0.5, 4.5)
    finish(a, [0, 2, 4], [0, 0.25], (0, 0.4), "Curve A")
    a = axes[1]
    a.plot([0, 0, 2, 2], [0, 0.6, 0.6, 0], color=NAVY, lw=1.6)
    a.set_xlim(-0.5, 2.5)
    finish(a, [0, 1, 2], [0, 0.6], (0, 0.8), "Curve B")
    a = axes[2]
    x = np.linspace(0, 4, 300)
    y = 0.35 * np.sin(np.pi * x / 2) + 0.12
    a.plot(x, y, color=NAVY, lw=1.6)
    a.set_xlim(-0.2, 4.2)
    finish(a, [0, 2, 4], [-0.2, 0, 0.4], (-0.3, 0.55), "Curve C")
    a = axes[3]
    a.plot([0, 2, 4], [0, 0.5, 0], color=NAVY, lw=1.6)
    a.set_xlim(-0.3, 4.3)
    finish(a, [0, 2, 4], [0, 0.5], (0, 0.65), "Curve D")
    fig.tight_layout()
    return save(fig, "which_density")


def fig_left_abc():
    from scipy.stats import gamma
    k = 1.5
    g = gamma(k)
    x = np.linspace(4.3, 10, 500)
    y = g.pdf(10 - x)
    fig, ax = plt.subplots(figsize=(6.0, 2.4))
    ax.plot(x, y, color=NAVY, lw=1.6)
    ax.plot([10, 10], [0, 0], color=NAVY)
    ax.axhline(0, color="black", lw=0.8)
    mean, med, mode = 10 - g.mean(), 10 - g.median(), 10 - (k - 1)
    for xv, lab in [(mean, "A"), (med, "B"), (mode, "C")]:
        yv = g.pdf(10 - xv)
        ax.plot([xv, xv], [0, yv], color=ORANGE, lw=1.2, ls="--")
        ax.text(xv, -0.03, lab, ha="center", va="top", fontsize=10, fontweight="bold", color=ORANGE)
    ax.set_xticks([])
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.spines["bottom"].set_visible(False)
    ax.set_xlim(4.3, 10.3)
    ax.set_ylim(-0.1, y.max() * 1.15)
    ax.set_title("A skewed-left density curve")
    return save(fig, "left_abc")


def fig_triangle():
    fig, ax = plt.subplots(figsize=(4.4, 2.3))
    ax.plot([0, 0, 2], [0, 1, 0], color=NAVY, lw=1.6)
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xlim(-0.2, 2.3)
    ax.set_ylim(0, 1.2)
    ax.set_xticks([0, 0.5, 1, 1.5, 2])
    ax.set_yticks([0, 0.5, 1])
    ax.set_xlabel("x")
    ax.set_ylabel("height")
    ax.set_title("A triangle-shaped density curve")
    ax.grid(True, color="#E5E5E5", lw=0.6)
    ax.set_axisbelow(True)
    return save(fig, "triangle")


# ------------------------------------------------------------------ Part 5
def fig_normal_family():
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.4))
    x = np.linspace(-6, 14, 500)
    ax = axes[0]
    for mu, c in [(0, BLUE), (6, ORANGE)]:
        ax.plot(x, norm.pdf(x, mu, 2), color=c, lw=1.7)
        ax.text(mu + (-0.6 if mu == 0 else 0.6), norm.pdf(mu, mu, 2) * 1.07, f"μ = {mu}, σ = 2",
                ha="right" if mu == 0 else "left", fontsize=8, color=c, fontweight="bold")
    ax.set_title("Same σ, different μ: the curve shifts")
    ax.set_ylim(0, 0.25)
    ax.set_xlim(-9, 17)
    ax = axes[1]
    x2 = np.linspace(-9, 9, 500)
    for sd, c, dy in [(1.5, BLUE, 1.05), (3, ORANGE, 1.25)]:
        ax.plot(x2, norm.pdf(x2, 0, sd), color=c, lw=1.7)
    ax.text(1.6, norm.pdf(0, 0, 1.5) * 0.95, "μ = 0, σ = 1.5", fontsize=8, color=BLUE, fontweight="bold")
    ax.text(3.6, norm.pdf(2.6, 0, 3), "μ = 0, σ = 3", fontsize=8, color=ORANGE, fontweight="bold")
    ax.set_title("Same μ, different σ: the curve spreads")
    ax.set_xticks(range(-8, 9, 4))
    ax.set_ylim(0, 0.32)
    for ax in axes:
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.axhline(0, color="black", lw=0.8)
    fig.tight_layout()
    return save(fig, "normal_family")


def fig_inflection():
    fig, ax = plt.subplots(figsize=(5.6, 2.4))
    normal_axes(ax, 0, 1, labels=["μ−3σ", "μ−2σ", "μ−σ", "μ", "μ+σ", "μ+2σ", "μ+3σ"])
    for k in (-1, 1):
        ax.plot(k, norm.pdf(k), "o", color=ORANGE, ms=6)
        ax.plot([k, k], [0, norm.pdf(k)], color=ORANGE, lw=1, ls="--")
    ax.annotate("inflection point:\nthe curve changes\nfrom bending down\nto bending up", (1, norm.pdf(1)), (1.9, 0.33),
                fontsize=7.5, color=ORANGE, arrowprops=dict(arrowstyle="->", color=ORANGE, lw=0.8))
    ax.plot([0, 0], [0, norm.pdf(0)], color=NAVY, lw=1, ls=":")
    ax.annotate("", (0, 0.13), (1, 0.13), arrowprops=dict(arrowstyle="<->", color=GREEN, lw=1))
    ax.text(0.5, 0.145, "σ", ha="center", color=GREEN, fontsize=10, fontweight="bold")
    ax.set_title("A normal curve N(μ, σ)")
    return save(fig, "inflection")


def fig_empirical():
    fig, ax = plt.subplots(figsize=(6.2, 3.3))
    normal_axes(ax, 0, 1, labels=["μ−3σ", "μ−2σ", "μ−σ", "μ", "μ+σ", "μ+2σ", "μ+3σ"], lim=3.5)
    shade(ax, 0, 1, -1, 1, color=SHADE)
    shade(ax, 0, 1, -2, -1, color="#C7DAEC")
    shade(ax, 0, 1, 1, 2, color="#C7DAEC")
    shade(ax, 0, 1, -3, -2, color="#E3ECF5")
    shade(ax, 0, 1, 2, 3, color="#E3ECF5")
    ax.set_ylim(0, 0.72)
    for k, lvl, txt in [(1, 0.47, "68%"), (2, 0.56, "95%"), (3, 0.65, "99.7%")]:
        ax.annotate("", (-k, lvl), (k, lvl), arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1))
        ax.text(0, lvl + 0.012, txt, ha="center", va="bottom", fontsize=9, fontweight="bold", color=NAVY,
                bbox=dict(fc="white", ec="none", pad=0.6))
        for s in (-1, 1):
            ax.plot([s * k, s * k], [0, lvl], color="#AAAAAA", lw=0.6, ls=":")
    for xc, t in [(-0.5, "34%"), (0.5, "34%"), (-1.5, "13.5%"), (1.5, "13.5%")]:
        ax.text(xc, 0.06 if abs(xc) > 1 else 0.12, t, ha="center", fontsize=7.5, color=NAVY)
    for xc in (-2.35, 2.35):
        ax.annotate("2.35%", (xc, 0.012), (xc * 1.22, 0.17), ha="center", fontsize=7.5, color=NAVY,
                    arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.7))
    for xc in (-3.2, 3.2):
        ax.annotate("0.15%", (xc, 0.001), (xc, 0.08), ha="center", fontsize=7, color=GRAY,
                    arrowprops=dict(arrowstyle="->", color=GRAY, lw=0.6))
    ax.set_title("The 68–95–99.7 rule")
    return save(fig, "empirical")


def fig_heights_rule():
    fig, ax = plt.subplots(figsize=(6.0, 2.6))
    normal_axes(ax, 162, 6)
    for k, a in [(1, "#9DBEDD"), (2, "#C7DAEC"), (3, "#E3ECF5")]:
        pass
    shade(ax, 162, 6, 156, 168)
    ax.set_xlabel("Height (cm)")
    ax.annotate("", (156, 0.075), (168, 0.075), arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1))
    ax.text(162, 0.078, "68%", ha="center", va="bottom", fontsize=9, fontweight="bold", color=NAVY)
    ax.annotate("", (150, 0.084), (174, 0.084), arrowprops=dict(arrowstyle="<->", color=NAVY, lw=1))
    ax.text(162, 0.0865, "95%", ha="center", va="bottom", fontsize=9, fontweight="bold", color=NAVY)
    ax.set_ylim(0, 0.095)
    ax.set_title("Heights of women: N(162, 6)")
    return save(fig, "heights_rule")


def fig_heights_parts():
    fig, axes = plt.subplots(1, 3, figsize=(6.8, 2.1))
    specs = [([(168, 200)], "(a) taller than 168 cm", "", (172.5, 0.35)),
             ([(150, 168)], "(b) between 150 and 168 cm", "81.5%", (161, 0.42)),
             ([(100, 150)], "(c) shorter than 150 cm", "2.5%", (146, 0.35))]
    for ax, (rngs, t, at, xy) in zip(axes, specs):
        normal_axes(ax, 162, 6, ticks_k=(-2, -1, 0, 1, 2))
        for a, b in rngs:
            shade(ax, 162, 6, a, b)
        ax.text(xy[0], xy[1] * ax.get_ylim()[1], at, ha="center", fontsize=9, fontweight="bold", color=NAVY)
        ax.set_title(t, fontsize=8.5)
        ax.tick_params(labelsize=7.5)
    axes[0].annotate("16%", (171, 0.012), (177, 0.5 * axes[0].get_ylim()[1]), ha="center", fontsize=9,
                     fontweight="bold", color=NAVY, arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.8))
    axes[2].annotate("", (147, 0.004), (146, xy[1] * axes[2].get_ylim()[1] - 0.006),
                     arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.8))
    fig.tight_layout()
    return save(fig, "heights_parts")


def fig_read_curve():
    fig, ax = plt.subplots(figsize=(5.0, 2.3))
    mu, sd = 45, 5
    x = np.linspace(25, 65, 500)
    ax.plot(x, norm.pdf(x, mu, sd), color=NAVY, lw=1.6)
    for k in (-1, 1):
        xv = mu + k * sd
        ax.plot(xv, norm.pdf(xv, mu, sd), "o", color=ORANGE, ms=5)
    ax.axhline(0, color="black", lw=0.8)
    ax.set_xticks(range(25, 66, 5))
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlim(25, 65)
    ax.set_ylim(0, 0.1)
    ax.grid(True, axis="x", color="#E3E3E3", lw=0.6)
    ax.text(57, 0.06, "dots mark the two\ninflection points", fontsize=7.5, color=ORANGE)
    ax.set_title("A normal curve")
    return save(fig, "read_curve")


# ------------------------------------------------------------------ Part 6
def fig_table_area():
    fig, ax = plt.subplots(figsize=(3.4, 1.7))
    normal_axes(ax, 0, 1, ticks_k=(0,), labels=["0"])
    shade(ax, 0, 1, -5, 1.25)
    ax.plot([1.25, 1.25], [0, norm.pdf(1.25)], color=ORANGE, lw=1.3)
    ax.set_xticks([0, 1.25])
    ax.set_xticklabels(["0", "z"])
    ax.annotate("table entry =\narea to the\nleft of z", (-0.5, 0.14), (-2.9, 0.33), ha="center", va="center",
                fontsize=7.5, color=NAVY, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.8))
    return save(fig, "table_area")


def fig_ex61():
    fig, axes = plt.subplots(1, 3, figsize=(7.0, 2.2))
    normal_panel(axes[0], 0, 1, [(-5, 1.25)], [(1.25, "")], title="(a) z < 1.25", area_text="0.8944",
                 area_xy=(-0.35, 0.22), xticks=[(0, "0"), (1.25, "1.25")])
    normal_panel(axes[1], 0, 1, [(-0.68, 5)], [(-0.68, "")], title="(b) z > −0.68", area_text="0.7517",
                 area_xy=(0.45, 0.22), xticks=[(-0.68, "−0.68")])
    normal_panel(axes[2], 0, 1, [(-1.10, 0.47)], [(-1.10, ""), (0.47, "")], title="(c) −1.10 < z < 0.47",
                 xticks=[(-1.10, "−1.10"), (0.47, "0.47")])
    ym = axes[2].get_ylim()[1]
    axes[2].annotate("0.5451", (-0.3, 0.16), (2.2, 0.62 * ym), ha="center", va="center", fontsize=9, color=NAVY,
                     fontweight="bold", arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.8))
    for ax in axes:
        ax.tick_params(labelsize=8)
        for lab in ax.get_xticklabels():
            lab.set_color("#D9822B")
            lab.set_fontweight("bold")
    fig.tight_layout()
    return save(fig, "ex61")


def fig_cereal_low():
    return normal_panel("cereal_low", 16.3, 0.2, [(10, 16.0)], [(16.0, "16.0")], unit="Weight (ounces)",
                        area_text="area = ?", area_xy=(15.75, 0.25), tick_fmt="{:.1f}",
                        title="Box weights: N(16.3, 0.2)")


def fig_cereal_between():
    return normal_panel("cereal_between", 16.3, 0.2, [(16.2, 16.5)], [(16.2, "16.2"), (16.5, "16.5")],
                        unit="Weight (ounces)", area_text="area = ?", area_xy=(16.36, 0.3), tick_fmt="{:.1f}",
                        title="Box weights: N(16.3, 0.2)")


def fig_height_above():
    return normal_panel("height_above", 162, 6, [(170, 300)], [(170, "170")], unit="Height (cm)",
                        area_text="area = ?", area_xy=(180, 0.3), title="Heights of women: N(162, 6)")


# ------------------------------------------------------------------ Part 7
def fig_p90():
    z = norm.ppf(0.9)
    return normal_panel("p90", 162, 6, [(100, 162 + z * 6)], [(162 + z * 6, "x = ?")], unit="Height (cm)",
                        area_text="area 0.90", area_xy=(158, 0.3), title="Heights of women: N(162, 6)")


def fig_warranty():
    x = 42 + norm.ppf(0.03) * 5
    fig, ax = plt.subplots(figsize=(5.6, 2.3))
    normal_panel(ax, 42, 5, [(0, x)], [(x, "")], unit="Battery life (hours)", title="Battery life: N(42, 5)")
    ymax = ax.get_ylim()[1]
    ax.text(x + 0.5, 0.0035, "x = ?", ha="left", va="bottom", fontsize=8.5, color=ORANGE, fontweight="bold")
    ax.annotate("area 0.03", (31.0, 0.004), (27.5, 0.42 * ymax), ha="center", fontsize=9, color="#1F3A5F",
                fontweight="bold", arrowprops=dict(arrowstyle="->", color="#1F3A5F", lw=0.8))
    return save(fig, "warranty")


def fig_middle80():
    z = norm.ppf(0.9)
    return normal_panel("middle80", 162, 6, [(162 - z * 6, 162 + z * 6)], [(162 - z * 6, "?"), (162 + z * 6, "?")],
                        unit="Height (cm)", area_text="0.80", area_xy=(162, 0.3),
                        title="Middle 80% of heights: 0.10 in each tail")


def fig_cups():
    fig, ax = plt.subplots(figsize=(5.6, 2.3))
    mu, sd = 15.38, 0.3
    normal_axes(ax, mu, sd, ticks_k=(-2, -1, 0, 1, 2), labels=["", "", "μ = ?", "", ""])
    shade(ax, mu, sd, 16, 20)
    ax.plot([16, 16], [0, norm.pdf(16, mu, sd)], color=ORANGE, lw=1.3)
    ax.text(16, norm.pdf(16, mu, sd) + 0.25, "16", ha="center", color=ORANGE, fontweight="bold", fontsize=8.5)
    ax.annotate("area 0.02\n(overflow)", (16.15, 0.03), (16.45, 0.55), fontsize=8.5, color=NAVY, fontweight="bold",
                arrowprops=dict(arrowstyle="->", color=NAVY, lw=0.8))
    ax.set_xlabel("Amount poured (ounces)")
    ax.set_title("Amount poured: N(μ, 0.3)")
    return save(fig, "cups")


# ------------------------------------------------------------------ Part 8
EGGS = [49.7, 51.7, 53.4, 53.5, 54.4, 54.7, 55.3, 55.6, 56.2, 56.6, 57.1, 57.4, 57.6, 57.7, 58.1,
        58.8, 58.8, 59.0, 59.1, 59.2, 59.4, 59.7, 60.5, 61.2, 61.3, 62.0, 62.2, 62.4, 63.5, 64.1]


def expected_z(n):
    return norm.ppf((np.arange(1, n + 1) - 0.5) / n)


def npp(ax, data, title=None, xlabel="Data value"):
    d = np.sort(np.asarray(data, float))
    ax.plot(d, expected_z(len(d)), "o", color=BLUE, ms=4)
    ax.set_ylabel("Expected z-score")
    ax.set_xlabel(xlabel)
    ax.set_yticks([-2, -1, 0, 1, 2])
    ax.grid(True, color="#E5E5E5", lw=0.6)
    ax.set_axisbelow(True)
    if title:
        ax.set_title(title)


def fig_eggs():
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.6))
    ax = axes[0]
    ax.hist(EGGS, bins=np.arange(48, 67, 2), color=BLUE, edgecolor="white")
    ax.set_xticks(range(48, 67, 2))
    ax.set_xlabel("Mass (g)")
    ax.set_ylabel("Number of eggs")
    ax.set_title("Histogram")
    npp(axes[1], EGGS, "Normal probability plot", "Mass (g)")
    fig.tight_layout()
    return save(fig, "eggs")


def shaped(n, kind, seed):
    rng = np.random.default_rng(seed)
    p = (np.arange(1, n + 1) - 0.5) / n
    if kind == "normal":
        x = 50 + 8 * norm.ppf(p)
    elif kind == "right":
        x = 20 + 30 * (-np.log(1 - p))
    elif kind == "left":
        x = 80 - 30 * (-np.log(1 - p))
    elif kind == "outlier":
        x = 50 + 6 * norm.ppf(p)
        x[-1] = 50 + 6 * 5.2
    x = x + rng.normal(0, 1.2, n)
    return np.sort(x)


def fig_npp_shapes():
    fig, axes = plt.subplots(1, 4, figsize=(7.2, 2.3))
    titles = {"normal": "Roughly normal", "right": "Skewed right", "left": "Skewed left", "outlier": "One high outlier"}
    for ax, kind, seed in zip(axes, ["normal", "right", "left", "outlier"], [1, 2, 3, 4]):
        npp(ax, shaped(30, kind, seed), titles[kind])
        ax.set_xticklabels([])
        ax.set_xlabel("Data value", fontsize=8)
        if kind != "normal":
            ax.set_ylabel("")
        ax.tick_params(labelsize=7.5)
    fig.tight_layout()
    return save(fig, "npp_shapes")


def fig_npp_abc():
    fig, axes = plt.subplots(1, 3, figsize=(6.6, 2.3))
    for ax, kind, seed, t in zip(axes, ["left", "normal", "right"], [11, 12, 13], ["Plot A", "Plot B", "Plot C"]):
        npp(ax, shaped(25, kind, seed), t)
        ax.set_xticklabels([])
        if t != "Plot A":
            ax.set_ylabel("")
        ax.tick_params(labelsize=7.5)
    fig.tight_layout()
    return save(fig, "npp_abc")


QUIZ = [62, 71, 75, 78, 80, 82, 84, 85, 86, 87, 88, 88, 89, 90, 90, 91, 92, 92, 93, 94, 94, 95, 96, 97, 98]


def fig_quiz_npp():
    fig, axes = plt.subplots(1, 2, figsize=(6.6, 2.5))
    ax = axes[0]
    ax.hist(QUIZ, bins=np.arange(60, 101, 5), color=BLUE, edgecolor="white")
    ax.set_xlabel("Score")
    ax.set_ylabel("Number of students")
    ax.set_title("Histogram")
    npp(axes[1], QUIZ, "Normal probability plot", "Score")
    fig.tight_layout()
    return save(fig, "quiz_npp")


def fig_tableA_head(neg):
    fig, ax = plt.subplots(figsize=(2.4, 1.1))
    z = -1.2 if neg else 1.2
    normal_axes(ax, 0, 1, ticks_k=(0,), labels=["0"])
    shade(ax, 0, 1, -5, z)
    ax.plot([z, z], [0, norm.pdf(z)], color=ORANGE, lw=1.2)
    ax.set_xticks([z, 0])
    ax.set_xticklabels(["z", "0"] if neg else ["z", "0"])
    if not neg:
        ax.set_xticks([0, z])
        ax.set_xticklabels(["0", "z"])
    ax.tick_params(labelsize=8)
    return save(fig, "tableA_neg" if neg else "tableA_pos")


def fig_ans_pulse():
    return normal_panel("ans_pulse", 72, 8, [(66, 82)], [(66, "66"), (82, "82")], unit="Pulse (beats per minute)",
                        area_text="0.6678", area_xy=(73, 0.3), title="Pulse rates: N(72, 8)")


def fig_ans_apples():
    fig, ax = plt.subplots(figsize=(5.8, 2.4))
    normal_panel(ax, 150, 12, [(0, 130), (175, 400)], [(130, ""), (175, "")], unit="Apple weight (g)",
                 title="Apple weights: N(150, 12)", xticks=[(130, "130"), (150, "150"), (175, "175")])
    ymax = ax.get_ylim()[1]
    ax.annotate("juice\n0.0475", (124, 0.004), (116, 0.45 * ymax), ha="center", fontsize=8.5, color="#1F3A5F",
                fontweight="bold", arrowprops=dict(arrowstyle="->", color="#1F3A5F", lw=0.8))
    ax.annotate("jumbo\n0.0188", (180, 0.002), (186, 0.45 * ymax), ha="center", fontsize=8.5, color="#1F3A5F",
                fontweight="bold", arrowprops=dict(arrowstyle="->", color="#1F3A5F", lw=0.8))
    ax.text(150, 0.35 * ymax, "regular", ha="center", fontsize=8.5, color="#1F3A5F", fontweight="bold")
    return save(fig, "ans_apples")


def fig_ans_outlier():
    q = norm.ppf(0.75)
    f = q + 1.5 * 2 * q
    return normal_panel("ans_outlier", 0, 1, [(-5, -f), (f, 5)], [(-q, "Q1"), (q, "Q3"), (-f, "−2.70"), (f, "2.70")],
                        unit="z", title="Fences for normal data: about ±2.70 standard deviations",
                        ticks_k=(-3, -2, -1, 0, 1, 2, 3))


ALL = [fig_ogive_commute, fig_ogive_run, fig_zscale, fig_transform, fig_hist_to_curve, fig_uniform_bus,
       fig_skew_curves, fig_which_density, fig_left_abc, fig_triangle, fig_normal_family, fig_inflection,
       fig_empirical, fig_heights_rule, fig_heights_parts, fig_read_curve, fig_table_area, fig_ex61,
       fig_cereal_low, fig_cereal_between, fig_height_above, fig_p90, fig_warranty, fig_middle80, fig_cups,
       fig_eggs, fig_npp_shapes, fig_npp_abc, fig_quiz_npp, lambda: fig_tableA_head(True),
       lambda: fig_tableA_head(False), fig_ans_pulse, fig_ans_apples, fig_ans_outlier]

if __name__ == "__main__":
    for f in ALL:
        print(f())
