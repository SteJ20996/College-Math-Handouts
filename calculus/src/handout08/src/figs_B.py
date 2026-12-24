"""Figures for Lessons 3 and 4 (writer B): accumulation in context and area between curves (dx)."""
import sys
import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

FS = 11


def lab(ax, x, y, s, c="k", fs=FS, ha="left", va="center", box=False):
    kw = dict(fontsize=fs, color=c, ha=ha, va=va, zorder=8)
    if box:
        kw["bbox"] = dict(fc="white", ec="none", pad=0.8, alpha=0.9)
    ax.text(x, y, s, **kw)


# ---------------- Lesson 3 ----------------
def p03_tank():
    r = lambda t: 6 + 2 * t
    fig, ax = plt.subplots(figsize=(3.0, 2.5))
    axes(ax, (-0.3, 5.6), (-1, 17.5), xticks=range(0, 6), yticks=range(0, 17, 4), xlabel="t", ylabel="")
    shade(ax, r, 0, 3)
    curve(ax, r, 0, 5)
    ax.plot([3, 3], [0, r(3)], color=BLUE, lw=1.0, ls="--")
    lab(ax, 1.5, 4.5, "27 gallons\nflowed in", ha="center", fs=10, box=True)
    lab(ax, 3.2, 14.6, r"$r(t)=6+2t$", c=BLUE, ha="left", fs=FS, box=True)
    ax.text(0.15, 17.6, "gallons per hour", fontsize=9.5, ha="left", va="bottom")
    save(fig, "p03_tank")


def p03_inout():
    fig, ax = plt.subplots(figsize=(3.1, 2.6))
    axes(ax, (-0.3, 8.8), (-1.5, 36), xticks=range(0, 9), yticks=range(0, 33, 8), xlabel="t", ylabel="")
    xs = np.linspace(0, 8, 400)
    ax.fill_between(xs, 20, 4 * xs, where=xs <= 5, color=LIGHTGREEN, alpha=0.8, lw=0, zorder=1, interpolate=True)
    ax.fill_between(xs, 20, 4 * xs, where=xs >= 5, color=LIGHTRED, alpha=0.8, lw=0, zorder=1, interpolate=True)
    curve(ax, lambda t: 20 + 0 * t, 0, 8, c=BLUE)
    curve(ax, lambda t: 4 * t, 0, 8, c=RED)
    closedpt(ax, 5, 20, c="k")
    ax.plot([5, 5], [0, 20], color="k", lw=0.9, ls="--")
    lab(ax, 0.3, 24, r"in: $20$", c=BLUE, fs=10.5)
    lab(ax, 7.0, 33.0, r"out: $4t$", c=RED, fs=10.5, ha="center")
    lab(ax, 2.0, 13.5, "gain", c=GREEN, fs=10, ha="center", box=True)
    lab(ax, 6.6, 22.6, "loss", c=RED, fs=10, ha="center", box=True)
    ax.text(0.15, 36.2, "liters per minute", fontsize=9.5, ha="left", va="bottom")
    save(fig, "p03_inout")


T35 = [0, 2, 5, 7, 8]
R35 = [30, 42, 50, 46, 40]


def p03_trap():
    f = lambda t: np.interp(t, T35, R35)
    fig, ax = plt.subplots(figsize=(3.1, 2.5))
    axes(ax, (-0.3, 8.9), (-3, 60), xticks=T35, yticks=range(0, 61, 10), xlabel="t", ylabel="")
    trapezoids(ax, f, T35)
    for t, v in zip(T35, R35):
        closedpt(ax, t, v, c=BLUE)
    ax.text(0.15, 60.5, "gallons per hour", fontsize=9.5, ha="left", va="bottom")
    save(fig, "p03_trap")


def p03_snow():
    f = lambda t: 6 * t * np.exp(-t / 2)
    fig, ax = plt.subplots(figsize=(3.1, 2.5))
    axes(ax, (-0.3, 6.7), (-0.4, 5.6), xticks=range(0, 7), yticks=range(0, 6), xlabel="t", ylabel="")
    curve(ax, f, 0, 6, c=BLUE)
    curve(ax, lambda t: 2 + 0 * t, 0, 6, c=RED)
    for t0 in (0.40896, 5.66630):
        closedpt(ax, t0, 2, c="k")
    lab(ax, 2.2, 4.95, r"$f(t)$", c=BLUE, ha="center", box=True)
    lab(ax, 3.6, 1.55, r"$p(t)=2$", c=RED, ha="center", box=True)
    lab(ax, 5.66, 2.55, r"$5.666$", fs=9.5, ha="center", box=True)
    lab(ax, 0.62, 1.45, r"$0.409$", fs=9.5, ha="left", box=True)
    ax.text(0.15, 5.65, "cubic feet per hour", fontsize=9.5, ha="left", va="bottom")
    save(fig, "p03_snow")


# ---------------- Lesson 4 ----------------
def p04_strip():
    f = lambda x: 3.2 + 0.6 * np.sin(1.2 * x) + 0.08 * x
    g = lambda x: 0.6 + 0.125 * (x - 2) ** 2
    a, b, x0 = 0.6, 4.4, 2.2
    fig, ax = plt.subplots(figsize=(3.6, 2.9))
    axes(ax, (-0.2, 5.3), (-0.2, 5.0), xticks=[a, x0, b], yticks=[], xlabel="x", ylabel="y")
    ax.set_xticklabels(["$a$", "$x$", "$b$"], fontsize=12)
    between(ax, f, g, a, b)
    curve(ax, f, 0.2, 4.9, c=BLUE)
    curve(ax, g, 0.2, 4.9, c=RED)
    for xe in (a, b):
        ax.plot([xe, xe], [0, f(xe)], color=GRAY, lw=0.9, ls="--", zorder=2)
    strip_x(ax, x0, f, g, 0.16)
    bracket(ax, (x0 + 0.35, g(x0)), (x0 + 0.35, f(x0)), r"$f(x)-g(x)$", side=-1, off=0.95, fs=10)
    lab(ax, x0, f(x0) + 0.62, r"width $\mathrm{d}x$", ha="center", fs=10, box=True)
    lab(ax, 4.0, 4.45, r"top: $y=f(x)$", c=BLUE, ha="center", fs=10, box=True)
    lab(ax, 4.6, 0.55, r"bottom: $y=g(x)$", c=RED, ha="center", fs=10, box=True)
    save(fig, "p04_strip")


def region_fig(name, top, bot, a, b, x0, w, lims, xt, yt, labels, pts, size=(2.8, 2.6), xr=None,
               ptlabels=(), extra=None, xticklabels=None):
    fig, ax = plt.subplots(figsize=size)
    axes(ax, lims[0], lims[1], xticks=xt, yticks=yt)
    if xticklabels:
        ax.set_xticklabels(xticklabels, fontsize=10)
    between(ax, top, bot, a, b)
    xr = xr or (lims[0][0], lims[0][1])
    curve(ax, top, xr[0], xr[1], c=BLUE)
    curve(ax, bot, xr[0], xr[1], c=RED)
    strip_x(ax, x0, top, bot, w)
    for (x, y) in pts:
        closedpt(ax, x, y, c="k")
    for (x, y, s, c, ha) in labels:
        lab(ax, x, y, s, c=c, ha=ha, box=True, fs=10.5)
    for (x, y, s, ha) in ptlabels:
        lab(ax, x, y, s, ha=ha, fs=9.5, box=True)
    if extra:
        extra(ax)
    save(fig, name)


def p04_ex1():
    region_fig("p04_ex1", lambda x: x, lambda x: x ** 2, 0, 1, 0.55, 0.05,
               ((-0.25, 1.35), (-0.15, 1.4)), [0.5, 1], [0.5, 1],
               [(0.62, 1.22, r"$y=x$", BLUE, "left"), (1.08, 0.72, r"$y=x^2$", RED, "left")],
               [(0, 0), (1, 1)], xr=(-0.1, 1.2), ptlabels=[(1.06, 0.95, r"$(1,\,1)$", "left")])


def p04_ex2():
    region_fig("p04_ex2", lambda x: 4 - x ** 2, lambda x: x + 2, -2, 1, 0.45, 0.15,
               ((-3.0, 2.3), (-1.5, 5.0)), [-1, 1, 2], [],
               [(0.35, 4.3, r"$y=4-x^2$", BLUE, "left"), (-2.95, 1.55, r"$y=x+2$", RED, "left")],
               [(-2, 0), (1, 3)], xr=(-2.7, 2.15),
               ptlabels=[(-2.15, 0.55, r"$(-2,\,0)$", "right"), (1.15, 3.35, r"$(1,\,3)$", "left")])


def p04_ex3():
    region_fig("p04_ex3", lambda x: 2 * x - 1, lambda x: x ** 2 - 4, -1, 3, 1.5, 0.18,
               ((-2.4, 3.9), (-5.3, 6.3)), [-1, 1, 2, 3], [2, 4],
               [(2.0, 5.6, r"$y=2x-1$", BLUE, "right"), (-2.35, 3.1, r"$y=x^2-4$", RED, "left")],
               [(-1, -3), (3, 5)], xr=(-2.3, 3.4),
               ptlabels=[(-0.09, -4.72, r"$(-1,\,{-3})$", "right"), (3.1, 4.4, r"$(3,\,5)$", "left")])


def p04_ex4():
    region_fig("p04_ex4", lambda x: np.sqrt(np.maximum(x, 0)), lambda x: x / 2, 0, 4, 1.5, 0.14,
               ((-0.4, 5.4), (-0.3, 2.9)), [1, 2, 3, 4, 5], [1, 2],
               [(0.5, 1.55, r"$y=\sqrt{x}$", BLUE, "left"), (4.4, 1.65, r"$y=\frac{x}{2}$", RED, "left")],
               [(0, 0), (4, 2)], xr=(0, 5.1), ptlabels=[(3.85, 2.42, r"$(4,\,2)$", "center")])


def p04_ex5():
    fig, axs = plt.subplots(1, 2, figsize=(5.6, 2.6), gridspec_kw=dict(wspace=0.35))
    ax = axs[0]
    q = np.pi / 4
    axes(ax, (-0.15, 1.75), (-0.15, 1.35), xticks=[q, np.pi / 2], yticks=[0.5, 1])
    ax.set_xticklabels([r"$\dfrac{\pi}{4}$", r"$\dfrac{\pi}{2}$"], fontsize=10.5)
    between(ax, np.cos, np.sin, 0, q)
    curve(ax, np.cos, 0, 1.6, c=BLUE)
    curve(ax, np.sin, 0, 1.7, c=RED)
    strip_x(ax, 0.4, np.cos, np.sin, 0.05)
    closedpt(ax, q, np.sqrt(2) / 2, c="k")
    lab(ax, 0.05, 1.17, r"$y=\cos x$", c=BLUE, box=True, fs=10.5)
    lab(ax, 1.05, 1.13, r"$y=\sin x$", c=RED, box=True, fs=10.5)
    ax.set_title("(a)", fontsize=11, pad=4)
    ax = axs[1]
    axes(ax, (-0.6, 2.6), (-0.4, 8.2), xticks=[1, 2], yticks=[4, 7])
    between(ax, np.exp, lambda x: 1 + 0 * x, 0, 2)
    curve(ax, np.exp, -0.5, 2.08, c=BLUE)
    curve(ax, lambda x: 1 + 0 * x, -0.5, 2.5, c=RED)
    ax.plot([2, 2], [0, 8], color=GREEN, lw=1.8, zorder=3)
    strip_x(ax, 1.3, np.exp, lambda x: 1 + 0 * x, 0.09)
    closedpt(ax, 0, 1, c="k"); closedpt(ax, 2, np.e ** 2, c="k"); closedpt(ax, 2, 1, c="k")
    lab(ax, 0.75, 5.4, r"$y=e^x$", c=BLUE, box=True, fs=10.5, ha="center")
    lab(ax, -0.55, 1.75, r"$y=1$", c=RED, box=True, fs=10.5)
    lab(ax, 2.12, 4.0, r"$x=2$", c=GREEN, box=True, fs=10.5)
    ax.set_title("(b)", fontsize=11, pad=4)
    save(fig, "p04_ex5")


A46 = 0.8241323123025225


def p04_ex6():
    def extra(ax):
        ax.set_xticks([-A46, A46])
        ax.set_xticklabels(["$A$", "$B$"], fontsize=11)
        for xe in (-A46, A46):
            ax.plot([xe, xe], [0, A46 ** 2], color=GRAY, lw=0.9, ls="--", zorder=2)
    region_fig("p04_ex6", np.cos, lambda x: x ** 2, -A46, A46, 0.3, 0.06,
               ((-1.6, 1.75), (-0.3, 1.75)), [-1, 1], [],
               [(-1.55, 1.5, r"$y=x^2$", RED, "left"), (1.0, 0.18, r"$y=\cos x$", BLUE, "left")],
               [(-A46, A46 ** 2), (A46, A46 ** 2)], xr=(-1.3, 1.3), extra=extra)


if __name__ == "__main__":
    for fn in (p03_tank, p03_inout, p03_trap, p03_snow, p04_strip, p04_ex1, p04_ex2, p04_ex3, p04_ex4,
               p04_ex5, p04_ex6):
        fn()
    print("ok")
