"""All figures for Statistics Handout 3. Run: python3 figures.py"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from lib import FIGDIR
from data3 import *

BLUE = "#2E6DA4"
NAVY = "#1F3A5F"
ORANGE = "#D9822B"
GREEN = "#4E9A6A"
SHADE = "#9DBEDD"
GRAY = "#777777"
RED = "#B4572B"
DPI = 220
SEG = ["#1F3A5F", "#6FA0CF", "#D9822B"]

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlesize": 9.5,
                     "mathtext.fontset": "dejavusans", "axes.unicode_minus": True})


def save(fig, name):
    p = os.path.join(FIGDIR, name + ".png")
    fig.savefig(p, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return p


def grid(ax):
    ax.grid(True, color="#E3E3E3", lw=0.6)
    ax.set_axisbelow(True)


def dots(ax, x, y, color=BLUE, ms=5, **kw):
    ax.plot(x, y, "o", color=color, ms=ms, mec="white", mew=0.5, **kw)


def line(ax, a, b, x0, x1, color=ORANGE, lw=1.6, ls="-", **kw):
    xs = np.array([x0, x1])
    ax.plot(xs, a + b * xs, color=color, lw=lw, ls=ls, **kw)


def plain(ax):
    ax.set_xticklabels([])
    ax.set_yticklabels([])
    ax.tick_params(length=0)


def with_r(n, r, seed, curve=None):
    """Points with sample correlation exactly r."""
    rng = np.random.default_rng(seed)
    x = rng.normal(0, 1, n)
    e = rng.normal(0, 1, n)
    x = (x - x.mean()) / x.std()
    e = e - e.mean()
    e = e - (e @ x) / (x @ x) * x
    e = e / e.std()
    y = r * x + np.sqrt(1 - r * r) * e
    return x, y


# ------------------------------------------------------------------ Part 1
def fig_bar_marginal():
    tot = np.array(TRANSPORT["Middle school"]) + np.array(TRANSPORT["High school"])
    pct = 100 * tot / tot.sum()
    fig, ax = plt.subplots(figsize=(4.4, 2.6))
    bars = ax.bar(TRANSPORT_COLS, pct, color=BLUE, width=0.55)
    for b_, p in zip(bars, pct):
        ax.text(b_.get_x() + b_.get_width() / 2, p + 1, f"{p:.0f}%", ha="center", va="bottom", fontsize=9)
    ax.set_ylim(0, 50)
    ax.set_ylabel("Percent of all 500 students")
    ax.set_title("Marginal distribution of transport")
    grid(ax)
    return save(fig, "bar_marginal")


def segbar(ax, groups, pcts, cats, widths=None, label_min=6):
    left = 0
    for gi, g in enumerate(groups):
        bottom = 0
        w = 0.6 if widths is None else widths[gi]
        xc = gi if widths is None else left + w / 2
        for ci, c in enumerate(cats):
            h = pcts[gi][ci]
            ax.bar(xc, h, width=w, bottom=bottom, color=SEG[ci], edgecolor="white", lw=1,
                   label=c if gi == 0 else None)
            if h >= label_min:
                ax.text(xc, bottom + h / 2, f"{h:g}%", ha="center", va="center",
                        color="white" if ci != 1 else "black", fontsize=8.5, fontweight="bold")
            bottom += h
        left += w
    ax.set_ylim(0, 100)
    ax.set_ylabel("Percent")


def fig_segmented():
    pm = [30, 45, 25]
    ph = [15, 35, 50]
    fig, ax = plt.subplots(figsize=(4.6, 3.0))
    segbar(ax, ["Middle school", "High school"], [pm, ph], TRANSPORT_COLS)
    ax.set_xticks([0, 1])
    ax.set_xticklabels(["Middle school", "High school"])
    ax.set_xlim(-0.6, 2.3)
    ax.legend(loc="center right", frameon=False, fontsize=8.5, reverse=True)
    ax.set_title("Segmented bar chart")
    return save(fig, "segmented")


def fig_mosaic():
    pm = [30, 45, 25]
    ph = [15, 35, 50]
    fig, ax = plt.subplots(figsize=(4.6, 3.0))
    segbar(ax, ["Middle school", "High school"], [pm, ph], TRANSPORT_COLS, widths=[0.4, 0.6])
    ax.set_xticks([0.2, 0.7])
    ax.set_xticklabels(["Middle school\n(200 students)", "High school\n(300 students)"])
    ax.set_xlim(0, 1.45)
    ax.legend(loc="center right", frameon=False, fontsize=8.5, reverse=True)
    ax.set_title("Mosaic plot (bar width shows group size)")
    return save(fig, "mosaic")


def fig_breakfast():
    fig, ax = plt.subplots(figsize=(4.6, 2.9))
    groups = list(BREAKFAST)
    segbar(ax, groups, [BREAKFAST[g] for g in groups], ["Yes", "Sometimes", "No"])
    ax.set_xticks(range(3))
    ax.set_xticklabels(groups)
    ax.set_xlim(-0.6, 2.6)
    ax.legend(loc="center left", bbox_to_anchor=(1.0, 0.5), frameon=False, fontsize=8.5, reverse=True,
              title="Eats breakfast\nevery day?", title_fontsize=8)
    ax.set_title("Breakfast habits at three schools")
    return save(fig, "breakfast")


# ------------------------------------------------------------------ Part 2
def fig_arm_scatter():
    fig, ax = plt.subplots(figsize=(4.2, 3.1))
    dots(ax, ARM, HT)
    ax.set_xlabel("Arm span (cm)")
    ax.set_ylabel("Height (cm)")
    ax.set_xlim(148, 190)
    ax.set_ylim(150, 192)
    ax.set_title("Arm span and height of 12 students")
    grid(ax)
    return save(fig, "arm_scatter")


def fig_describe4():
    rng = np.random.default_rng(11)
    fig, axes = plt.subplots(2, 2, figsize=(6.4, 4.6))
    ax = axes[0, 0]
    t = rng.uniform(-5, 20, 25)
    g = 120 - 4.2 * t + rng.normal(0, 7, 25)
    dots(ax, t, g, ms=4.5)
    ax.set_xlabel("Average outdoor temperature (\u00b0C)")
    ax.set_ylabel("Gas used for heating")
    ax.set_title("A")
    ax = axes[0, 1]
    v = np.linspace(20, 120, 25) + rng.normal(0, 1.5, 25)
    f = 4 + 0.0016 * (v - 70) ** 2 + rng.normal(0, 0.35, 25)
    dots(ax, v, f, ms=4.5)
    ax.set_xlabel("Speed (km/h)")
    ax.set_ylabel("Fuel used (L per 100 km)")
    ax.set_title("B")
    ax = axes[1, 0]
    zx, zy = with_r(25, 0.0, 17)
    s_ = np.clip(np.round((8.5 + 1.7 * zx) * 2) / 2, 5, 12)
    sc = 75 + 9 * zy
    dots(ax, s_, sc, ms=4.5)
    ax.set_xlabel("Shoe size")
    ax.set_ylabel("Math test score")
    ax.set_title("C")
    ax = axes[1, 1]
    h = rng.uniform(1, 10, 22)
    sc2 = 55 + 3.2 * h + rng.normal(0, 7, 22)
    dots(ax, h, sc2, ms=4.5)
    dots(ax, [9.0], [42], color=ORANGE, ms=6)
    ax.annotate("unusual point", (9.0, 42), xytext=(5.2, 44), fontsize=8, color=RED,
                arrowprops=dict(arrowstyle="->", color=RED, lw=0.8))
    ax.set_xlabel("Hours studied")
    ax.set_ylabel("Test score")
    ax.set_title("D")
    for a in axes.flat:
        grid(a)
    fig.tight_layout(h_pad=1.2, w_pad=1.6)
    print("describe4 r", [round(np.corrcoef(a_, b_)[0, 1], 3) for a_, b_ in ((t, g), (v, f), (s_, sc), (h, np.r_[sc2]))])
    return save(fig, "describe4")


def fig_cp_carweight():
    rng = np.random.default_rng(5)
    w = np.round(rng.uniform(2.2, 4.8, 18), 2)
    m = 50 - 6.4 * w + rng.normal(0, 2.0, 18)
    fig, ax = plt.subplots(figsize=(4.1, 2.9))
    dots(ax, w, m)
    dots(ax, [3.1], [50], ms=5)
    ax.set_xlabel("Weight of car (thousands of pounds)")
    ax.set_ylabel("Highway mileage (mpg)")
    ax.set_xlim(2, 5)
    ax.set_title("Weight and gas mileage of 19 cars")
    grid(ax)
    return save(fig, "cp_carweight")


def fig_cp_puzzle():
    rng = np.random.default_rng(8)
    k = np.arange(1, 13)
    tm = 3 + 9 * np.exp(-0.35 * (k - 1)) + rng.normal(0, 0.35, 12)
    fig, ax = plt.subplots(figsize=(4.1, 2.9))
    dots(ax, k, tm)
    ax.set_xlabel("Attempt number")
    ax.set_ylabel("Time to finish puzzle (minutes)")
    ax.set_xticks(range(1, 13))
    ax.set_ylim(0, 13.5)
    ax.set_title("Practice and puzzle time")
    grid(ax)
    return save(fig, "cp_puzzle")


def fig_cp_clusters():
    rng = np.random.default_rng(21)
    hk = rng.uniform(118, 135, 12)
    wk = 25 + 0.45 * (hk - 125) + rng.normal(0, 2.2, 12)
    ha = rng.uniform(155, 188, 14)
    wa = 72 + 0.8 * (ha - 170) + rng.normal(0, 6, 14)
    fig, ax = plt.subplots(figsize=(4.1, 2.9))
    dots(ax, np.r_[hk, ha], np.r_[wk, wa])
    ax.set_xlabel("Height (cm)")
    ax.set_ylabel("Weight (kg)")
    ax.set_title("Second graders and their parents")
    grid(ax)
    return save(fig, "cp_clusters")


def fig_ans_hotdrinks():
    fig, ax = plt.subplots(figsize=(3.9, 2.8))
    dots(ax, TEMP, HOTSOLD)
    ax.set_xlabel("Temperature (\u00b0F)")
    ax.set_ylabel("Hot drinks sold")
    ax.set_xlim(35, 80)
    ax.set_ylim(35, 100)
    ax.set_title("Answer to Problem 2.2")
    grid(ax)
    return save(fig, "ans_hotdrinks")


# ------------------------------------------------------------------ Part 3
def fig_r_gallery():
    rs = [-0.95, -0.7, -0.3, 0.0, 0.5, 0.9]
    fig, axes = plt.subplots(2, 3, figsize=(6.4, 3.9))
    for ax, r, sd in zip(axes.flat, rs, [3, 4, 9, 6, 7, 12]):
        x, y = with_r(45, r, sd)
        dots(ax, x, y, ms=3.6)
        ax.set_title(f"r = {r:g}".replace("-", "\u2212"))
        ax.set_xlim(-3.3, 3.3)
        ax.set_ylim(-3.3, 3.3)
        plain(ax)
        ax.set_xlabel("x", fontsize=8)
        ax.set_ylabel("y", fontsize=8)
    fig.tight_layout(h_pad=1.0, w_pad=1.0)
    return save(fig, "r_gallery")


def fig_quadrants():
    x = np.array(STUDY_X)
    y = np.array(STUDY_Y)
    fig, ax = plt.subplots(figsize=(4.4, 3.2))
    ax.axvspan(4, 8, ymin=0, ymax=1, color="#E9F5EE", lw=0)
    ax.set_xlim(0, 8)
    ax.set_ylim(55, 92)
    ax.fill_between([0, 4], 55, 74, color="#E9F5EE", lw=0)
    ax.fill_between([4, 8], 55, 74, color="white", lw=0)
    ax.fill_between([0, 4], 74, 92, color="#FBEFE7", lw=0)
    ax.fill_between([4, 8], 55, 74, color="#FBEFE7", lw=0)
    ax.axvline(4, color=GRAY, ls="--", lw=1)
    ax.axhline(74, color=GRAY, ls="--", lw=1)
    dots(ax, x, y, ms=6)
    ax.text(4.08, 90, r"$\bar{x} = 4$", fontsize=9, color=GRAY)
    ax.text(0.15, 75, r"$\bar{y} = 74$", fontsize=9, color=GRAY)
    ax.text(6.0, 88.5, "both above:\nproduct +", ha="center", fontsize=8, color=GREEN)
    ax.text(2.0, 57.2, "both below:\nproduct +", ha="center", fontsize=8, color=GREEN)
    ax.text(2.0, 88.5, "product \u2212", ha="center", fontsize=8, color=RED)
    ax.text(6.0, 57.2, "product \u2212", ha="center", fontsize=8, color=RED)
    ax.set_xlabel("Hours studied, x")
    ax.set_ylabel("Test score, y")
    ax.set_title("Study time and test score")
    return save(fig, "quadrants")


def fig_r_cautions():
    fig, axes = plt.subplots(1, 2, figsize=(6.2, 2.6))
    ax = axes[0]
    x = np.linspace(-3, 3, 21)
    y = 9 - x ** 2
    dots(ax, x, y, ms=4.5)
    ax.set_title("Strong curved pattern, r = 0")
    plain(ax)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax = axes[1]
    x, y = with_r(14, 0.0, 31)
    x = x + 3
    y = y + 3
    dots(ax, x, y, ms=4.5)
    dots(ax, [11], [11], color=ORANGE, ms=6.5)
    allx = np.r_[x, 11]
    ally = np.r_[y, 11]
    r = np.corrcoef(allx, ally)[0, 1]
    ax.annotate("one outlier", (11, 11), xytext=(7.2, 10.6), fontsize=8, color=RED, va="center",
                arrowprops=dict(arrowstyle="->", color=RED, lw=0.8))
    ax.set_title(f"No pattern, but one point gives r = {r:.2f}")
    plain(ax)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    fig.tight_layout(w_pad=2.0)
    return save(fig, "r_cautions"), r


def fig_cp_match():
    rs = {"A": 0.75, "B": -0.4, "C": -0.95, "D": 0.1}
    fig, axes = plt.subplots(1, 4, figsize=(6.6, 1.9))
    for ax, (lab, r), sd in zip(axes, rs.items(), [41, 42, 43, 44]):
        x, y = with_r(35, r, sd)
        dots(ax, x, y, ms=3.2)
        ax.set_title(lab)
        ax.set_xlim(-3.3, 3.3)
        ax.set_ylim(-3.3, 3.3)
        plain(ax)
    fig.tight_layout(w_pad=1.0)
    return save(fig, "cp_match")


# ------------------------------------------------------------------ Part 4
def fig_car_line():
    d = linreg(AGE, PRICE)
    fig, ax = plt.subplots(figsize=(4.6, 3.1))
    dots(ax, AGE, PRICE)
    line(ax, d["a"], d["b"], 0, 11)
    ax.text(6.4, 21.6, r"$\hat{y} = 25.52 - 1.387x$", color=ORANGE, fontsize=9.5)
    ax.set_xlabel("Age of car (years)")
    ax.set_ylabel("Price (thousands of dollars)")
    ax.set_xlim(0, 11)
    ax.set_ylim(8, 28)
    ax.set_xticks(range(0, 12))
    ax.set_title("Used cars: age and price")
    grid(ax)
    return save(fig, "car_line")


def fig_resid_segments():
    d = linreg(STUDY_X, STUDY_Y)
    fig, ax = plt.subplots(figsize=(4.4, 3.1))
    line(ax, d["a"], d["b"], 0, 8)
    for x, y in zip(STUDY_X, STUDY_Y):
        yh = d["a"] + d["b"] * x
        ax.plot([x, x], [yh, y], color=RED, lw=1.3)
    dots(ax, STUDY_X, STUDY_Y, ms=6)
    ax.annotate("residual\n= y \u2212 \u0177", (6, 83.2), xytext=(6.6, 77), fontsize=8, color=RED,
                arrowprops=dict(arrowstyle="->", color=RED, lw=0.8))
    ax.set_xlim(0, 8)
    ax.set_ylim(55, 92)
    ax.set_xlabel("Hours studied, x")
    ax.set_ylabel("Test score, y")
    ax.set_title("Residuals are vertical distances")
    grid(ax)
    return save(fig, "resid_segments")


# ------------------------------------------------------------------ Part 5
def residplot(ax, x, res, xlabel, ylabel="Residual", ms=5):
    ax.axhline(0, color=GRAY, lw=1)
    dots(ax, x, res, ms=ms)
    ax.set_xlabel(xlabel)
    ax.set_ylabel(ylabel)
    grid(ax)


def fig_car_residplot():
    d = linreg(AGE, PRICE)
    fig, ax = plt.subplots(figsize=(4.4, 2.6))
    residplot(ax, AGE, d["res"], "Age of car (years)", "Residual (thousands of $)")
    ax.set_ylim(-2.2, 2.2)
    ax.set_xticks(range(0, 12))
    ax.set_title("Residual plot for the used-car line")
    return save(fig, "car_residplot")


def pattern_panels(name, kinds, titles, seed=2):
    rng = np.random.default_rng(seed)
    fig, axes = plt.subplots(1, len(kinds), figsize=(6.6, 2.1))
    for ax, k, t in zip(axes, kinds, titles):
        x = np.sort(rng.uniform(0, 10, 30))
        if k == "random":
            r = rng.normal(0, 1, 30)
        elif k == "curve":
            r = 0.16 * (x - 5) ** 2 - 1.3 + rng.normal(0, 0.35, 30)
        elif k == "curve_down":
            r = -0.16 * (x - 5) ** 2 + 1.3 + rng.normal(0, 0.35, 30)
        elif k == "fan":
            r = rng.normal(0, 1, 30) * (0.15 + 0.25 * x)
        elif k == "fan_in":
            r = rng.normal(0, 1, 30) * (0.15 + 0.25 * (10 - x))
        residplot(ax, x, r, "x", ms=3.8)
        lim = max(abs(r).max() * 1.2, 1)
        ax.set_ylim(-lim, lim)
        plain(ax)
        ax.set_title(t)
    fig.tight_layout(w_pad=1.2)
    return save(fig, name)


def fig_resid_patterns():
    return pattern_panels("resid_patterns", ["random", "curve", "fan"],
                          ["No pattern: line fits", "Curved: line is wrong form", "Fan: spread grows"], seed=4)


def fig_cp_residplots():
    return pattern_panels("cp_residplots", ["curve_down", "fan_in", "random"], ["A", "B", "C"], seed=9)


def fig_fat_scatter():
    d = linreg(FAT, CAL)
    fig, ax = plt.subplots(figsize=(3.9, 2.8))
    dots(ax, FAT, CAL)
    line(ax, d["a"], d["b"], 5, 44)
    ax.set_xlabel("Fat (grams)")
    ax.set_ylabel("Calories")
    ax.set_title("Fat and calories in 12 sandwiches")
    grid(ax)
    return save(fig, "fat_scatter")


# ------------------------------------------------------------------ Part 7
def fig_influence3():
    base = linreg(INF_X, INF_Y)
    fig, axes = plt.subplots(1, 3, figsize=(6.7, 2.4), sharey=True)
    names = {"A": "Point A: outlier", "B": "Point B: high leverage,\non the pattern",
             "C": "Point C: high leverage,\noff the pattern"}
    for ax, (k, (px, py)) in zip(axes, INF_PTS.items()):
        d = linreg(INF_X + [px], INF_Y + [py])
        dots(ax, INF_X, INF_Y, ms=4.5)
        dots(ax, [px], [py], color=ORANGE, ms=6.5)
        ax.text(px + (0.6 if k == "A" else -0.9), py + (0 if k != "B" else 0.3), k, color=RED, fontweight="bold", va="center",
                ha="left" if k == "A" else "right")
        line(ax, base["a"], base["b"], 0, 20, color=GRAY, lw=1.2, ls="--")
        line(ax, d["a"], d["b"], 0, 20, color=ORANGE, lw=1.5)
        ax.set_title(names[k], fontsize=8.5)
        ax.set_xlim(0, 20)
        ax.set_ylim(0, 22)
        grid(ax)
        ax.set_xlabel("x")
    axes[0].set_ylabel("y")
    fig.tight_layout(w_pad=0.8)
    return save(fig, "influence3")


def fig_cp71():
    fig, ax = plt.subplots(figsize=(4.3, 2.9))
    dots(ax, CP71_X, CP71_Y)
    for k, (px, py) in CP71_PTS.items():
        dots(ax, [px], [py], color=ORANGE, ms=6.5)
        ax.text(px + 0.6, py, k, color=RED, fontweight="bold", va="center")
    ax.set_xlim(0, 25)
    ax.set_ylim(0, 52)
    ax.set_xlabel("x")
    ax.set_ylabel("y")
    ax.set_title("Nine points and three added points")
    grid(ax)
    return save(fig, "cp71")


# ------------------------------------------------------------------ Part 8
def fig_bac():
    t = np.array(BAC_T)
    y = np.array(BAC)
    d = linreg(t, y)
    dl = linreg(t, np.log10(y))
    fig, axes = plt.subplots(1, 3, figsize=(6.8, 2.3))
    ax = axes[0]
    dots(ax, t, y, ms=4.5)
    line(ax, d["a"], d["b"], 0, 7.3)
    ax.set_xlabel("Time (hours)")
    ax.set_ylabel("Bacteria (thousands)")
    ax.set_title("(a) Data with a line")
    grid(ax)
    ax = axes[1]
    residplot(ax, t, d["res"], "Time (hours)", ms=4.5)
    ax.set_ylim(-17, 17)
    ax.set_title("(b) Residuals: curved")
    ax = axes[2]
    dots(ax, t, np.log10(y), ms=4.5)
    line(ax, dl["a"], dl["b"], 0, 7.3)
    ax.set_xlabel("Time (hours)")
    ax.set_ylabel("log(bacteria)")
    ax.set_title("(c) log y against x")
    grid(ax)
    fig.tight_layout(w_pad=1.0)
    return save(fig, "bac")


def fig_fish():
    L = np.array(FISH_L)
    W = np.array(FISH_W)
    fig, axes = plt.subplots(1, 3, figsize=(6.8, 2.3))
    ax = axes[0]
    dots(ax, L, W, ms=4.5)
    ax.set_xlabel("Length (cm)")
    ax.set_ylabel("Weight (g)")
    ax.set_title("(a) Weight against length")
    ax = axes[1]
    dots(ax, L, np.log10(W), ms=4.5)
    d = linreg(L, np.log10(W))
    line(ax, d["a"], d["b"], 8, 42)
    ax.set_xlabel("Length (cm)")
    ax.set_ylabel("log(weight)")
    ax.set_title("(b) log y against x")
    ax = axes[2]
    dots(ax, np.log10(L), np.log10(W), ms=4.5)
    d = linreg(np.log10(L), np.log10(W))
    line(ax, d["a"], d["b"], 0.97, 1.63)
    ax.set_xlabel("log(length)")
    ax.set_ylabel("log(weight)")
    ax.set_title("(c) log y against log x")
    for a in axes:
        grid(a)
    fig.tight_layout(w_pad=1.0)
    return save(fig, "fish")


def speed_data():
    v = np.arange(20, 75, 5)
    rng = np.random.default_rng(13)
    dist = np.round(0.0062 * v ** 2 * 10 + 0.7 * v + rng.normal(0, 2.0, len(v)))
    return v, dist


def fig_speedstop():
    v, dist = speed_data()
    d = linreg(v, dist)
    fig, axes = plt.subplots(1, 2, figsize=(6.2, 2.4))
    ax = axes[0]
    dots(ax, v, dist, ms=4.5)
    line(ax, d["a"], d["b"], 18, 72)
    ax.set_xlabel("Speed (mph)")
    ax.set_ylabel("Stopping distance (ft)")
    ax.set_title(f"Line: r = {d['r']:.3f}")
    grid(ax)
    ax = axes[1]
    residplot(ax, v, d["res"], "Speed (mph)", ms=4.5)
    lim = abs(d["res"]).max() * 1.3
    ax.set_ylim(-lim, lim)
    ax.set_title("Residual plot")
    fig.tight_layout(w_pad=1.6)
    return save(fig, "speedstop"), d


def fig_ans_commute():
    d = linreg(DIST, CTIME)
    fig, axes = plt.subplots(1, 2, figsize=(6.2, 2.4))
    ax = axes[0]
    dots(ax, DIST, CTIME, ms=4.5)
    line(ax, d["a"], d["b"], 0, 11)
    ax.set_xlabel("Distance (miles)")
    ax.set_ylabel("Commute time (min)")
    ax.set_title("Scatterplot with the line")
    grid(ax)
    ax = axes[1]
    residplot(ax, DIST, d["res"], "Distance (miles)", ms=4.5)
    ax.set_ylim(-3.5, 3.5)
    ax.set_title("Residual plot")
    fig.tight_layout(w_pad=1.6)
    return save(fig, "ans_commute")


if __name__ == "__main__":
    out = []
    for name, f in list(globals().items()):
        if name.startswith("fig_") and callable(f):
            out.append(f())
    print("made", len(out), "figures")
    print("cautions r", fig_r_cautions()[1])
    v, dist = speed_data()
    print("speed", list(v), list(dist), fig_speedstop()[1]["r"])
