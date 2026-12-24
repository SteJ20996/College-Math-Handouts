"""Figures for Midterm 1. All are drawn from the exam's own data. Run: python3 figures.py"""
import os
os.environ.setdefault("HANDOUT_BUILD", "/tmp/midterm1_build")
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import norm
from lib import FIGDIR
import m1data as D

BLUE = "#2E6DA4"; NAVY = "#1F3A5F"; ORANGE = "#D9822B"; GRAY = "#777777"; SHADE = "#9CC3E6"
DPI = 220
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


def hist_texts():
    fig, ax = plt.subplots(figsize=(4.6, 2.3))
    edges = np.arange(0, 180, 20)
    ax.bar(edges[:-1], D.HIST_COUNTS, width=20, align="edge", color=SHADE, edgecolor=NAVY, lw=0.8)
    ax.set_xticks(edges)
    ax.set_xlabel("Number of text messages sent in one day", fontsize=8.5)
    ax.set_ylabel("Number of students", fontsize=8.5)
    ax.set_yticks(range(0, 25, 5))
    grid(ax, "y")
    return save(fig, "mc3_hist")


def box_row(ax, five, y, data=None, color=BLUE):
    mn, q1, md, q3, mx = five
    iqr = q3 - q1
    lo_f, hi_f = q1 - 1.5 * iqr, q3 + 1.5 * iqr
    if data is not None:
        inside = [v for v in data if lo_f <= v <= hi_f]
        outs = [v for v in data if v < lo_f or v > hi_f]
        wl, wh = min(inside), max(inside)
    else:
        wl, wh, outs = mn, mx, []
    ax.add_patch(plt.Rectangle((q1, y - 0.22), q3 - q1, 0.44, facecolor="#E8F0F8", edgecolor=color, lw=1.2))
    ax.plot([md, md], [y - 0.22, y + 0.22], color=color, lw=1.8)
    ax.plot([wl, q1], [y, y], color=color, lw=1.1)
    ax.plot([q3, wh], [y, y], color=color, lw=1.1)
    ax.plot([wl, wl], [y - 0.1, y + 0.1], color=color, lw=1.1)
    ax.plot([wh, wh], [y - 0.1, y + 0.1], color=color, lw=1.1)
    for o in outs:
        ax.plot(o, y, marker="*", ms=8, color=color)


def fr1_axis(with_a=False):
    fig, ax = plt.subplots(figsize=(5.4, 1.9))
    box_row(ax, D.B5, 0.6, D.STORE_B)
    if with_a:
        box_row(ax, D.A5, 1.6, D.STORE_A, color=ORANGE)
    ax.set_yticks([0.6, 1.6])
    ax.set_yticklabels(["Store B", "Store A"], fontsize=8.5)
    ax.set_ylim(0, 2.2)
    ax.set_xlim(15, 62)
    ax.set_xticks(range(15, 65, 5))
    ax.set_xlabel("Delivery time (minutes)", fontsize=8.5)
    grid(ax, "x")
    return save(fig, "fr1_box_key" if with_a else "fr1_box")


def fr5_linear():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.5))
    ax = axs[0]
    ax.scatter(D.X, D.Y, color=NAVY, s=18, zorder=3)
    xx = np.linspace(-0.3, 7.3, 50)
    ax.plot(xx, D.LIN.intercept + D.LIN.slope * xx, color=ORANGE, lw=1.1)
    ax.set_xlabel("Decades since 1790", fontsize=8.5)
    ax.set_ylabel("Population (millions)", fontsize=8.5)
    ax.set_title("Population with the least-squares line", fontsize=8.8)
    ax.set_xticks(range(8)); grid(ax)
    ax = axs[1]
    ax.scatter(D.X, D.LIN_RES, color=NAVY, s=18, zorder=3)
    ax.axhline(0, color=GRAY, lw=0.8)
    ax.set_xlabel("Decades since 1790", fontsize=8.5)
    ax.set_ylabel("Residual (millions)", fontsize=8.5)
    ax.set_title("Residual plot (linear model)", fontsize=8.8)
    ax.set_xticks(range(8)); ax.set_ylim(-5, 5); grid(ax)
    fig.tight_layout(w_pad=2.5)
    return save(fig, "fr5_linear")


def fr5_log():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.5))
    ax = axs[0]
    ax.scatter(D.X, D.LY, color=NAVY, s=18, zorder=3)
    xx = np.linspace(-0.3, 7.3, 50)
    ax.plot(xx, D.LOG.intercept + D.LOG.slope * xx, color=ORANGE, lw=1.1)
    ax.set_xlabel("Decades since 1790", fontsize=8.5)
    ax.set_ylabel("log(population)", fontsize=8.5)
    ax.set_title("log(population) with the least-squares line", fontsize=8.8)
    ax.set_xticks(range(8)); grid(ax)
    ax = axs[1]
    ax.scatter(D.X, D.LOG_RES, color=NAVY, s=18, zorder=3)
    ax.axhline(0, color=GRAY, lw=0.8)
    ax.set_xlabel("Decades since 1790", fontsize=8.5)
    ax.set_ylabel("Residual", fontsize=8.5)
    ax.set_title("Residual plot (model for log(population))", fontsize=8.8)
    ax.set_xticks(range(8)); ax.set_ylim(-0.01, 0.01); grid(ax)
    fig.tight_layout(w_pad=2.5)
    return save(fig, "fr5_log")


def table_curve(neg):
    fig, ax = plt.subplots(figsize=(1.7, 0.85))
    x = np.linspace(-3.4, 3.4, 300)
    ax.plot(x, norm.pdf(x), color=NAVY, lw=1)
    z = -1.0 if neg else 1.0
    xs = x[x <= z]
    ax.fill_between(xs, norm.pdf(xs), color=SHADE)
    ax.set_xticks([z]); ax.set_xticklabels(["z"])
    ax.set_yticks([]); ax.spines["left"].set_visible(False)
    ax.set_ylim(0, 0.45)
    return save(fig, "tableA_neg" if neg else "tableA_pos")


def all_figs():
    hist_texts(); fr1_axis(); fr1_axis(True); fr5_linear(); fr5_log(); table_curve(True); table_curve(False)


if __name__ == "__main__":
    all_figs()
    print("figures ok")
