"""All figures for Statistics Handout 8 (Inference for Proportions). Run: python3 figures.py"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import norm
from math import sqrt
from lib import FIGDIR
import data8 as D

BLUE = "#2E6DA4"
NAVY = "#1F3A5F"
ORANGE = "#D9822B"
GREEN = "#4E9A6A"
GRAY = "#777777"
RED = "#B4572B"
SHADE = "#9CC3E6"
SHADE2 = "#F3C89F"
DPI = 220

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlesize": 9.5,
                     "mathtext.fontset": "dejavusans", "axes.unicode_minus": True})


def save(fig, name):
    p = os.path.join(FIGDIR, name + ".png")
    fig.savefig(p, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return p


def mstr(v):
    return str(v).replace("-", "\u2212")


def curve(ax, mu, sd, color=NAVY, k=3.7, lw=1.3):
    x = np.linspace(mu - k * sd, mu + k * sd, 600)
    ax.plot(x, norm.pdf(x, mu, sd), color=color, lw=lw)
    return x


def fill(ax, mu, sd, lo, hi, color=SHADE, alpha=1.0):
    x = np.linspace(max(lo, mu - 4.5 * sd), min(hi, mu + 4.5 * sd), 400)
    ax.fill_between(x, 0, norm.pdf(x, mu, sd), color=color, alpha=alpha, lw=0)


def clean(ax, ticks, fmt, fs=7.6):
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xticks(ticks)
    ax.set_xticklabels([mstr(fmt.format(t)) for t in ticks], fontsize=fs)


# ------------------------------------------------------------------ Part 1
def ci_idea():
    p, sd = 0.60, sqrt(.6 * .4 / 100)
    fig, (a1, a2) = plt.subplots(2, 1, figsize=(6.2, 3.3), gridspec_kw={"height_ratios": [1.35, 1]}, sharex=True)
    curve(a1, p, sd)
    fill(a1, p, sd, p - 1.96 * sd, p + 1.96 * sd)
    top = norm.pdf(p, p, sd)
    a1.set_ylim(0, top * 1.3)
    a1.axvline(p, color=NAVY, lw=0.8, ls=":")
    a1.text(p, top * 0.42, "middle 95%\nof all $\\hat{p}$", ha="center", fontsize=8.2)
    a1.annotate("", xy=(p - 1.96 * sd, top * 1.12), xytext=(p, top * 1.12),
                arrowprops=dict(arrowstyle="<->", color=GRAY, lw=0.8))
    a1.text(p - 0.98 * sd, top * 1.16, "1.96 SD", ha="center", fontsize=7.8, color=GRAY)
    a1.set_title("Sampling distribution of $\\hat{p}$ (true $p$ = 0.60, $n$ = 100)", fontsize=8.8)
    a1.set_yticks([])
    a1.spines["left"].set_visible(False)
    samples = [(0.56, "Sample 1"), (0.66, "Sample 2"), (0.70, "Sample 3")]
    for i, (ph, lab) in enumerate(samples):
        y = 3 - i
        me = 1.96 * sd
        hit = ph - me <= p <= ph + me
        col = BLUE if hit else ORANGE
        a2.plot([ph - me, ph + me], [y, y], color=col, lw=2.2)
        a2.plot(ph, y, "o", color=col, ms=5)
        a2.text(0.395, y, lab, va="center", fontsize=7.8)
        a2.text(ph + me + 0.006, y, "captures $p$" if hit else "misses $p$", va="center", fontsize=7.8, color=col)
    a2.axvline(p, color=NAVY, lw=0.8, ls=":")
    a2.set_ylim(0.4, 3.6)
    a2.set_xlim(0.39, 0.85)
    a2.set_yticks([])
    a2.spines["left"].set_visible(False)
    a2.set_title("Intervals $\\hat{p} \\pm 1.96$ SD from three samples", fontsize=8.8)
    ticks = [0.45, 0.50, 0.55, 0.60, 0.65, 0.70, 0.75, 0.80]
    a2.set_xticks(ticks)
    a2.set_xticklabels([f"{t:.2f}" for t in ticks], fontsize=7.6)
    a2.set_xlabel("$\\hat{p}$")
    fig.tight_layout()
    return save(fig, "ci_idea")


def ci_sim():
    fig, ax = plt.subplots(figsize=(6.4, 3.0))
    n = len(D.SIM_PHAT)
    for i in range(n):
        lo, hi, ph = D.SIM_LO[i], D.SIM_HI[i], D.SIM_PHAT[i]
        hit = lo <= 0.6 <= hi
        col = BLUE if hit else ORANGE
        ax.plot([i + 1, i + 1], [lo, hi], color=col, lw=1.6 if hit else 2.2)
        ax.plot(i + 1, ph, "o", color=col, ms=2.6)
    ax.hlines(0.6, 0, n + 0.8, color=NAVY, lw=1, ls="--")
    ax.text(n + 1.2, 0.6, "$p$ = 0.60", va="center", fontsize=8)
    ax.set_xlim(0, n + 7)
    ax.set_xlabel("Sample number")
    ax.set_ylabel("95% interval for $p$")
    ax.set_xticks([1, 10, 20, 30, 40, 50])
    ax.tick_params(labelsize=7.6)
    fig.tight_layout()
    return save(fig, "ci_sim")


# ------------------------------------------------------------------ Part 2
def zstar():
    fig, axs = plt.subplots(1, 2, figsize=(4.1, 2.0), sharey=True)
    for ax, C, zs, title in [(axs[0], .95, 1.96, "(a) 95% confidence"), (axs[1], .92, 1.751, "(b) 92% confidence")]:
        curve(ax, 0, 1)
        fill(ax, 0, 1, -zs, zs)
        fill(ax, 0, 1, -9, -zs, SHADE2)
        fill(ax, 0, 1, zs, 9, SHADE2)
        ax.text(0, 0.13, f"{C:.2f}", ha="center", fontsize=9.5)
        t = f"{(1 - C) / 2:.3f}".rstrip("0")
        ax.annotate(t, xy=(zs + 0.3, 0.012), xytext=(zs + 0.9, 0.2), fontsize=8.8,
                    ha="center", arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
        ax.annotate(t, xy=(-zs - 0.3, 0.012), xytext=(-zs - 0.9, 0.2), fontsize=8.8,
                    ha="center", arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.set_xticks([-zs, 0, zs])
        ax.set_xticklabels([f"\u2212{zs:g}", "0", f"{zs:g}"], fontsize=8.6)
        ax.set_title(title, fontsize=9.5)
        ax.set_xlim(-3.8, 3.8)
        ax.set_ylim(0, 0.46)
        ax.set_xlabel("$z$")
    fig.tight_layout()
    return save(fig, "zstar")


# ------------------------------------------------------------------ Part 3
def interval_rows(ax, rows, ref=None, ticks=None, fmt="{:.2f}", labx=None):
    for i, (lo, hi, mid, lab) in enumerate(rows):
        y = len(rows) - i
        ax.plot([lo, hi], [y, y], color=BLUE, lw=2.4, solid_capstyle="butt")
        ax.plot([lo, lo], [y - 0.15, y + 0.15], color=BLUE, lw=1.2)
        ax.plot([hi, hi], [y - 0.15, y + 0.15], color=BLUE, lw=1.2)
        ax.plot(mid, y, "o", color=NAVY, ms=4)
        if lab:
            ax.text(labx, y, lab, ha="left", va="center", fontsize=7.8)
    if ref is not None:
        ax.axvline(ref[0], color=RED, lw=1, ls="--")
        ax.text(ref[0], len(rows) + 0.55, ref[1], ha="center", va="center", fontsize=7.8, color=RED,
                bbox=dict(fc="white", ec="none", pad=1.2))
    ax.set_ylim(0.4, len(rows) + 0.9)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    if ticks is not None:
        ax.set_xticks(ticks)
        ax.set_xticklabels([mstr(fmt.format(t)) for t in ticks], fontsize=7.6)


def widths():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 1.7))
    rows = [(0.5945, 0.6655, 0.63, "90%"), (0.5877, 0.6723, 0.63, "95%"), (0.5744, 0.6856, 0.63, "99%")]
    interval_rows(axs[0], rows, ticks=[0.56, 0.60, 0.64, 0.68, 0.72], labx=0.538)
    axs[0].set_xlim(0.535, 0.72)
    axs[0].set_title("(a) Same data, $n$ = 500", fontsize=8.6)
    se4 = sqrt(.63 * .37 / 2000)
    rows = [(0.5877, 0.6723, 0.63, "$n$ = 500"), (0.63 - 1.96 * se4, 0.63 + 1.96 * se4, 0.63, "$n$ = 2,000")]
    interval_rows(axs[1], rows, ticks=[0.56, 0.60, 0.64, 0.68, 0.72], labx=0.515)
    axs[1].set_xlim(0.51, 0.72)
    axs[1].set_title("(b) 95% confidence, $\\hat{p}$ = 0.63", fontsize=8.6)
    for ax in axs:
        ax.set_xlabel("$p$")
    fig.tight_layout()
    return save(fig, "widths")


# ------------------------------------------------------------------ Part 4
def null_dist():
    mu, sd = 0.60, 0.0219
    fig, ax = plt.subplots(figsize=(5.6, 1.95))
    curve(ax, mu, sd)
    fill(ax, mu, sd, -1, 0.55, SHADE2)
    ax.axvline(0.55, color=RED, lw=1, ls="--")
    top = norm.pdf(mu, mu, sd)
    ax.text(0.55, top * 1.05, "observed $\\hat{p}$ = 0.55", ha="center", fontsize=8, color=RED)
    ax.annotate("P-value \u2248 0.0113", xy=(0.545, top * 0.02), xytext=(0.528, top * 0.45), fontsize=8,
                ha="center", arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
    ax.text(0.635, top * 0.7, "values of $\\hat{p}$ if\n$H_0$: $p$ = 0.60 is true", fontsize=8, ha="left")
    ax.set_ylim(0, top * 1.2)
    ax.set_xlim(0.515, 0.685)
    clean(ax, [0.52, 0.54, 0.56, 0.58, 0.60, 0.62, 0.64, 0.66, 0.68], "{:.2f}")
    ax.set_xlabel("$\\hat{p}$")
    fig.tight_layout()
    return save(fig, "null_dist")


def alt_types():
    fig, axs = plt.subplots(1, 3, figsize=(6.6, 1.55), sharey=True)
    cases = [("$H_a$: $p < p_0$", (-9, -1.5)), ("$H_a$: $p > p_0$", (1.5, 9)), ("$H_a$: $p \\neq p_0$", None)]
    for ax, (t, rng) in zip(axs, cases):
        curve(ax, 0, 1)
        if rng:
            fill(ax, 0, 1, rng[0], rng[1], SHADE2)
        else:
            fill(ax, 0, 1, -9, -1.5, SHADE2)
            fill(ax, 0, 1, 1.5, 9, SHADE2)
        ax.set_title(t, fontsize=8.6)
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.set_xticks([0])
        ax.set_xticklabels(["$p_0$"], fontsize=8)
        ax.set_ylim(0, 0.47)
    axs[0].annotate("left tail", xy=(-1.9, 0.03), xytext=(-2.6, 0.22), ha="center", fontsize=7.6,
                    arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
    axs[1].annotate("right tail", xy=(1.9, 0.03), xytext=(2.6, 0.22), ha="center", fontsize=7.6,
                    arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
    axs[2].text(0, 0.13, "both\ntails", ha="center", fontsize=7.6)
    fig.tight_layout()
    return save(fig, "alt_types")


def pshade(name, mu, sd, obs, tail, ticks, fmt, lab, lab_pos, xlabel="$\\hat{p}$", w=3.2, h=1.85):
    fig, ax = plt.subplots(figsize=(w, h))
    curve(ax, mu, sd)
    if tail == "right":
        fill(ax, mu, sd, obs, 9, SHADE2)
    elif tail == "left":
        fill(ax, mu, sd, -9, obs, SHADE2)
    else:
        d = abs(obs - mu)
        fill(ax, mu, sd, -9, mu - d, SHADE2)
        fill(ax, mu, sd, mu + d, 9, SHADE2)
    top = norm.pdf(mu, mu, sd)
    ax.annotate(lab, xy=(lab_pos[0], top * lab_pos[1]), xytext=(lab_pos[2], top * lab_pos[3]), fontsize=8,
                ha="center", arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
    ax.set_ylim(0, top * 1.15)
    ax.set_xlim(mu - 3.7 * sd, mu + 3.7 * sd)
    clean(ax, ticks, fmt)
    ax.set_xlabel(xlabel)
    fig.tight_layout()
    return save(fig, name)


# ------------------------------------------------------------------ Part 6
def power():
    s0, s1, crit = 0.0374, 0.0396, 0.3615
    fig, ax = plt.subplots(figsize=(6.2, 2.25))
    curve(ax, 0.30, s0, NAVY)
    curve(ax, 0.38, s1, GREEN)
    fill(ax, 0.38, s1, crit, 9, "#BFE3CC", 0.9)
    fill(ax, 0.38, s1, -9, crit, "#F6DCC7", 0.9)
    fill(ax, 0.30, s0, crit, 9, BLUE, 0.75)
    ax.axvline(crit, color=RED, lw=1, ls="--")
    top = norm.pdf(0.30, 0.30, s0)
    ax.text(crit + 0.003, top * 1.12, "reject $H_0$ if $\\hat{p} \\geq$ 0.3615", ha="left", fontsize=7.8, color=RED)
    ax.text(0.30, top * 1.02, "if $p$ = 0.30", ha="center", fontsize=7.8, color=NAVY)
    ax.text(0.405, top * 0.92, "if $p$ = 0.38", ha="left", fontsize=7.8, color=GREEN)
    ax.annotate("power \u2248 0.68", xy=(0.40, top * 0.4), xytext=(0.465, top * 0.55), fontsize=8,
                ha="center", arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
    ax.annotate("$\\alpha$ = 0.05", xy=(0.372, top * 0.04), xytext=(0.445, top * 0.16), fontsize=8,
                ha="center", arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
    ax.annotate("P(Type II) \u2248 0.32", xy=(0.345, top * 0.28), xytext=(0.215, top * 0.62), fontsize=8,
                ha="center", arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
    ax.set_ylim(0, top * 1.28)
    ax.set_xlim(0.17, 0.52)
    clean(ax, [0.18, 0.22, 0.26, 0.30, 0.34, 0.38, 0.42, 0.46, 0.50], "{:.2f}")
    ax.set_xlabel("$\\hat{p}$")
    fig.tight_layout()
    return save(fig, "power")


# ------------------------------------------------------------------ Part 7
def ci_test():
    fig, ax = plt.subplots(figsize=(3.4, 2.05))
    lo, hi = 0.406, 0.504
    ax.plot([lo, hi], [1, 1], color=BLUE, lw=3.2, solid_capstyle="butt")
    ax.plot(0.455, 1, "o", color=NAVY, ms=5)
    ax.text((lo + hi) / 2, 1.22, "95% interval: 0.406 to 0.504", ha="center", fontsize=8.5, color=BLUE)
    for v, ok in [(0.38, False), (0.45, True), (0.50, True), (0.55, False)]:
        col = GREEN if ok else RED
        ax.plot(v, 0.62, "v", color=col, ms=6.5)
        ax.text(v, 0.18, f"{v:.2f}\n" + ("plausible" if ok else "reject"), ha="center", fontsize=8.2,
                color=col, va="center")
    ax.set_ylim(-0.2, 1.45)
    ax.set_xlim(0.355, 0.585)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ticks = [0.38, 0.42, 0.46, 0.50, 0.54, 0.58]
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{t:.2f}" for t in ticks], fontsize=8)
    ax.set_xlabel("$p_0$ (null value)", fontsize=9)
    fig.tight_layout()
    return save(fig, "ci_test")


# ------------------------------------------------------------------ Part 8
def diff_cases():
    fig, ax = plt.subplots(figsize=(6.2, 1.75))
    rows = [(-0.06, 0.10, 0.02, "A: contains 0"), (0.03, 0.17, 0.10, "B: all positive"),
            (-0.21, -0.05, -0.13, "C: all negative")]
    interval_rows(ax, rows, ref=(0, "0 (no difference)"), ticks=[-0.20, -0.10, 0, 0.10, 0.20], labx=0.215)
    ax.set_xlim(-0.25, 0.33)
    ax.set_xlabel("$p_1 - p_2$")
    fig.tight_layout()
    return save(fig, "diff_cases")


def ex81():
    fig, ax = plt.subplots(figsize=(3.1, 1.3))
    interval_rows(ax, [(0.056, 0.204, 0.13, "")], ref=(0, "0"), ticks=[0, 0.05, 0.10, 0.15, 0.20, 0.25])
    ax.set_xlim(-0.03, 0.27)
    ax.set_xlabel("$p_T - p_A$")
    fig.tight_layout()
    return save(fig, "ex81")


def main():
    ci_idea()
    ci_sim()
    zstar()
    widths()
    null_dist()
    alt_types()
    pshade("ex51", 0.30, 0.0374, 0.38, "right", [0.20, 0.25, 0.30, 0.35, 0.40], "{:.2f}",
           "P-value \u2248 0.016", (0.395, 0.04, 0.405, 0.5))
    pshade("ex52", 0.50, 0.025, 0.455, "two", [0.42, 0.455, 0.50, 0.545, 0.58], "{:g}",
           "each tail \u2248 0.036", (0.449, 0.06, 0.428, 0.62))
    power()
    ci_test()
    diff_cases()
    ex81()
    pshade("ex91", 0, 0.0371, 0.08, "right", [-0.08, -0.04, 0, 0.04, 0.08, 0.12], "{:.2f}",
           "P-value \u2248 0.015", (0.095, 0.03, 0.105, 0.5), xlabel="$\\hat{p}_R - \\hat{p}_N$")
    pshade("ex92", 0, 0.0379, 0.0317, "two", [-0.10, -0.05, 0, 0.05, 0.10], "{:.2f}",
           "total \u2248 0.40", (0.06, 0.25, 0.095, 0.7), xlabel="$\\hat{p}_M - \\hat{p}_W$")


if __name__ == "__main__":
    main()
    print("figures done")
