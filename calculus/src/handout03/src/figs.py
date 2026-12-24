import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Wedge

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = ROOT + "/fig/"
os.makedirs(OUT, exist_ok=True); os.makedirs(ROOT + '/preview', exist_ok=True)
plt.rcParams.update({
    "font.family": "serif",
    "mathtext.fontset": "cm",
    "font.serif": ["DejaVu Serif"],
    "font.size": 11,
    "svg.fonttype": "path",
    "axes.linewidth": 1.0,
})
BLUE = "#1f5fa8"
RED = "#c0392b"
GREEN = "#1e8449"
ORANGE = "#d35400"
GRAY = "#7f8c8d"


def axes(ax, xlim, ylim, xticks=(), yticks=(), xlabel="x", ylabel="y", grid=True, ticklabels=True):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.spines["left"].set_position("zero")
    ax.spines["bottom"].set_position("zero")
    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    ax.set_xticks(list(xticks))
    ax.set_yticks(list(yticks))
    if not ticklabels:
        ax.set_xticklabels([])
        ax.set_yticklabels([])
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_fontsize(10)
    if grid:
        ax.grid(True, color="#dddddd", linewidth=0.6, zorder=0)
    ax.plot(1, 0, ">k", transform=ax.get_yaxis_transform(), clip_on=False, ms=5)
    ax.plot(0, 1, "^k", transform=ax.get_xaxis_transform(), clip_on=False, ms=5)
    ax.text(1.0, 0, "  " + xlabel, transform=ax.get_yaxis_transform(), va="center", ha="left", fontsize=12, style="italic")
    ax.text(0, 1.02, ylabel, transform=ax.get_xaxis_transform(), va="bottom", ha="center", fontsize=12, style="italic")


def boxaxes(ax, xlim, ylim, xticks=(), yticks=(), xlabel="x", ylabel="y"):
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_xticks(list(xticks))
    ax.set_yticks(list(yticks))
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_fontsize(10)
    ax.spines["right"].set_visible(False)
    ax.spines["top"].set_visible(False)
    ax.grid(True, color="#dddddd", linewidth=0.6, zorder=0)
    ax.axhline(0, color="k", lw=0.9, zorder=1)
    if xlim[0] < 0 < xlim[1]:
        ax.axvline(0, color="k", lw=0.9, zorder=1)
    ax.set_xlabel(xlabel, fontsize=12, style="italic", labelpad=1)
    ax.set_ylabel(ylabel, fontsize=12, style="italic", rotation=0, labelpad=12)


def openpt(ax, x, y, c=BLUE):
    ax.plot([x], [y], "o", ms=7, mfc="white", mec=c, mew=1.8, zorder=5)


def closedpt(ax, x, y, c=BLUE):
    ax.plot([x], [y], "o", ms=7, mfc=c, mec=c, zorder=5)


def curve(ax, f, a, b, c=BLUE, lw=2.2, n=600, **kw):
    x = np.linspace(a, b, n)
    ax.plot(x, f(x), color=c, lw=lw, zorder=3, **kw)


def save(fig, name):
    fig.savefig(OUT + name + ".svg", bbox_inches="tight", pad_inches=0.05)
    plt.close(fig)

from matplotlib.patches import Rectangle

from matplotlib.patches import FancyBboxPatch, FancyArrowPatch

def mbox(ax, x, y, w, h, text, fc="#eef4fb", ec=BLUE, fs=16):
    ax.add_patch(FancyBboxPatch((x - w/2, y - h/2), w, h, boxstyle="round,pad=0.02,rounding_size=0.08", fc=fc, ec=ec, lw=1.6))
    ax.text(x, y, text, ha="center", va="center", fontsize=fs)

def arrow(ax, x0, y0, x1, y1, c="k", lw=1.4, ms=14, rad=0.0):
    ax.add_patch(FancyArrowPatch((x0, y0), (x1, y1), arrowstyle="-|>", mutation_scale=ms, color=c, lw=lw, connectionstyle=f"arc3,rad={rad}"))

# H01 function machines
def h01():
    fig, ax = plt.subplots(figsize=(6.4, 1.5))
    ax.set_xlim(0, 10); ax.set_ylim(0, 2); ax.axis("off")
    ax.text(0.4, 1, r"$x$", fontsize=16, ha="center", va="center")
    arrow(ax, 0.75, 1, 2.0, 1)
    mbox(ax, 2.8, 1, 1.4, 1.1, r"$g$", fc="#eaf7ef", ec=GREEN)
    ax.text(2.8, 0.15, "inside", fontsize=10, ha="center", color=GREEN)
    arrow(ax, 3.55, 1, 5.35, 1)
    ax.text(4.45, 1.3, r"$g(x)$", fontsize=14, ha="center", va="bottom")
    mbox(ax, 6.15, 1, 1.4, 1.1, r"$f$")
    ax.text(6.15, 0.15, "outside", fontsize=10, ha="center", color=BLUE)
    arrow(ax, 6.9, 1, 8.2, 1)
    ax.text(9.05, 1, r"$f(g(x))$", fontsize=15, ha="center", va="center")
    save(fig, "h01_machines")

# H02 chain of rates
def h02():
    fig, ax = plt.subplots(figsize=(6.0, 2.1))
    ax.set_xlim(0, 10); ax.set_ylim(-0.6, 2.6); ax.axis("off")
    for x, t in [(1, r"$x$"), (5, r"$u$"), (9, r"$y$")]:
        ax.add_patch(plt.Circle((x, 1.7), 0.42, fc="#eef4fb", ec=BLUE, lw=1.6))
        ax.text(x, 1.7, t, fontsize=16, ha="center", va="center")
    arrow(ax, 1.5, 1.7, 4.5, 1.7)
    arrow(ax, 5.5, 1.7, 8.5, 1.7)
    ax.text(3, 1.95, r"$\dfrac{du}{dx}=2$", fontsize=13, ha="center", va="bottom")
    ax.text(7, 1.95, r"$\dfrac{dy}{du}=3$", fontsize=13, ha="center", va="bottom")
    arrow(ax, 1.3, 1.15, 8.7, 1.15, c=RED, rad=0.25)
    ax.text(5, -0.15, r"$\dfrac{dy}{dx}=3\cdot 2=6$", fontsize=13, ha="center", va="center", color=RED)
    save(fig, "h02_chain")

def seggraph(ax, pts, xlim, ylim, name, color=BLUE, label_xy=None):
    axes(ax, xlim, ylim, xticks=range(1, int(xlim[1]) + 1), yticks=range(1, int(ylim[1]) + 1))
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=2.2, zorder=3)
    closedpt(ax, xs[0], ys[0], color); closedpt(ax, xs[-1], ys[-1], color)
    for p in pts[1:-1]:
        ax.plot([p[0]], [p[1]], "o", ms=4, color=color, zorder=4)
    if label_xy:
        ax.text(*label_xy, name, color=color, fontsize=13, bbox=dict(fc="white", ec="none", pad=1))

# H03 graphs of f and g for Lesson 4
def h03():
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.9))
    seggraph(axs[0], [(0, 4), (3, 1), (6, 4)], (-0.4, 6.6), (-0.4, 5.6), r"$y=f(x)$", label_xy=(4.3, 4.6))
    seggraph(axs[1], [(0, 1), (2, 5), (4, 3), (6, 4)], (-0.4, 6.6), (-0.4, 5.6), r"$y=g(x)$", color=GREEN, label_xy=(4.4, 4.75))
    fig.tight_layout(w_pad=2.0)
    save(fig, "h03_graphs_fg")

# H04 graphs for Practice 4
def h04():
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 2.9))
    seggraph(axs[0], [(0, 0), (2, 4), (5, 1), (6, 3)], (-0.4, 6.6), (-0.4, 5.6), r"$y=f(x)$", label_xy=(2.6, 4.6))
    seggraph(axs[1], [(0, 5), (3, 2), (6, 5)], (-0.4, 6.6), (-0.4, 5.6), r"$y=g(x)$", color=GREEN, label_xy=(2.3, 4.6))
    fig.tight_layout(w_pad=2.0)
    save(fig, "h04_graphs_practice")

# H05 exponential bases with tangent at 0
def h05():
    fig, ax = plt.subplots(figsize=(4.6, 3.6))
    axes(ax, (-2.2, 2.2), (-0.6, 5.2), xticks=[-2, -1, 1, 2], yticks=[1, 2, 3, 4, 5])
    for a, c, lab, xe, dx in [(2, GREEN, r"$2^x$", 2.12, 0.0), (np.e, BLUE, r"$e^x$", 1.52, 0.0), (3, RED, r"$3^x$", 1.40, 0.0)]:
        curve(ax, lambda x, a=a: a**x, -2.1, np.log(5.1) / np.log(a), c=c, lw=1.9)
        m = np.log(a)
        x = np.linspace(-1.0, 1.0, 10)
        ax.plot(x, 1 + m * x, color=c, lw=1.0, ls="--")
    from matplotlib.lines import Line2D
    hs = [Line2D([], [], color=RED, lw=1.9), Line2D([], [], color=BLUE, lw=1.9), Line2D([], [], color=GREEN, lw=1.9)]
    ax.legend(hs, [r"$y=3^x$", r"$y=e^x$", r"$y=2^x$"], loc="upper left", fontsize=10, frameon=True, framealpha=1, edgecolor="#cccccc")
    closedpt(ax, 0, 1, "k")
    ax.text(2.15, 0.35, "dashed lines:\ntangents at $x=0$", fontsize=9, color=GRAY, ha="right")
    save(fig, "h05_bases")

# H06 circle with tangents
def h06():
    fig, ax = plt.subplots(figsize=(4.0, 4.0))
    axes(ax, (-6.6, 7.6), (-6.6, 7.6), xticks=[3], yticks=[-4, 4])
    t = np.linspace(0, 2 * np.pi, 500)
    ax.plot(5 * np.cos(t), 5 * np.sin(t), color=BLUE, lw=2.2, zorder=3)
    ax.set_aspect("equal")
    x = np.linspace(-0.2, 7.3, 10)
    ax.plot(x, 4 - 0.75 * (x - 3), color=RED, lw=1.4, ls="--")
    ax.plot(x, -4 + 0.75 * (x - 3), color=RED, lw=1.4, ls="--")
    closedpt(ax, 3, 4, "k"); closedpt(ax, 3, -4, "k")
    ax.text(3.3, 4.5, "(3, 4)\nslope $-\\frac{3}{4}$", fontsize=9.5, ha="left", va="bottom")
    ax.text(3.3, -4.5, "(3, $-4$)\nslope $\\frac{3}{4}$", fontsize=9.5, ha="left", va="top")
    ax.text(-4.6, 6.0, r"$x^2+y^2=25$", color=BLUE, fontsize=11, ha="center")
    save(fig, "h06_circle")

# H07 tilted ellipse x^2 - xy + y^2 = 3
def h07():
    fig, ax = plt.subplots(figsize=(4.2, 4.2))
    axes(ax, (-3.0, 3.4), (-3.0, 3.4), xticks=[-1, 1, 2], yticks=[-1, 1, 2])
    X, Y = np.meshgrid(np.linspace(-3, 3.4, 600), np.linspace(-3, 3.4, 600))
    ax.contour(X, Y, X**2 - X * Y + Y**2, levels=[3], colors=[BLUE], linewidths=2.2, zorder=3)
    ax.set_aspect("equal")
    for (px, py) in [(1, 2), (-1, -2)]:
        ax.plot([px - 0.7, px + 0.7], [py, py], color=RED, lw=1.5)
        closedpt(ax, px, py, RED)
    for (px, py) in [(2, 1), (-2, -1)]:
        ax.plot([px, px], [py - 0.7, py + 0.7], color=GREEN, lw=1.5)
        closedpt(ax, px, py, GREEN)
    ax.text(1.0, 2.25, "(1, 2)", color=RED, fontsize=10, ha="center", va="bottom")
    ax.text(-1.0, -2.25, "($-1$, $-2$)", color=RED, fontsize=10, ha="center", va="top")
    ax.text(2.2, 1.0, "(2, 1)", color=GREEN, fontsize=10, ha="left", va="center")
    ax.text(-2.2, -1.0, "($-2$, $-1$)", color=GREEN, fontsize=10, ha="right", va="center")
    save(fig, "h07_ellipse")

# H08 inverse functions 2^x and log2 x
def h08():
    fig, ax = plt.subplots(figsize=(4.6, 4.4))
    axes(ax, (-1.6, 4.6), (-1.6, 4.6), xticks=[-1, 1, 2, 3, 4], yticks=[-1, 1, 2, 3, 4])
    ax.set_aspect("equal")
    curve(ax, lambda x: 2**x, -1.5, np.log2(4.5), c=BLUE)
    curve(ax, lambda x: np.log2(x), 2**-1.5, 4.5, c=GREEN)
    x = np.linspace(-1.5, 4.5, 10)
    ax.plot(x, x, color=GRAY, lw=1.0, ls=":")
    m = 2 * np.log(2)
    x = np.linspace(0.0, 2.0, 10); ax.plot(x, 2 + m * (x - 1), color=RED, lw=1.3, ls="--")
    x = np.linspace(0.6, 4.3, 10); ax.plot(x, 1 + (x - 2) / m, color=RED, lw=1.3, ls="--")
    closedpt(ax, 1, 2, "k"); closedpt(ax, 2, 1, "k")
    ax.annotate("(1, 2)\nslope\n$\\approx 1.39$", xy=(0.95, 2.05), xytext=(-1.05, 2.15), fontsize=9.5, ha="left", va="bottom", arrowprops=dict(arrowstyle="-", color="0.45", lw=0.8, shrinkA=2, shrinkB=4))
    ax.text(2.15, 0.85, "(2, 1)\nslope $\\approx 0.72$", fontsize=9.5, ha="left", va="top", bbox=dict(facecolor="white", edgecolor="none", pad=1.0))
    ax.text(-1.4, 0.9, r"$y=2^x$", color=BLUE, fontsize=11, va="bottom")
    ax.text(3.6, 1.45, r"$y=\log_2 x$", color=GREEN, fontsize=11, ha="center", va="top")
    ax.text(3.9, 4.2, r"$y=x$", color=GRAY, fontsize=10, ha="right")
    save(fig, "h08_inverse")

# H09 arcsin and arctan
def h09():
    fig, axs = plt.subplots(1, 2, figsize=(7.0, 3.0))
    ax = axs[0]
    axes(ax, (-1.6, 1.6), (-1.9, 1.9), xticks=[-1, 1], yticks=[-np.pi / 2, np.pi / 2])
    ax.set_yticklabels([r"$-\dfrac{\pi}{2}$", r"$\dfrac{\pi}{2}$"], fontsize=11)
    curve(ax, np.arcsin, -1, 1, n=2000)
    closedpt(ax, -1, -np.pi / 2); closedpt(ax, 1, np.pi / 2)
    ax.text(-0.95, 0.75, r"$y=\arcsin x$", color=BLUE, fontsize=11, ha="left")
    ax.set_title("domain $[-1,1]$", fontsize=10, pad=22)
    ax = axs[1]
    axes(ax, (-6.4, 6.4), (-1.9, 1.9), xticks=[-4, -2, 2, 4], yticks=[-np.pi / 2, np.pi / 2])
    ax.set_yticklabels([r"$-\dfrac{\pi}{2}$", r"$\dfrac{\pi}{2}$"], fontsize=11)
    curve(ax, np.arctan, -6.2, 6.2)
    ax.axhline(np.pi / 2, color=GRAY, ls="--", lw=1); ax.axhline(-np.pi / 2, color=GRAY, ls="--", lw=1)
    ax.text(-4.6, 0.75, r"$y=\arctan x$", color=BLUE, fontsize=11, ha="left")
    ax.set_title("domain: all real numbers", fontsize=10, pad=22)
    fig.tight_layout(w_pad=2.5)
    save(fig, "h09_arcsin_arctan")

# H10 bending: x^3 - 3x
def h10():
    fig, ax = plt.subplots(figsize=(5.0, 3.4))
    axes(ax, (-2.6, 2.6), (-3.4, 3.4), xticks=[-2, -1, 1, 2], yticks=[-2, 2])
    ax.axvspan(-2.6, 0, color="#fdf0ee", zorder=0)
    ax.axvspan(0, 2.6, color="#eaf7ef", zorder=0)
    curve(ax, lambda x: x**3 - 3 * x, -2.2, 2.2)
    ax.text(-0.95, -2.6, "$f''<0$: bends down", fontsize=10, color=RED, ha="center")
    ax.text(0.95, 2.6, "$f''>0$: bends up", fontsize=10, color=GREEN, ha="center")
    ax.text(0.15, 1.2, r"$y=x^3-3x$", color=BLUE, fontsize=11)
    save(fig, "h10_bending")

# H11 review graph
def h11():
    fig, ax = plt.subplots(figsize=(5.0, 3.2))
    seggraph(ax, [(-2, 0), (0, 4), (3, 1), (5, 3)], (-2.6, 5.6), (-0.6, 4.8), r"$y=f(x)$", label_xy=(3.6, 3.6))
    ax.set_xticks([-2, -1, 1, 2, 3, 4, 5]); ax.set_yticks([1, 2, 3, 4])
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_fontsize(10)
    save(fig, "h11_review")

for g in [h01, h02, h03, h04, h05, h06, h07, h08, h09, h10, h11]:
    g()
print("done")
