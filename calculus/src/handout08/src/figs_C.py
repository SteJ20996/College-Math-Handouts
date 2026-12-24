import sys
import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

# Writer C: figures for Lesson 5 (areas with respect to y) and Lesson 6 (curves that cross more than twice).


def lab(ax, x, y, s, c="k", fs=10, ha="left", va="center", box=False):
    kw = dict(fontsize=fs, color=c, ha=ha, va=va, zorder=8)
    if box:
        kw["bbox"] = dict(fc="white", ec="none", pad=0.8, alpha=0.9)
    ax.text(x, y, s, **kw)


def ycurve(ax, g, c0, d0, c=BLUE, lw=2.2, n=600, **kw):
    """Plot the curve x = g(y) for c0 <= y <= d0."""
    ys = np.linspace(c0, d0, n)
    ax.plot(g(ys), ys, color=c, lw=lw, zorder=3, **kw)


# ---------------- Lesson 5 ----------------

def p05_sideways():
    R = lambda y: 4 - y ** 2
    L = lambda y: 0 * y
    fig, ax = plt.subplots(figsize=(2.8, 2.7))
    axes(ax, (-0.7, 5.0), (-2.7, 2.9), xticks=[1, 2, 3, 4], yticks=[-1, 1])
    betweeny(ax, R, L, -2, 2)
    ycurve(ax, R, -2.45, 2.45, c=BLUE)
    y0 = 0.9
    strip_y(ax, y0, R, L, 0.16)
    bracket(ax, (0, y0 - 0.4), (R(y0), y0 - 0.4), r"$4-y^2$", side=-1, off=0.3, fs=10)
    closedpt(ax, 0, 2, c="k"); closedpt(ax, 0, -2, c="k")
    lab(ax, 0.15, 2.3, "(0, 2)", fs=10)
    lab(ax, 0.15, -2.3, "(0, $-2$)", fs=10)
    lab(ax, 2.2, -1.75, r"$x=4-y^2$", c=BLUE, box=True)
    lab(ax, 2.0, 1.75, r"thickness $dy$", fs=9.5, ha="left")
    ax.annotate("", xy=(R(y0) - 0.25, y0 + 0.1), xytext=(2.6, 1.55),
                arrowprops=dict(arrowstyle="->", color=GRAY, lw=0.9), zorder=7)
    save(fig, "p05_sideways")


def p05_leftaxis():
    G = lambda y: y ** 2 - 2 * y
    Z = lambda y: 0 * y
    fig, ax = plt.subplots(figsize=(2.7, 2.7))
    axes(ax, (-2.2, 1.6), (-0.8, 2.9), xticks=[-1, 1], yticks=[1])
    betweeny(ax, Z, G, 0, 2)
    ycurve(ax, G, -0.55, 2.55, c=RED)
    y0 = 1.35
    strip_y(ax, y0, Z, G, 0.12)
    yb = 1.62
    ax.annotate("", xy=(0, yb), xytext=(G(y0), yb),
                arrowprops=dict(arrowstyle="<->", color="k", lw=1.2, shrinkA=0, shrinkB=0), zorder=7)
    lab(ax, G(y0) - 0.08, yb + 0.22, r"$0-(y^2-2y)$", fs=9.5, ha="right", box=True)
    closedpt(ax, 0, 0, c="k"); closedpt(ax, 0, 2, c="k")
    lab(ax, 0.12, 2.2, "(0, 2)", fs=10)
    lab(ax, -2.15, 0.35, r"$x=y^2-2y$", c=RED, box=True, fs=10)
    lab(ax, 0.2, 1.15, "right: $x=0$", fs=9.5)
    save(fig, "p05_leftaxis")


def p05_parline():
    R = lambda y: y + 2
    L = lambda y: y ** 2
    fig, ax = plt.subplots(figsize=(2.9, 2.8))
    axes(ax, (-0.5, 5.4), (-1.9, 2.9), xticks=[1, 2, 3, 4], yticks=[-1, 1, 2])
    betweeny(ax, R, L, -1, 2)
    ycurve(ax, L, -1.7, 2.3, c=RED)
    ycurve(ax, R, -1.7, 2.6, c=BLUE)
    y0 = 0.6
    strip_y(ax, y0, R, L, 0.13)
    bracket(ax, (L(y0), y0 + 0.4), (R(y0), y0 + 0.4), r"$(y+2)-y^2$", side=1, off=0.3, fs=9.5)
    closedpt(ax, 1, -1, c="k"); closedpt(ax, 4, 2, c="k")
    lab(ax, 1.3, -0.78, "(1, $-1$)", fs=10, ha="left")
    lab(ax, 3.85, 2.45, "(4, 2)", fs=10, ha="right")
    lab(ax, 4.6, 2.35, r"$x=y+2$", c=BLUE, ha="left", va="bottom", fs=10)
    lab(ax, 4.7, 1.3, r"$x=y^2$", c=RED, fs=10)
    save(fig, "p05_parline")


def p05_parline_dx():
    top = lambda x: np.sqrt(np.maximum(x, 0))
    bot1 = lambda x: -np.sqrt(np.maximum(x, 0))
    bot2 = lambda x: x - 2
    fig, ax = plt.subplots(figsize=(2.9, 2.8))
    axes(ax, (-0.5, 5.4), (-1.9, 2.9), xticks=[1, 2, 3, 4], yticks=[-1, 1, 2])
    between(ax, top, bot1, 0, 1, c=LIGHTGREEN)
    between(ax, top, bot2, 1, 4, c=LIGHTBLUE)
    ys = np.linspace(-1.5, 2.3, 400)
    ax.plot(ys ** 2, ys, color=RED, lw=2.2, zorder=3)
    curve(ax, bot2, 0.3, 4.6, c=BLUE)
    ax.plot([1, 1], [-1.75, 2.6], color=GRAY, lw=1.0, ls="--", zorder=2)
    strip_x(ax, 0.5, top, bot1, 0.1)
    strip_x(ax, 2.6, top, bot2, 0.14)
    closedpt(ax, 1, -1, c="k"); closedpt(ax, 4, 2, c="k")
    lab(ax, 0.5, 1.45, "piece 1", fs=9.5, ha="center", box=True)
    lab(ax, 2.6, 2.15, "piece 2", fs=9.5, ha="center", box=True)
    lab(ax, 3.3, 0.55, r"$y=x-2$", c=BLUE, fs=10)
    lab(ax, 4.55, 1.75, r"$y=\sqrt{x}$", c=RED, fs=10)
    lab(ax, 2.4, -1.5, r"$y=-\sqrt{x}$", c=RED, fs=10)
    save(fig, "p05_parline_dx")


def p05_ln():
    R = lambda y: np.exp(y)
    L = lambda y: 0 * y
    fig, ax = plt.subplots(figsize=(3.0, 2.4))
    axes(ax, (-0.5, 9.0), (-0.9, 2.8), xticks=[1, 4, 7.389], yticks=[1, 2])
    ax.set_xticklabels(["1", "4", "$e^2$"], fontsize=10)
    betweeny(ax, R, L, 0, 2)
    xs = np.linspace(0.42, 8.6, 400)
    ax.plot(xs, np.log(xs), color=BLUE, lw=2.2, zorder=3)
    ax.plot([0, np.exp(2)], [2, 2], color=GREEN, lw=1.8, zorder=3)
    y0 = 1.25
    strip_y(ax, y0, R, L, 0.1)
    bracket(ax, (0, y0 + 0.3), (R(y0), y0 + 0.3), r"$e^y-0$", side=1, off=0.22, fs=9.5)
    closedpt(ax, np.exp(2), 2, c="k"); closedpt(ax, 1, 0, c="k")
    lab(ax, 5.3, 0.95, r"$y=\ln x$" + "\n" + r"($x=e^y$)", c=BLUE, fs=10, ha="left")
    lab(ax, 2.0, 2.3, r"$y=2$", c=GREEN, fs=10)
    lab(ax, 7.6, 2.3, r"$(e^2, 2)$", fs=10, ha="left")
    save(fig, "p05_ln")


def _cube(ax, mode):
    axes(ax, (-0.5, 2.9), (-0.9, 9.6), xticks=[1, 2], yticks=[4, 8])
    between(ax, lambda x: 8 + 0 * x, lambda x: x ** 3, 0, 2)
    curve(ax, lambda x: x ** 3, -0.3, 2.12, c=RED)
    ax.plot([0, 2.7], [8, 8], color=BLUE, lw=2.0, zorder=3)
    closedpt(ax, 2, 8, c="k")
    lab(ax, 2.15, 7.1, "(2, 8)", fs=10, ha="left")
    lab(ax, 0.55, 8.75, r"$y=8$", c=BLUE, fs=10, ha="center")


def p05_cubex():
    fig, ax = plt.subplots(figsize=(2.3, 2.5))
    _cube(ax, "x")
    strip_x(ax, 1.1, lambda x: 8 + 0 * x, lambda x: x ** 3, 0.13)
    bracket(ax, (1.42, 1.1 ** 3), (1.42, 8), r"$8-x^3$", side=-1, off=0.5, fs=9.5)
    lab(ax, 2.2, 3.2, r"$y=x^3$", c=RED, fs=10)
    save(fig, "p05_cubex")


def p05_cubey():
    fig, ax = plt.subplots(figsize=(2.3, 2.5))
    _cube(ax, "y")
    strip_y(ax, 4.0, lambda y: np.cbrt(y), lambda y: 0 * y, 0.35)
    bracket(ax, (0, 5.3), (np.cbrt(4), 5.3), r"$\sqrt[3]{y}-0$", side=1, off=0.75, fs=9.5)
    lab(ax, 1.75, 2.0, r"$x=\sqrt[3]{y}$", c=RED, fs=10)
    save(fig, "p05_cubey")


# ---------------- Lesson 6 ----------------

def p06_cubicline():
    f = lambda x: x ** 3
    g = lambda x: x
    fig, ax = plt.subplots(figsize=(2.8, 2.7))
    axes(ax, (-1.45, 1.55), (-1.45, 1.6), xticks=[-1, 1], yticks=[-1, 1])
    between(ax, f, g, -1, 0, c=LIGHTGREEN)
    between(ax, g, f, 0, 1, c=LIGHTBLUE)
    curve(ax, f, -1.13, 1.13, c=RED)
    curve(ax, g, -1.4, 1.45, c=BLUE)
    strip_x(ax, -0.55, f, g, 0.07)
    strip_x(ax, 0.55, g, f, 0.07)
    for p in ((-1, -1), (0, 0), (1, 1)):
        closedpt(ax, *p, c="k")
    lab(ax, -0.72, 0.42, "top: $x^3$", fs=9.5, ha="center", box=True)
    lab(ax, 0.62, -0.42, "top: $x$", fs=9.5, ha="center", box=True)
    lab(ax, 0.3, 0.85, r"$y=x$", c=BLUE, fs=10, ha="left")
    lab(ax, 1.17, 0.75, r"$y=x^3$", c=RED, fs=10, ha="left")
    lab(ax, -0.95, -1.3, "($-1$, $-1$)", fs=9.5, ha="left")
    lab(ax, 0.92, 1.2, "(1, 1)", fs=9.5, ha="right")
    save(fig, "p06_cubicline")


def p06_cubicaxis():
    f = lambda x: x ** 3 - x ** 2 - 2 * x
    z = lambda x: 0 * x
    fig, ax = plt.subplots(figsize=(2.9, 2.7))
    axes(ax, (-1.6, 3.5), (-2.6, 1.6), xticks=[-1, 1, 2], yticks=[-2, -1, 1])
    ax.tick_params(axis="x", pad=7)
    between(ax, f, z, -1, 0, c=LIGHTGREEN)
    between(ax, z, f, 0, 2, c=LIGHTBLUE)
    curve(ax, f, -1.35, 2.42, c=RED)
    strip_x(ax, -0.5, f, z, 0.08)
    strip_x(ax, 1.4, z, f, 0.1)
    for p in ((-1, 0), (0, 0), (2, 0)):
        closedpt(ax, *p, c="k")
    lab(ax, -0.5, 1.05, "top: curve", fs=9.5, ha="center", box=True)
    lab(ax, 2.0, -1.45, "top: $x$-axis", fs=9.5, ha="left", box=True)
    ax.annotate("", xy=(1.6, -0.75), xytext=(2.15, -1.3), arrowprops=dict(arrowstyle="->", color=GRAY, lw=0.9), zorder=7)
    lab(ax, 2.35, 0.75, r"$y=x^3-x^2-2x$", c=RED, fs=10, ha="left")
    save(fig, "p06_cubicaxis")


def p06_sincos():
    q = np.pi / 4
    fig, ax = plt.subplots(figsize=(3.1, 2.5))
    axes(ax, (-0.2, 3.8), (-1.25, 1.85), xticks=[q, np.pi / 2, np.pi], yticks=[-1, 1])
    for t in ax.get_yticklabels():
        t.set_fontsize(11.5)
    ax.set_xticklabels([r"$\dfrac{\pi}{4}$", r"$\dfrac{\pi}{2}$", r"$\pi$"], fontsize=11.5)
    between(ax, np.cos, np.sin, 0, q, c=LIGHTGREEN)
    between(ax, np.sin, np.cos, q, np.pi, c=LIGHTBLUE)
    curve(ax, np.sin, 0, 3.5, c=RED)
    curve(ax, np.cos, 0, 3.5, c=BLUE)
    strip_x(ax, 0.35, np.cos, np.sin, 0.06)
    strip_x(ax, 2.2, np.sin, np.cos, 0.08)
    closedpt(ax, q, np.sqrt(2) / 2, c="k")
    closedpt(ax, 0, 1, c="k"); closedpt(ax, np.pi, 0, c="k"); closedpt(ax, np.pi, -1, c="k")
    lab(ax, 0.42, 1.47, r"$\left(\dfrac{\pi}{4},\, \dfrac{\sqrt{2}}{2}\right)$", fs=11.5, ha="left")
    ax.annotate("", xy=(q + 0.02, np.sqrt(2) / 2 + 0.08), xytext=(0.68, 1.15), arrowprops=dict(arrowstyle="->", color=GRAY, lw=0.9), zorder=7)
    lab(ax, 2.68, 0.98, r"$y=\sin x$", c=RED, fs=11.5, ha="left")
    lab(ax, 2.6, -1.05, r"$y=\cos x$", c=BLUE, fs=11.5, ha="right")
    save(fig, "p06_sincos")


def p06_three():
    top1 = lambda x: np.sqrt(np.maximum(x, 0))
    top2 = lambda x: 2 - x
    z = lambda x: 0 * x
    fig, axs = plt.subplots(1, 2, figsize=(4.8, 2.3), gridspec_kw=dict(wspace=0.3))
    for i, ax in enumerate(axs):
        axes(ax, (-0.3, 2.6), (-0.3, 1.7), xticks=[1, 2], yticks=[1])
        if i == 0:
            between(ax, top1, z, 0, 1, c=LIGHTGREEN)
            between(ax, top2, z, 1, 2, c=LIGHTBLUE)
            ax.plot([1, 1], [0, 1], color=GRAY, lw=1.0, ls="--", zorder=2)
            strip_x(ax, 0.5, top1, z, 0.07)
            strip_x(ax, 1.5, top2, z, 0.07)
            ax.set_title(r"(a) with $dx$: two pieces", fontsize=10, pad=18)
        else:
            betweeny(ax, lambda y: 2 - y, lambda y: y ** 2, 0, 1)
            strip_y(ax, 0.55, lambda y: 2 - y, lambda y: y ** 2, 0.06)
            ax.set_title(r"(b) with $dy$: one piece", fontsize=10, pad=18)
        curve(ax, top1, 0, 2.0, c=RED)
        curve(ax, top2, 0.55, 2.3, c=BLUE)
        closedpt(ax, 1, 1, c="k")
        lab(ax, 1.1, 1.3, "(1, 1)", fs=9.5)
        lab(ax, 1.95, 1.58, r"$y=\sqrt{x}$", c=RED, fs=10, ha="center")
        lab(ax, 2.15, 0.45, r"$y=2-x$", c=BLUE, fs=10, ha="left")
    save(fig, "p06_three")


def p06_calc():
    from scipy.optimize import brentq
    f = lambda x: x ** 3 - 3 * x
    g = lambda x: 2 * np.sin(x)
    c = brentq(lambda x: f(x) - g(x), 1.5, 2.5)
    fig, ax = plt.subplots(figsize=(3.0, 2.8))
    axes(ax, (-2.5, 2.6), (-3.1, 3.4), xticks=[-2, -1, 1, 2], yticks=[-2, 2])
    # the curves pass just right of x = -2 below the axis: put that tick number above the axis
    ax.set_xticklabels(["", "$-1$", "1", "2"])
    ax.text(-2.0, 0.12, "$-2$", fontsize=10, ha="center", va="bottom", zorder=8)
    between(ax, f, g, -c, 0, c=LIGHTGREEN)
    between(ax, g, f, 0, c, c=LIGHTBLUE)
    curve(ax, f, -2.22, 2.22, c=RED)
    curve(ax, g, -2.5, 2.5, c=BLUE)
    for p in (-c, 0, c):
        closedpt(ax, p, f(p), c="k")
    lab(ax, -1.0, 2.75, r"$y=x^3-3x$", c=RED, fs=10, ha="center", box=True)
    lab(ax, 2.45, 0.85, r"$y=2\sin x$", c=BLUE, fs=10, ha="right", box=True)
    lab(ax, -c + 0.25, f(-c) - 0.55, r"$x=-A$", fs=9.5, ha="left")
    lab(ax, c - 0.12, f(c) + 0.3, r"$x=A$", fs=9.5, ha="right", va="bottom")
    save(fig, "p06_calc")


def p06_RS():
    from scipy.optimize import brentq
    f = lambda x: 2.0 ** x
    g = lambda x: x ** 2
    a = brentq(lambda x: f(x) - g(x), -1, 0)
    SFILL = "#7eaee6"
    fig, ax = plt.subplots(figsize=(2.95, 2.8))
    axes(ax, (-1.4, 4.6), (-0.8, 18.5), xticks=[-1, 1, 2, 3, 4], yticks=[4, 8, 12, 16])
    for t in ax.get_xticklabels() + ax.get_yticklabels():
        t.set_fontsize(11.5)
    between(ax, f, g, a, 2, c=LIGHTGREEN)
    between(ax, g, f, 2, 4, c=SFILL, alpha=1.0)
    curve(ax, f, -1.3, 4.25, c=BLUE)
    curve(ax, g, -1.3, 4.25, c=RED)
    for p in (a, 2, 4):
        closedpt(ax, p, f(p), c="k")
    lab(ax, -0.95, 3.2, "$R$", fs=13, ha="center")
    ax.annotate("", xy=(0.4, 0.85), xytext=(-0.8, 2.6), arrowprops=dict(arrowstyle="->", color="k", lw=0.9), zorder=7)
    # S is a thin sliver (at most about 1 unit tall), so point at it and show it magnified.
    lab(ax, 4.15, 9.3, "$S$", fs=13, ha="left")
    ax.annotate("", xy=(3.27, 9.75), xytext=(4.1, 9.45), arrowprops=dict(arrowstyle="->", color="k", lw=0.9), zorder=7)
    lab(ax, 3.5, 15.4, r"$y=x^2$", c=RED, fs=11.5, ha="right")
    lab(ax, 4.05, 5.6, r"$y=2^x$", c=BLUE, fs=11.5, ha="left")
    lab(ax, 2.2, 2.4, "(2, 4)", fs=11, ha="left")
    lab(ax, 3.85, 16.9, "(4, 16)", fs=11, ha="right", va="bottom")
    # zoomed view of S
    x0, x1, y0, y1 = 2.85, 3.55, 7.9, 12.2
    iax = ax.inset_axes([0.29, 0.52, 0.29, 0.37], transform=ax.transAxes)
    iax.set_facecolor("white")
    iax.set_xlim(x0, x1); iax.set_ylim(y0, y1)
    iax.set_xticks([]); iax.set_yticks([])
    for sp in iax.spines.values():
        sp.set_color(GRAY); sp.set_linewidth(0.9)
    xs = np.linspace(x0, x1, 200)
    iax.fill_between(xs, g(xs), f(xs), color=SFILL, lw=0)
    iax.plot(xs, f(xs), color=BLUE, lw=2.0)
    iax.plot(xs, g(xs), color=RED, lw=2.0)
    iax.text(3.38, 8.35, "$S$", fontsize=12.5, ha="center", va="center")
    iax.annotate("", xy=(3.27, 10.15), xytext=(3.36, 8.7), arrowprops=dict(arrowstyle="->", color="k", lw=0.8))
    ax.indicate_inset_zoom(iax, edgecolor=GRAY, lw=0.8, alpha=0.9)
    save(fig, "p06_RS")


if __name__ == "__main__":
    names = [n for n in dir() if n.startswith(("p05_", "p06_"))]
    for n in sorted(names):
        globals()[n]()
    print("saved", len(names))
