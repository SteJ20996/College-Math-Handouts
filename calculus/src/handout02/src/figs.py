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

# G01 secants -> tangent for f(x)=x^2 at x=1
def g01():
    fig, ax = plt.subplots(figsize=(5.2, 3.6))
    f = lambda x: x**2
    axes(ax, (-0.6, 3.4), (-1.5, 10), xticks=[1, 2, 3], yticks=[1, 4, 9])
    curve(ax, f, -0.5, 3.15)
    cols = ["#9b59b6", ORANGE, GREEN]
    labs = {}
    for b, c in zip([3, 2, 1.5], cols):
        m = (f(b) - f(1)) / (b - 1)
        x = np.linspace(0.2, 3.2, 10)
        ax.plot(x, 1 + m * (x - 1), color=c, lw=1.3, ls="--", zorder=2)
        closedpt(ax, b, f(b), c)
    ax.text(3.22, 9.6, "slope 4", color=cols[0], fontsize=10, va="center")
    ax.text(3.22, 7.7, "slope 3", color=cols[1], fontsize=10, va="center")
    ax.text(3.22, 6.4, "slope 2.5", color=cols[2], fontsize=10, va="center")
    x = np.linspace(0.3, 3.2, 10)
    ax.plot(x, 2 * x - 1, color=RED, lw=1.8, zorder=2)
    ax.text(3.22, 5.1, "tangent: slope 2", color=RED, fontsize=10, va="center")
    closedpt(ax, 1, 1, "k")
    ax.annotate("(1, 1)", (1, 1), (1.12, -0.6), fontsize=10)
    ax.text(0.15, 7.0, r"$f(x)=x^2$", color=BLUE, fontsize=12, bbox=dict(fc="white", ec="none", pad=1))
    save(fig, "g01_secants")

# G02 difference quotient picture
def g02():
    fig, ax = plt.subplots(figsize=(5.0, 3.5))
    f = lambda x: 0.12 * x**3 - 0.9 * x**2 + 2.4 * x + 0.6
    axes(ax, (-0.3, 6.0), (-0.3, 8.2), grid=False, ticklabels=False)
    curve(ax, lambda x: 0.6 + 0.8 * x + 0.18 * x**2, 0.0, 5.3)
    g = lambda x: 0.6 + 0.8 * x + 0.18 * x**2
    a, b = 1.5, 4.0
    closedpt(ax, a, g(a), "k"); closedpt(ax, b, g(b), "k")
    x = np.linspace(0.7, 4.6, 10)
    m = (g(b) - g(a)) / (b - a)
    ax.plot(x, g(a) + m * (x - a), color=ORANGE, lw=1.5, ls="--")
    ax.text(2.15, g(a) + m * (2.15 - a) + 0.3, "secant", color=ORANGE, fontsize=10, ha="right", va="bottom")
    ax.plot([a, b], [g(a), g(a)], color=GRAY, lw=1.2)
    ax.plot([b, b], [g(a), g(b)], color=GRAY, lw=1.2)
    ax.text((a + b) / 2, g(a) - 0.12, r"run $= h$", ha="center", va="top", fontsize=11)
    ax.text(b + 0.08, (g(a) + g(b)) / 2, "rise $=$\n" + r"$f(a+h)-f(a)$", va="center", fontsize=10)
    ax.plot([a, a], [0, g(a)], color=GRAY, ls=":", lw=1)
    ax.plot([b, b], [0, g(a)], color=GRAY, ls=":", lw=1)
    ax.text(a, -0.1, r"$a$", ha="center", va="top", fontsize=12)
    ax.text(b, -0.1, r"$a+h$", ha="center", va="top", fontsize=12)
    ax.text(a - 0.15, g(a) + 0.15, r"$(a,\,f(a))$", ha="right", fontsize=10)
    ax.text(b - 0.12, g(b) + 0.12, r"$(a+h,\,f(a+h))$", ha="right", fontsize=10)
    ax.text(4.6, 7.6, r"$y=f(x)$", color=BLUE, fontsize=12)
    save(fig, "g02_diffquot")

# G03 zooming in: local linearity
def g03():
    fig, axs = plt.subplots(1, 3, figsize=(6.8, 2.4))
    f = lambda x: x**2
    for ax, w, t in zip(axs, [1.0, 0.2, 0.02], ["window width 2", "window width 0.4", "window width 0.04"]):
        x = np.linspace(1 - w, 1 + w, 400)
        ax.plot(x, f(x), color=BLUE, lw=2.4, label=r"$y=x^2$")
        ax.plot(x, 2 * x - 1, color=RED, lw=1.3, ls="--", label=r"$y=2x-1$")
        ax.plot([1], [1], "ko", ms=4)
        ax.set_xlim(1 - w, 1 + w); ax.set_ylim(1 - 2 * w, 1 + 2 * w)
        ax.set_xticks([1 - w, 1, 1 + w]); ax.set_yticks([])
        ax.set_xticklabels([f"{1-w:g}", "1", f"{1+w:g}"], fontsize=9)
        ax.set_title(t, fontsize=10)
    axs[0].legend(fontsize=9, loc="upper left", frameon=False)
    fig.tight_layout(w_pad=1.0)
    save(fig, "g03_zoom")

# G04 estimate derivative from graph
def g04():
    fig, ax = plt.subplots(figsize=(5.0, 3.6))
    f = lambda x: (x - 1)**2 / 4 + 1
    axes(ax, (-1.4, 6.4), (-0.6, 6.4), xticks=range(-1, 7), yticks=range(1, 7))
    curve(ax, f, -1.3, 5.6)
    x = np.linspace(1.2, 6.2, 10)
    ax.plot(x, x - 1, color=RED, lw=1.5, ls="--")
    closedpt(ax, 3, 2, "k"); closedpt(ax, 5, 4, RED)
    ax.annotate("(3, 2)", (3, 2), (3.2, 1.3), fontsize=10)
    ax.annotate("(5, 4)", (5, 4), (5.2, 3.3), fontsize=10, color=RED)
    ax.annotate("tangent at $x=3$", (5.7, 4.7), (3.3, 5.7), color=RED, fontsize=10, ha="center", va="center", arrowprops=dict(arrowstyle="->", color=RED, lw=0.9))
    ax.text(-1.35, 4.2, r"$y=f(x)$", color=BLUE, fontsize=12)
    save(fig, "g04_estimate")

# G05 f and f'
def g05():
    fig, axs = plt.subplots(2, 1, figsize=(5.0, 5.4), sharex=False)
    f = lambda x: x**3 - 3 * x
    fp = lambda x: 3 * x**2 - 3
    ax = axs[0]
    axes(ax, (-2.4, 2.4), (-3.2, 3.2), xticks=[-2, -1, 1, 2], yticks=[-2, 2])
    curve(ax, f, -2.15, 2.15)
    for a in [-1, 1]:
        ax.plot([a - 0.5, a + 0.5], [f(a)] * 2, color=RED, lw=1.5)
    for a in [-1.8, 0, 1.8]:
        ax.plot([a - 0.25, a + 0.25], [f(a) - 0.25 * fp(a), f(a) + 0.25 * fp(a)], color=RED, lw=1.5)
    ax.set_title(r"$y=f(x)=x^3-3x$", color=BLUE, fontsize=11, pad=14)
    ax.text(-1.05, 2.35, "slope 0", fontsize=9, ha="center", color=RED)
    ax.text(1.05, -2.55, "slope 0", fontsize=9, ha="center", va="top", color=RED)
    ax.text(-1.72, -2.7, "rising", fontsize=9, color=GRAY, ha="left")
    ax.text(0.25, 0.9, "falling", fontsize=9, color=GRAY)
    ax.text(1.55, 2.5, "rising", fontsize=9, color=GRAY, ha="right")
    ax = axs[1]
    axes(ax, (-2.4, 2.4), (-4.2, 6.5), xticks=[-2, -1, 1, 2], yticks=[3, 6], ylabel="y")
    curve(ax, fp, -2.15, 2.15, c=GREEN)
    closedpt(ax, -1, 0, GREEN); closedpt(ax, 1, 0, GREEN)
    ax.set_title(r"$y=f'(x)=3x^2-3$", color=GREEN, fontsize=11, pad=14)
    ax.text(-2.1, 1.2, "$f'>0$", fontsize=10, color=GREEN)
    ax.text(-0.35, -2.2, "$f'<0$", fontsize=10, color=GREEN)
    ax.text(1.55, 1.2, "$f'>0$", fontsize=10, color=GREEN)
    for ax_ in axs:
        for a in [-1, 1]:
            ax_.axvline(a, color=GRAY, ls=":", lw=1)
    fig.tight_layout(h_pad=1.2)
    save(fig, "g05_f_fprime")

# G06 matching
def g06():
    fig, axs = plt.subplots(2, 3, figsize=(6.6, 4.4))
    fs = [(lambda x: (x - 1)**2 - 1, "Graph A"), (lambda x: -x + 2, "Graph B"), (lambda x: x**3 / 2 + 0.5, "Graph C")]
    ds = [(lambda x: 1.5 * x**2, "Graph I"), (lambda x: 2 * (x - 1), "Graph II"), (lambda x: -1 + 0 * x, "Graph III")]
    for ax, (g, t) in zip(axs[0], fs):
        axes(ax, (-2.2, 2.2), (-2.4, 3.4), xticks=[-1, 1], yticks=[-1, 1, 2, 3], ylabel="")
        curve(ax, g, -2.1, 2.1)
        ax.set_title(t, fontsize=11, pad=8)
    for ax, (g, t) in zip(axs[1], ds):
        axes(ax, (-2.2, 2.2), (-2.4, 3.4), xticks=[-1, 1], yticks=[-1, 1, 2, 3], ylabel="")
        curve(ax, g, -2.1, 2.1, c=GREEN)
        ax.set_title(t, fontsize=11, pad=8)
    for row in axs:
        for ax in row:
            for lab in ax.get_xticklabels() + ax.get_yticklabels():
                lab.set_fontsize(8)
    fig.tight_layout(h_pad=1.6, w_pad=1.2)
    save(fig, "g06_match")

# G07 four ways to fail
def g07():
    fig, axs = plt.subplots(1, 4, figsize=(7.0, 2.3))
    ax = axs[0]
    axes(ax, (-1.6, 1.6), (-0.4, 1.7), grid=False, ticklabels=False, ylabel="")
    curve(ax, np.abs, -1.5, 1.5)
    ax.set_title("(a) Corner", fontsize=10, pad=12); ax.text(0.3, 1.3, r"$y=|x|$", fontsize=10, color=BLUE)
    ax = axs[1]
    axes(ax, (-1.6, 1.6), (-0.4, 1.7), grid=False, ticklabels=False, ylabel="")
    curve(ax, lambda x: np.abs(x)**(2 / 3), -1.5, 1.5, n=2001)
    ax.set_title("(b) Cusp", fontsize=10, pad=12); ax.text(0.25, 1.4, r"$y=\sqrt[3]{x^2}$", fontsize=10, color=BLUE)
    ax = axs[2]
    axes(ax, (-1.6, 1.6), (-1.4, 1.4), grid=False, ticklabels=False, ylabel="")
    curve(ax, lambda x: np.sign(x) * np.abs(x)**(1 / 3), -1.5, 1.5, n=2001)
    ax.plot([0, 0], [-1.2, 1.2], color=RED, ls="--", lw=1)
    ax.set_title("(c) Vertical tangent", fontsize=10, pad=12); ax.text(0.2, -1.0, r"$y=\sqrt[3]{x}$", fontsize=10, color=BLUE)
    ax = axs[3]
    axes(ax, (-1.6, 1.6), (-0.4, 1.7), grid=False, ticklabels=False, ylabel="")
    curve(ax, lambda x: 0.3 * x + 0.5, -1.5, 0); openpt(ax, 0, 0.5)
    curve(ax, lambda x: 0.3 * x + 1.2, 0, 1.5); closedpt(ax, 0, 1.2)
    ax.set_title("(d) Discontinuity", fontsize=10, pad=12)
    fig.tight_layout(w_pad=0.8)
    save(fig, "g07_nondiff")

# G08 graph for differentiability questions
def g08(name="g08_graphD"):
    fig, ax = plt.subplots(figsize=(5.4, 3.8))
    axes(ax, (-4.4, 5.4), (-0.6, 4.4), xticks=[-4, -3, -2, -1, 1, 2, 3, 4, 5], yticks=[1, 2, 3, 4])
    curve(ax, lambda x: x + 5, -4, -2); closedpt(ax, -4, 1)
    curve(ax, lambda x: -x + 1, -2, 0); openpt(ax, 0, 1); closedpt(ax, 0, 2)
    curve(ax, lambda x: 3 - np.sqrt(2 * np.abs(x - 2)), 0, 4, n=4001); closedpt(ax, 4, 1)
    curve(ax, lambda x: 3 - (x - 4), 4, 5); openpt(ax, 4, 3); closedpt(ax, 5, 2)
    ax.text(-4.2, 3.9, r"$y=f(x)$", color=BLUE, fontsize=12)
    save(fig, name)

# G09 slopes of sin are cos
def g09():
    fig, axs = plt.subplots(2, 1, figsize=(5.6, 4.4))
    xs = [0, np.pi / 2, np.pi, 3 * np.pi / 2, 2 * np.pi]
    ax = axs[0]
    axes(ax, (-0.3, 6.9), (-1.6, 1.6), xticks=xs, yticks=[-1, 1])
    ax.set_xticklabels(["0", r"$\dfrac{\pi}{2}$", r"$\pi$", r"$\dfrac{3\pi}{2}$", r"$2\pi$"])
    curve(ax, np.sin, 0, 6.6)
    for a in xs:
        ax.plot([a - 0.45, a + 0.45], [np.sin(a) - 0.45 * np.cos(a), np.sin(a) + 0.45 * np.cos(a)], color=RED, lw=1.5)
    for a, s_, dx, dy in zip(xs, ["1", "0", "$-1$", "0", "1"], [0.55, 0, 0.5, 0, -0.55], [0.25, 0.18, 0.25, -0.5, 0.25]):
        ax.text(a + dx, np.sin(a) + dy, f"slope {s_}", fontsize=8.5, ha="center", color=RED, va="bottom")
    ax.text(5.6, 1.05, r"$y=\sin x$", color=BLUE, fontsize=11)
    ax = axs[1]
    axes(ax, (-0.3, 6.9), (-1.6, 1.6), xticks=xs, yticks=[-1, 1])
    ax.set_xticklabels(["0", r"$\dfrac{\pi}{2}$", r"$\pi$", r"$\dfrac{3\pi}{2}$", r"$2\pi$"])
    curve(ax, np.cos, 0, 6.6, c=GREEN)
    for a, v in zip(xs, [1, 0, -1, 0, 1]):
        closedpt(ax, a, v, RED)
    ax.text(3.4, -1.45, r"slopes of $\sin x$ lie on $y=\cos x$", color=GREEN, fontsize=10, ha="center")
    fig.tight_layout(h_pad=1.2)
    save(fig, "g09_sin_slopes")

# G10 e^x and ln x
def g10():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 3.0))
    ax = axs[0]
    axes(ax, (-2.2, 2.0), (-0.6, 6.2), xticks=[-2, -1, 1], yticks=[1, 2, 3, 4, 5])
    curve(ax, np.exp, -2.1, 1.8)
    for a in [0, 1]:
        x = np.linspace(a - 0.9, a + 0.6, 5)
        ax.plot(x, np.exp(a) + np.exp(a) * (x - a), color=RED, lw=1.4, ls="--")
        closedpt(ax, a, np.exp(a), "k")
    ax.text(-1.0, 1.25, "slope 1", fontsize=9, color=RED)
    ax.text(1.12, 2.35, r"slope $e$", fontsize=9, color=RED)
    ax.text(-2.0, 4.6, r"$y=e^x$", color=BLUE, fontsize=12)
    ax.set_title("slope = height", fontsize=10, pad=16)
    ax = axs[1]
    axes(ax, (-0.2, 4.4), (-2.4, 2.0), xticks=[1, 2, 3, 4], yticks=[-2, -1, 1])
    curve(ax, np.log, 0.1, 4.3)
    for a in [0.5, 1, 2]:
        x = np.linspace(a - 0.45, a + 0.6, 5)
        ax.plot(x, np.log(a) + (x - a) / a, color=RED, lw=1.4, ls="--")
        closedpt(ax, a, np.log(a), "k")
    ax.text(0.75, -1.25, "slope 2", fontsize=9, color=RED)
    ax.text(1.3, -0.65, "slope 1", fontsize=9, color=RED)
    ax.text(2.1, 0.35, r"slope $\dfrac{1}{2}$", fontsize=9, color=RED)
    ax.text(2.9, 1.5, r"$y=\ln x$", color=BLUE, fontsize=12)
    ax.set_title(r"slope $=\dfrac{1}{x}$", fontsize=10, pad=12)
    fig.tight_layout(w_pad=1.5)
    save(fig, "g10_exp_ln")

# G11 product rule rectangle
def g11():
    fig, ax = plt.subplots(figsize=(4.6, 3.2))
    W, H, dw, dh = 3.0, 2.0, 0.7, 0.5
    ax.add_patch(Rectangle((0, 0), W, H, fc="#eef4fb", ec=BLUE, lw=1.5))
    ax.add_patch(Rectangle((W, 0), dw, H, fc="#fde9d9", ec=ORANGE, lw=1.2))
    ax.add_patch(Rectangle((0, H), W, dh, fc="#e3f4e8", ec=GREEN, lw=1.2))
    ax.add_patch(Rectangle((W, H), dw, dh, fc="#eeeeee", ec=GRAY, lw=1.0))
    ax.text(W / 2, H / 2, r"$f\,g$", ha="center", va="center", fontsize=14)
    ax.text(W + dw / 2, H / 2, r"$g\,\Delta f$", ha="center", va="center", fontsize=11, rotation=90)
    ax.text(W / 2, H + dh / 2, r"$f\,\Delta g$", ha="center", va="center", fontsize=11)
    ax.text(W + dw / 2, H + dh / 2, r"$\Delta f\,\Delta g$", ha="center", va="center", fontsize=7.5)
    ax.annotate("", (0, -0.25), (W, -0.25), arrowprops=dict(arrowstyle="<->", lw=1))
    ax.text(W / 2, -0.32, r"$f(x)$", ha="center", va="top", fontsize=11)
    ax.annotate("", (W, -0.25), (W + dw, -0.25), arrowprops=dict(arrowstyle="<->", lw=1))
    ax.text(W + dw / 2, -0.32, r"$\Delta f$", ha="center", va="top", fontsize=11)
    ax.annotate("", (-0.25, 0), (-0.25, H), arrowprops=dict(arrowstyle="<->", lw=1))
    ax.text(-0.32, H / 2, r"$g(x)$", ha="right", va="center", fontsize=11)
    ax.annotate("", (-0.25, H), (-0.25, H + dh), arrowprops=dict(arrowstyle="<->", lw=1))
    ax.text(-0.32, H + dh / 2, r"$\Delta g$", ha="right", va="center", fontsize=11)
    ax.set_xlim(-1.1, W + dw + 0.2); ax.set_ylim(-0.8, H + dh + 0.2)
    ax.set_aspect("equal"); ax.axis("off")
    save(fig, "g11_product")

# G12 review graph: piecewise linear
def g12():
    fig, ax = plt.subplots(figsize=(5.2, 3.4))
    axes(ax, (-3.4, 4.4), (-1.6, 3.6), xticks=[-3, -2, -1, 1, 2, 3, 4], yticks=[-1, 1, 2, 3])
    pts = [(-3, -1), (-1, 3), (1, 3), (3, -1), (4, 1)]
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=BLUE, lw=2.2, zorder=3)
    closedpt(ax, -3, -1); closedpt(ax, 4, 1)
    ax.text(-3.2, 2.9, r"$y=f(x)$", color=BLUE, fontsize=12)
    save(fig, "g12_graphE")

# G13 tangent line example f(x)=x^2-4x+5? tangent and normal
def g13():
    fig, ax = plt.subplots(figsize=(4.8, 3.4))
    f = lambda x: np.sqrt(x)
    axes(ax, (-0.6, 9.6), (-0.6, 4.4), xticks=[1, 4, 9], yticks=[1, 2, 3, 4])
    curve(ax, f, 0, 9.4, n=2000)
    x = np.linspace(-0.5, 9.4, 10)
    ax.plot(x, x / 4 + 1, color=RED, lw=1.5, ls="--")
    closedpt(ax, 4, 2, "k")
    ax.annotate("(4, 2)", (4, 2), (4.2, 1.35), fontsize=10)
    ax.text(9.3, 3.62, r"$y=\dfrac{1}{4}x+1$", color=RED, fontsize=11, ha="right", va="bottom")
    ax.text(6.2, 2.15, r"$y=\sqrt{x}$", color=BLUE, fontsize=11)
    save(fig, "g13_tangent_sqrt")

def g14():
    fig, ax = plt.subplots(figsize=(5.2, 3.4))
    axes(ax, (-3.4, 4.4), (-2.6, 2.6), xticks=[-3, -2, -1, 1, 2, 3, 4], yticks=[-2, -1, 1, 2])
    pts = [(-3, 2), (-1, -2), (2, 1), (4, 1)]
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=BLUE, lw=2.2, zorder=3)
    closedpt(ax, -3, 2); closedpt(ax, 4, 1)
    ax.text(2.2, 1.8, r"$y=f(x)$", color=BLUE, fontsize=12)
    save(fig, "g14_graphF")

for g in [g14, g01, g02, g03, g04, g05, g06, g07, g08, g09, g10, g11, g12, g13]:
    g()
print("done")
