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


# F1: secant lines approaching tangent for s(t)=16t^2 at t=1
def f_secant():
    fig, ax = plt.subplots(figsize=(5.2, 3.6))
    s = lambda t: 16 * t ** 2
    axes(ax, (-0.1, 2.25), (-5, 75), xticks=[0.5, 1, 1.5, 2], yticks=[16, 32, 48, 64], xlabel="t", ylabel="s")
    curve(ax, s, 0, 2.15)
    cols = ["#9b59b6", ORANGE, GREEN]
    for h, c in zip([1.0, 0.5, 0.2], cols):
        m = (s(1 + h) - s(1)) / h
        x = np.linspace(0.35, 2.15, 10)
        ax.plot(x, 16 + m * (x - 1), color=c, lw=1.3, ls="--", zorder=2)
        closedpt(ax, 1 + h, s(1 + h), c)
        ax.text(2.17, {48: 72, 40: 63.5, 35.2: 56.5}[round(m, 1)], f"slope {round(m, 1):g}", color=c, fontsize=10, va="center")
    x = np.linspace(0.45, 2.15, 10)
    ax.plot(x, 16 + 32 * (x - 1), color=RED, lw=1.8, zorder=2)
    ax.text(2.17, 49.5, "tangent: slope 32", color=RED, fontsize=10, va="center")
    closedpt(ax, 1, 16, "k")
    ax.annotate("(1, 16)", (1, 16), (1.12, 6), fontsize=10)
    ax.text(0.15, 55, r"$s(t)=16t^2$", color=BLUE, fontsize=12)
    save(fig, "f01_secants")


# F2: three ways to have limit L at c
def f_three_cases():
    fig, axs = plt.subplots(1, 3, figsize=(6.6, 2.4))
    titles = [r"(a) $f(c)=L$", r"(b) $f(c)$ undefined", r"(c) $f(c)\neq L$"]
    g = lambda x: 0.35 * (x - 2) ** 2 + 0.8 + 0.3 * x
    c = 2.0
    L = g(c)
    for i, ax in enumerate(axs):
        axes(ax, (-0.2, 4.2), (-0.3, 4.2), grid=False, ticklabels=False, ylabel="")
        curve(ax, g, 0.2, 3.9)
        ax.plot([c, c], [0, L], color=GRAY, ls=":", lw=1)
        ax.plot([0, c], [L, L], color=GRAY, ls=":", lw=1)
        ax.text(c, -0.15, r"$c$", ha="center", va="top", fontsize=12)
        ax.text(-0.08, L, r"$L$", ha="right", va="center", fontsize=12)
        if i == 0:
            closedpt(ax, c, L)
        elif i == 1:
            openpt(ax, c, L)
        else:
            openpt(ax, c, L)
            closedpt(ax, c, 3.4)
        ax.set_title(titles[i], fontsize=11, pad=14)
    fig.tight_layout(w_pad=1.5)
    save(fig, "f02_three_cases")


# Graph A (lesson 3 example)
def graph_A(name="f03_graphA"):
    fig, ax = plt.subplots(figsize=(5.4, 4.0))
    axes(ax, (-4.4, 5.4), (-4.4, 6.4), xticks=[-4,-3,-2,-1,1,2,3,4,5], yticks=[-4,-3,-2,-1,1,2,3,4,5,6])
    curve(ax, lambda x: x + 4, -4, -2)
    closedpt(ax, -4, 0)
    openpt(ax, -2, 2)
    closedpt(ax, -2, 4)
    curve(ax, lambda x: -x, -2, 0)
    openpt(ax, 0, 0)
    curve(ax, lambda x: x + 1, 0, 2)
    closedpt(ax, 0, 1)
    openpt(ax, 2, 3)
    curve(ax, lambda x: 3 / (3 - x), 2, 3 - 3 / 6.4)
    curve(ax, lambda x: -1 / (x - 3), 3 + 1 / 4.4, 5)
    closedpt(ax, 5, -0.5)
    ax.axvline(3, color=RED, ls="--", lw=1.2, zorder=1)
    ax.text(3.1, 5.9, r"$x=3$", color=RED, fontsize=10)
    ax.text(-3.9, 5.3, r"$y=f(x)$", color=BLUE, fontsize=12)
    save(fig, name)


# F4: three ways a limit fails to exist
def f_dne():
    fig, axs = plt.subplots(1, 3, figsize=(6.6, 2.5))
    ax = axs[0]
    axes(ax, (-2.2, 2.2), (-0.6, 3.2), grid=False, ticklabels=False, ylabel="")
    curve(ax, lambda x: 0.4 * x + 1.4, -2, 0)
    openpt(ax, 0, 1.4)
    curve(ax, lambda x: 0.3 * x + 2.6, 0, 2)
    closedpt(ax, 0, 2.6)
    ax.set_title("(a) Jump", fontsize=11, pad=14)
    ax.text(-1.9, 2.75, "left: 1.4\nright: 2.6", fontsize=9, va="top")
    ax = axs[1]
    axes(ax, (-2.2, 2.2), (-0.6, 6.2), grid=False, ticklabels=False, ylabel="")
    curve(ax, lambda x: 1 / x ** 2, -2, -0.4)
    curve(ax, lambda x: 1 / x ** 2, 0.4, 2)
    ax.set_title("(b) Unbounded", fontsize=11, pad=14)
    ax.text(0.55, 5.0, r"$y=\dfrac{1}{x^2}$", fontsize=11, color=BLUE)
    ax = axs[2]
    axes(ax, (-0.45, 0.45), (-1.4, 1.6), grid=False, ticklabels=False, ylabel="")
    x = np.concatenate([np.linspace(-0.45, -0.004, 6000), np.linspace(0.004, 0.45, 6000)])
    xm = np.ma.masked_where(np.abs(x) < 0.0041, x)
    ax.plot(x[:6000], np.sin(1 / x[:6000]), color=BLUE, lw=0.8)
    ax.plot(x[6000:], np.sin(1 / x[6000:]), color=BLUE, lw=0.8)
    ax.set_title("(c) Oscillation", fontsize=11, pad=14)
    ax.text(0.12, 1.15, r"$y=\sin\dfrac{1}{x}$", fontsize=11, color=BLUE)
    fig.tight_layout(w_pad=1.2)
    save(fig, "f04_dne")


# Graph B (lesson 3 practice, lesson 9 practice)
def graph_B():
    fig, ax = plt.subplots(figsize=(5.4, 4.0))
    axes(ax, (-3.4, 4.4), (-2.4, 5.4), xticks=[-3,-2,-1,1,2,3,4], yticks=[-2,-1,1,2,3,4,5])
    curve(ax, lambda x: 2 + 0 * x, -3, -1)
    closedpt(ax, -3, 2)
    openpt(ax, -1, 2)
    closedpt(ax, -1, -1)
    curve(ax, lambda x: x ** 2, -1, 1)
    openpt(ax, -1, 1)
    openpt(ax, 1, 1)
    closedpt(ax, 1, 3)
    curve(ax, lambda x: x, 1, 3)
    closedpt(ax, 3, 3)
    curve(ax, lambda x: 1 / (x - 3), 3 + 1 / 5.4, 4.4)
    ax.axvline(3, color=RED, ls="--", lw=1.2, zorder=1)
    ax.text(3.08, -2.1, r"$x=3$", color=RED, fontsize=10)
    ax.text(-3.2, 4.6, r"$y=f(x)$", color=BLUE, fontsize=12)
    save(fig, "f05_graphB")


# One-sided approach number line
def f_onesided():
    fig, ax = plt.subplots(figsize=(5.6, 1.3))
    ax.set_xlim(-0.5, 10.5)
    ax.set_ylim(-1.2, 1.4)
    ax.axis("off")
    ax.annotate("", (10.4, 0), (-0.4, 0), arrowprops=dict(arrowstyle="->", lw=1.2))
    ax.plot([5, 5], [-0.2, 0.2], "k", lw=1.2)
    ax.text(5, -0.45, r"$c$", ha="center", va="top", fontsize=13)
    for xs in [1.0, 2.6, 3.7, 4.4]:
        ax.plot([xs], [0], "o", color=GREEN, ms=5)
    for xs in [9.0, 7.4, 6.3, 5.6]:
        ax.plot([xs], [0], "o", color=ORANGE, ms=5)
    ax.annotate("", (4.75, 0.55), (0.8, 0.55), arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.6))
    ax.annotate("", (5.25, 0.55), (9.2, 0.55), arrowprops=dict(arrowstyle="->", color=ORANGE, lw=1.6))
    ax.text(2.6, 0.85, r"$x\to c^{-}$  (from the left)", color=GREEN, ha="center", fontsize=11)
    ax.text(7.4, 0.85, r"$x\to c^{+}$  (from the right)", color=ORANGE, ha="center", fontsize=11)
    save(fig, "f06_onesided")


# Table trap: sin(pi/x)
def f_trap():
    fig, ax = plt.subplots(figsize=(5.0, 2.6))
    axes(ax, (-0.05, 0.55), (-1.4, 1.5), xticks=[0.1, 0.2, 0.3, 0.4, 0.5], yticks=[-1, 1])
    x = np.linspace(0.006, 0.55, 20000)
    ax.plot(x, np.sin(np.pi / x), color=BLUE, lw=0.8)
    for k in [2, 3, 4, 5, 10]:
        closedpt(ax, 1 / k, 0, RED)
    ax.text(0.3, 1.18, r"$y=\sin\dfrac{\pi}{x}$", color=BLUE, fontsize=11)
    ax.text(0.2, -1.3, "red points: the table only sees zeros", color=RED, fontsize=9)
    save(fig, "f07_trap")


# Lesson 6: graph of simplified rational with a hole; and |x-2|/(x-2)
def f_cancel():
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.8))
    ax = axs[0]
    axes(ax, (-1.6, 5.4), (-0.6, 3.6), xticks=range(-1, 6), yticks=[1, 2, 3])
    g = lambda x: (x + 3) / (x + 2)
    curve(ax, g, -1.5, 5.2)
    openpt(ax, 3, 1.2)
    ax.annotate(r"hole at $(3,\,\frac{6}{5})$", (3, 1.2), (2.2, 2.6), fontsize=10,
                arrowprops=dict(arrowstyle="->", color=GRAY))
    ax.set_title(r"$y=\dfrac{x^2-9}{x^2-x-6}$", fontsize=11, pad=14)
    ax = axs[1]
    axes(ax, (-0.6, 4.6), (-1.8, 1.8), xticks=range(1, 5), yticks=[])
    ax.text(0.9, -1.35, r"$y=-1$", fontsize=10, color=BLUE)
    ax.text(3.0, 1.15, r"$y=1$", fontsize=10, color=BLUE)
    curve(ax, lambda x: -1 + 0 * x, -0.5, 2)
    openpt(ax, 2, -1)
    curve(ax, lambda x: 1 + 0 * x, 2, 4.5)
    openpt(ax, 2, 1)
    ax.set_title(r"$y=\dfrac{|x-2|}{x-2}$", fontsize=11, pad=14)
    fig.tight_layout(w_pad=2)
    save(fig, "f08_cancel")


# Squeeze generic
def f_squeeze():
    fig, ax = plt.subplots(figsize=(4.8, 3.0))
    axes(ax, (-0.2, 4.2), (-0.2, 4.2), grid=False, ticklabels=False, ylabel="")
    c, L = 2.0, 2.0
    h = lambda x: L + 0.45 * (x - c) ** 2
    g = lambda x: L - 0.4 * (x - c) ** 2
    f = lambda x: L + 0.3 * (x - c) ** 2 * np.sin(4 * x)
    curve(ax, h, 0.2, 3.9, c=RED)
    curve(ax, g, 0.2, 3.9, c=GREEN)
    curve(ax, f, 0.2, 3.9, c=BLUE)
    ax.plot([c, c], [0, L], color=GRAY, ls=":", lw=1)
    ax.plot([0, c], [L, L], color=GRAY, ls=":", lw=1)
    ax.text(c, -0.12, r"$c$", ha="center", va="top", fontsize=12)
    ax.text(-0.08, L, r"$L$", ha="right", va="center", fontsize=12)
    from matplotlib.lines import Line2D
    hs = [Line2D([], [], color=RED, lw=2), Line2D([], [], color=BLUE, lw=2), Line2D([], [], color=GREEN, lw=2)]
    ax.legend(hs, [r"$h$ (top)", r"$f$", r"$g$ (bottom)"], loc="upper center", ncol=3, frameon=False, fontsize=10.5, handlelength=1.6)
    save(fig, "f09_squeeze")


def f_x2sin():
    fig, ax = plt.subplots(figsize=(4.8, 3.0))
    axes(ax, (-0.42, 0.42), (-0.17, 0.17), xticks=[-0.4, -0.2, 0.2, 0.4], yticks=[-0.1, 0.1])
    x = np.linspace(-0.42, 0.42, 4001)
    x = x[np.abs(x) > 1e-4]
    ax.plot(x, x ** 2, color=RED, lw=1.5, ls="--")
    ax.plot(x, -x ** 2, color=GREEN, lw=1.5, ls="--")
    ax.plot(x, x ** 2 * np.sin(1 / x), color=BLUE, lw=1.2)
    ax.lines[-3].set_label(r"$y=x^2$")
    ax.lines[-2].set_label(r"$y=-x^2$")
    ax.lines[-1].set_label(r"$y=x^2\sin\dfrac{1}{x}$")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.04), ncol=3, frameon=False, fontsize=11)
    save(fig, "f10_x2sin")


def f_unitcircle():
    fig, ax = plt.subplots(figsize=(3.8, 3.4))
    ax.set_aspect("equal")
    ax.axis("off")
    t = 0.85
    th = np.linspace(0, np.pi / 2, 200)
    ax.plot(np.cos(th), np.sin(th), color="k", lw=1.2)
    ax.plot([0, 1.25], [0, 0], "k", lw=1)
    ax.plot([0, 0], [0, 1.25], "k", lw=1)
    P = (np.cos(t), np.sin(t))
    T = (1, np.tan(t))
    ax.add_patch(Polygon([(0, 0), (1, 0), T], closed=True, fc="#f5b7b1", ec=RED, lw=1, alpha=0.6))
    ax.add_patch(Wedge((0, 0), 1, 0, np.degrees(t), fc="#aed6f1", ec=BLUE, lw=1, alpha=0.8))
    ax.add_patch(Polygon([(0, 0), (1, 0), P], closed=True, fc="#abebc6", ec=GREEN, lw=1, alpha=0.9))
    ax.plot([0, T[0]], [0, T[1]], "k", lw=1)
    ax.plot([1, 1], [0, T[1]], "k", lw=1)
    ax.plot([P[0], P[0]], [0, P[1]], color=GRAY, ls=":", lw=1)
    for pt, lab, off in [((0, 0), "O", (-0.08, -0.08)), ((1, 0), "A", (0.02, -0.1)), (P, "P", (-0.1, 0.03)), (T, "T", (0.03, 0.0))]:
        ax.plot(*pt, "ko", ms=3)
        ax.text(pt[0] + off[0], pt[1] + off[1], lab, fontsize=12)
    ax.text(0.2, 0.06, r"$x$", fontsize=12)
    ax.text(1.03, T[1] / 2, r"$\tan x$", fontsize=11)
    ax.text(P[0] - 0.02, P[1] / 2, r"$\sin x$", fontsize=10, ha="right")
    ax.text(0.45, -0.12, "1", fontsize=11)
    ax.set_xlim(-0.15, 1.45)
    ax.set_ylim(-0.2, 1.3)
    save(fig, "f11_unitcircle")


def f_sinx_over_x():
    fig, ax = plt.subplots(figsize=(5.0, 2.6))
    axes(ax, (-10.5, 10.5), (-0.4, 1.3), xticks=[-3 * np.pi, -2 * np.pi, -np.pi, np.pi, 2 * np.pi, 3 * np.pi], yticks=[1])
    ax.set_xticklabels([r"$-3\pi$", r"$-2\pi$", r"$-\pi$", r"$\pi$", r"$2\pi$", r"$3\pi$"])
    x = np.linspace(-10.4, 10.4, 3000)
    x = x[np.abs(x) > 1e-3]
    ax.plot(x, np.sin(x) / x, color=BLUE, lw=2)
    openpt(ax, 0, 1)
    ax.text(3.5, 0.75, r"$y=\dfrac{\sin x}{x}$", color=BLUE, fontsize=12)
    ax.annotate("hole at (0, 1)", (0, 1), (-9.5, 0.95), fontsize=10, arrowprops=dict(arrowstyle="->", color=GRAY))
    save(fig, "f12_sinx_x")


def f_va():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.0))
    ax = axs[0]
    axes(ax, (-3.4, 6.4), (-7, 9), xticks=range(-3, 7), yticks=[-6, -4, -2, 2, 4, 6, 8])
    f = lambda x: (x + 1) / (x - 2)
    curve(ax, f, -3.3, 2 - 3 / 8)
    curve(ax, f, 2 + 3 / 9, 6.3)
    ax.axvline(2, color=RED, ls="--", lw=1.2)
    ax.axhline(1, color=GRAY, ls="--", lw=1)
    ax.text(2.2, 7.6, r"$x\to2^{+}$: $+\infty$", fontsize=9, color=ORANGE)
    ax.text(-3.2, -6.2, r"$x\to2^{-}$: $-\infty$", fontsize=9, color=GREEN)
    ax.set_title(r"$y=\dfrac{x+1}{x-2}$", fontsize=11)
    ax = axs[1]
    axes(ax, (-4.4, 4.4), (-6, 7), xticks=range(-4, 5), yticks=[-4, -2, 2, 4, 6])
    g = lambda x: (x + 2) / (x + 1)
    curve(ax, g, -4.3, -1 - 1 / 7)
    curve(ax, g, -1 + 1 / 5, 4.3)
    openpt(ax, 2, 4 / 3)
    ax.axvline(-1, color=RED, ls="--", lw=1.2)
    ax.annotate(r"hole at $(2,\,\frac{4}{3})$", (2, 4 / 3), (1.0, 4.2), fontsize=10, arrowprops=dict(arrowstyle="->", color=GRAY))
    ax.text(-0.95, -5.6, r"$x=-1$", color=RED, fontsize=10)
    ax.set_title(r"$y=\dfrac{x^2-4}{x^2-x-2}$", fontsize=11)
    fig.tight_layout(w_pad=2)
    save(fig, "f13_va")


def f_ha():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.9))
    ax = axs[0]
    axes(ax, (-6.4, 8.4), (-4, 10), xticks=[-6, -4, -2, 2, 4, 6, 8], yticks=[-2, 2, 4, 6, 8])
    f = lambda x: 3 * x / (x - 1)
    curve(ax, f, -6.3, 1 - 3 / 7)
    curve(ax, f, 1 + 3 / 7, 8.3)
    ax.axhline(3, color=GREEN, ls="--", lw=1.2)
    ax.axvline(1, color=RED, ls="--", lw=1.2)
    ax.text(5.2, 3.4, r"$y=3$", color=GREEN, fontsize=10)
    ax.text(1.2, 9.0, r"$x=1$", color=RED, fontsize=10)
    ax.set_title(r"$y=\dfrac{3x}{x-1}$", fontsize=11)
    ax = axs[1]
    axes(ax, (-6.4, 6.4), (-1.6, 1.6), xticks=[-6, -4, -2, 2, 4, 6], yticks=[-1, 1])
    curve(ax, lambda x: x / np.sqrt(x ** 2 + 1), -6.3, 6.3)
    ax.axhline(1, color=GREEN, ls="--", lw=1.2)
    ax.axhline(-1, color=GREEN, ls="--", lw=1.2)
    ax.text(3.5, 1.15, r"$y=1$", color=GREEN, fontsize=10)
    ax.text(-6, -1.4, r"$y=-1$", color=GREEN, fontsize=10)
    ax.set_title(r"$y=\dfrac{x}{\sqrt{x^2+1}}$", fontsize=11)
    fig.tight_layout(w_pad=2)
    save(fig, "f14_ha")


def f_growth():
    fig, ax = plt.subplots(figsize=(4.8, 3.2))
    axes(ax, (-0.2, 8.4), (-1, 40), xticks=[2, 4, 6, 8], yticks=[10, 20, 30, 40])
    curve(ax, lambda x: np.log(x), 0.2, 8.2, c=GRAY)
    curve(ax, lambda x: np.sqrt(x), 0, 8.2, c=GREEN)
    curve(ax, lambda x: x ** 2, 0, 6.3, c=ORANGE)
    curve(ax, lambda x: np.exp(x), 0, 3.68, c=RED)
    ax.text(8.25, np.log(8.2) - 0.5, r"$\ln x$", color=GRAY, fontsize=11)
    ax.text(8.25, np.sqrt(8.2) + 1.0, r"$\sqrt{x}$", color=GREEN, fontsize=11)
    ax.text(6.35, 38, r"$x^2$", color=ORANGE, fontsize=11)
    ax.text(3.75, 38, r"$e^x$", color=RED, fontsize=11)
    save(fig, "f15_growth")


def f_disc_types():
    fig, axs = plt.subplots(1, 3, figsize=(6.6, 2.5))
    ax = axs[0]
    axes(ax, (-0.2, 4.2), (-0.3, 4.2), grid=False, ticklabels=False, ylabel="")
    curve(ax, lambda x: 0.3 * (x - 2) ** 2 + 1.5, 0.2, 3.9)
    openpt(ax, 2, 1.5)
    closedpt(ax, 2, 3.2)
    ax.set_title("(a) Removable", fontsize=11, pad=14)
    ax.text(0.3, 3.7, "limit exists", fontsize=9)
    ax = axs[1]
    axes(ax, (-0.2, 4.2), (-0.3, 4.2), grid=False, ticklabels=False, ylabel="")
    curve(ax, lambda x: 0.3 * x + 0.8, 0.2, 2)
    closedpt(ax, 2, 1.4)
    curve(ax, lambda x: 0.4 * x + 2.2, 2, 3.9)
    openpt(ax, 2, 3.0)
    ax.set_title("(b) Jump", fontsize=11, pad=14)
    ax.text(2.15, 0.4, "one-sided limits\ndiffer", fontsize=9)
    ax = axs[2]
    axes(ax, (-0.2, 4.2), (-0.3, 4.2), grid=False, ticklabels=False, ylabel="")
    curve(ax, lambda x: 0.5 / (2 - x) + 0.3, 0.2, 2 - 0.5 / 3.6)
    curve(ax, lambda x: 0.5 / (x - 2) + 0.3, 2 + 0.5 / 3.6, 3.9)
    ax.axvline(2, color=RED, ls="--", lw=1.1)
    ax.set_title("(c) Infinite", fontsize=11, pad=14)
    ax.text(2.25, 3.6, "vertical\nasymptote", fontsize=9, va="top")
    fig.tight_layout(w_pad=1.2)
    save(fig, "f16_disc_types")


def f_piecewise_k():
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.8))
    for ax, k, ttl in [(axs[0], 0, r"$k=0$: a jump at $x=2$"), (axs[1], 1, r"$k=1$: the pieces meet")]:
        axes(ax, (-0.6, 3.6), (-0.6, 6.6), xticks=[1, 2, 3], yticks=[2, 4, 6])
        curve(ax, lambda x: k * x + 1, -0.5, 2)
        closedpt(ax, 2, 2 * k + 1)
        curve(ax, lambda x: x ** 2 - k, 2, 3.4, c=ORANGE)
        if k == 0:
            openpt(ax, 2, 4, ORANGE)
        ax.set_title(ttl, fontsize=11, pad=14)
    fig.tight_layout(w_pad=2)
    save(fig, "f17_piecewise_k")


def f_ivt():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.9))
    ax = axs[0]
    axes(ax, (-0.2, 5.2), (-0.3, 5.0), grid=False, ticklabels=False, ylabel="")
    f = lambda x: 1 + 0.18 * x ** 3 - 1.1 * x ** 2 + 2.0 * x
    a, b = 0.5, 4.6
    curve(ax, f, a, b)
    closedpt(ax, a, f(a))
    closedpt(ax, b, f(b))
    N = 2.3
    ax.axhline(N, color=ORANGE, ls="--", lw=1.2)
    from numpy import roots
    xs = np.linspace(a, b, 4000)
    ys = f(xs) - N
    idx = np.where(np.sign(ys[:-1]) != np.sign(ys[1:]))[0]
    for i in idx:
        c = xs[i]
        ax.plot([c, c], [0, N], color=GRAY, ls=":", lw=1)
        closedpt(ax, c, N, ORANGE)
    ax.text(a, -0.12, r"$a$", ha="center", va="top", fontsize=12)
    ax.text(b, -0.12, r"$b$", ha="center", va="top", fontsize=12)
    ax.text(-0.08, f(a), r"$f(a)$", ha="right", va="center", fontsize=11)
    ax.text(-0.08, f(b), r"$f(b)$", ha="right", va="center", fontsize=11)
    ax.text(-0.08, N, r"$N$", ha="right", va="center", fontsize=11, color=ORANGE)
    ax.set_title("Continuous: the graph must cross y = N", fontsize=10, pad=14)
    ax = axs[1]
    axes(ax, (-0.2, 5.2), (-0.3, 5.0), grid=False, ticklabels=False, ylabel="")
    curve(ax, lambda x: 0.8 + 0.3 * x, 0.5, 2.5)
    openpt(ax, 2.5, 1.55)
    curve(ax, lambda x: 3.2 + 0.25 * (x - 2.5), 2.5, 4.6)
    closedpt(ax, 2.5, 3.2)
    closedpt(ax, 0.5, 0.95)
    closedpt(ax, 4.6, 3.2 + 0.25 * 2.1)
    ax.axhline(2.3, color=ORANGE, ls="--", lw=1.2)
    ax.text(-0.08, 2.3, r"$N$", ha="right", va="center", fontsize=11, color=ORANGE)
    ax.text(0.5, -0.12, r"$a$", ha="center", va="top", fontsize=12)
    ax.text(4.6, -0.12, r"$b$", ha="center", va="top", fontsize=12)
    ax.set_title("Not continuous: it can jump over y = N", fontsize=10, pad=14)
    fig.tight_layout(w_pad=2)
    save(fig, "f18_ivt")


def graph_C():
    fig, ax = plt.subplots(figsize=(5.0, 3.4))
    axes(ax, (-2.4, 4.4), (-0.6, 4.4), xticks=[-2,-1,1,2,3,4], yticks=range(1, 5))
    curve(ax, lambda x: x ** 2, -2, 1)
    closedpt(ax, -2, 4)
    openpt(ax, 1, 1)
    closedpt(ax, 1, 2)
    curve(ax, lambda x: (x + 1) / 2, 1, 3)
    openpt(ax, 3, 2)
    curve(ax, lambda x: x - 3, 3, 4)
    closedpt(ax, 3, 0)
    closedpt(ax, 4, 1)
    ax.text(2.4, 3.6, r"$y=f(x)$", color=BLUE, fontsize=12)
    save(fig, "f19_graphC")


def f_sqrt_trick():
    fig, ax = plt.subplots(figsize=(5.0, 2.8))
    axes(ax, (-12.5, 12.5), (-3.2, 3.2), xticks=[-12, -8, -4, 4, 8, 12], yticks=[-2, -1, 1, 2])
    f = lambda x: np.sqrt(4 * x ** 2 + 1) / (x + 3)
    curve(ax, f, -12.4, -3 - 0.7)
    curve(ax, f, -3 + 0.6, 12.4)
    ax.axhline(2, color=GREEN, ls="--", lw=1.1)
    ax.axhline(-2, color=GREEN, ls="--", lw=1.1)
    ax.axvline(-3, color=RED, ls="--", lw=1.1)
    ax.text(8, 2.25, r"$y=2$", color=GREEN, fontsize=10)
    ax.text(-12, -2.7, r"$y=-2$", color=GREEN, fontsize=10)
    ax.text(4.5, 0.6, r"$y=\dfrac{\sqrt{4x^2+1}}{x+3}$", color=BLUE, fontsize=11)
    save(fig, "f20_sqrt")


def f_sinx_over_x():
    fig, ax = plt.subplots(figsize=(5.0, 2.7))
    boxaxes(ax, (-10.5, 10.5), (-0.4, 1.3), xticks=[-3 * np.pi, -2 * np.pi, -np.pi, 0, np.pi, 2 * np.pi, 3 * np.pi], yticks=[0, 0.5, 1])
    ax.set_yticklabels(["0", "0.5", "1"])
    ax.set_xticklabels([r"$-3\pi$", r"$-2\pi$", r"$-\pi$", r"$0$", r"$\pi$", r"$2\pi$", r"$3\pi$"])
    x = np.linspace(-10.4, 10.4, 3000)
    x = x[np.abs(x) > 1e-3]
    ax.plot(x, np.sin(x) / x, color=BLUE, lw=2)
    openpt(ax, 0, 1)
    ax.text(4.0, 0.72, r"$y=\dfrac{\sin x}{x}$", color=BLUE, fontsize=12)
    ax.annotate("hole at (0, 1)", (0, 1), (-9.8, 1.08), fontsize=10, arrowprops=dict(arrowstyle="->", color=GRAY))
    save(fig, "f12_sinx_x")


def f_va():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.0))
    ax = axs[0]
    boxaxes(ax, (-3.4, 6.4), (-7, 9), xticks=range(-3, 7), yticks=[-6, -3, 0, 3, 6, 9])
    f = lambda x: (x + 1) / (x - 2)
    curve(ax, f, -3.3, 2 - 3 / 8)
    curve(ax, f, 2 + 3 / 9, 6.3)
    ax.axvline(2, color=RED, ls="--", lw=1.2)
    ax.text(2.25, -6.4, r"$x=2$", fontsize=10, color=RED)
    ax.set_title(r"$y=\dfrac{x+1}{x-2}$", fontsize=11)
    ax = axs[1]
    boxaxes(ax, (-4.4, 4.4), (-6, 7), xticks=range(-4, 5), yticks=[-6, -3, 0, 3, 6])
    g = lambda x: (x + 2) / (x + 1)
    curve(ax, g, -4.3, -1 - 1 / 7)
    curve(ax, g, -1 + 1 / 5, 4.3)
    openpt(ax, 2, 4 / 3)
    ax.axvline(-1, color=RED, ls="--", lw=1.2)
    ax.annotate(r"hole at $(2,\,\frac{4}{3})$", (2, 4 / 3), (0.9, 4.4), fontsize=10, arrowprops=dict(arrowstyle="->", color=GRAY))
    ax.text(-3.0, 5.6, r"$x=-1$", color=RED, fontsize=10)
    ax.set_title(r"$y=\dfrac{x^2-4}{x^2-x-2}$", fontsize=11)
    fig.tight_layout(w_pad=2)
    save(fig, "f13_va")


def f_ha():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.9))
    ax = axs[0]
    boxaxes(ax, (-6.4, 8.4), (-4, 10), xticks=[-6, -4, -2, 0, 2, 4, 6, 8], yticks=[-3, 0, 3, 6, 9])
    f = lambda x: 3 * x / (x - 1)
    curve(ax, f, -6.3, 1 - 3 / 7)
    curve(ax, f, 1 + 3 / 9, 8.3)
    ax.axhline(3, color=GREEN, ls="--", lw=1.2)
    ax.axvline(1, color=RED, ls="--", lw=1.2)
    ax.text(5.0, 1.6, r"$y=3$", color=GREEN, fontsize=10)
    ax.text(1.3, -3.3, r"$x=1$", color=RED, fontsize=10)
    ax.set_title(r"$y=\dfrac{3x}{x-1}$", fontsize=11)
    ax = axs[1]
    boxaxes(ax, (-6.4, 6.4), (-1.6, 1.6), xticks=[-6, -4, -2, 0, 2, 4, 6], yticks=[-1, 0, 1])
    curve(ax, lambda x: x / np.sqrt(x ** 2 + 1), -6.3, 6.3)
    ax.axhline(1, color=GREEN, ls="--", lw=1.2)
    ax.axhline(-1, color=GREEN, ls="--", lw=1.2)
    ax.text(2.8, 0.6, r"$y=1$", color=GREEN, fontsize=10)
    ax.text(-4.8, -0.75, r"$y=-1$", color=GREEN, fontsize=10)
    ax.set_title(r"$y=\dfrac{x}{\sqrt{x^2+1}}$", fontsize=11)
    fig.tight_layout(w_pad=2)
    save(fig, "f14_ha")


def f_growth():
    fig, ax = plt.subplots(figsize=(4.8, 3.2))
    boxaxes(ax, (0, 8.6), (-4, 42), xticks=[0, 2, 4, 6, 8], yticks=[0, 10, 20, 30, 40])
    curve(ax, lambda x: np.log(x), 0.3, 8.2, c=GRAY)
    curve(ax, lambda x: np.sqrt(x), 0, 8.2, c=GREEN)
    curve(ax, lambda x: x ** 2, 0, 6.4, c=ORANGE)
    curve(ax, lambda x: np.exp(x), 0, 3.73, c=RED)
    ax.text(7.2, -3.2, r"$\ln x$", color=GRAY, fontsize=11)
    ax.text(7.2, np.sqrt(8.2) + 1.6, r"$\sqrt{x}$", color=GREEN, fontsize=11)
    ax.text(5.2, 36, r"$x^2$", color=ORANGE, fontsize=11)
    ax.text(2.6, 36, r"$e^x$", color=RED, fontsize=11)
    save(fig, "f15_growth")


def f_sqrt_trick():
    fig, ax = plt.subplots(figsize=(5.0, 2.9))
    boxaxes(ax, (-12.5, 12.5), (-3.4, 3.4), xticks=[-12, -8, -4, 0, 4, 8, 12], yticks=[-3, -2, -1, 0, 1, 2, 3])
    f = lambda x: np.sqrt(4 * x ** 2 + 1) / (x + 3)
    curve(ax, f, -12.4, -3 - 0.7)
    curve(ax, f, -3 + 0.57, 12.4)
    ax.axhline(2, color=GREEN, ls="--", lw=1.1)
    ax.axhline(-2, color=GREEN, ls="--", lw=1.1)
    ax.axvline(-3, color=RED, ls="--", lw=1.1)
    ax.text(9.0, 2.25, r"$y=2$", color=GREEN, fontsize=10)
    ax.text(-12, -1.7, r"$y=-2$", color=GREEN, fontsize=10)
    ax.text(-6.6, 2.9, r"$x=-3$", color=RED, fontsize=10)
    ax.text(3.5, -1.25, r"$y=\dfrac{\sqrt{4x^2+1}}{x+3}$", color=BLUE, fontsize=11)
    save(fig, "f20_sqrt")


if __name__ == "__main__":
    f_secant(); f_three_cases(); graph_A(); f_dne(); graph_B(); f_onesided(); f_trap()
    f_cancel(); f_squeeze(); f_x2sin(); f_unitcircle(); f_sinx_over_x(); f_va(); f_ha()
    f_growth(); f_disc_types(); f_piecewise_k(); f_ivt(); graph_C(); f_sqrt_trick()
    print("done")
