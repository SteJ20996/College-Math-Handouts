"""Figures for Lessons 7 and 8 (writer D): Euler's method.
Every Euler broken line is computed here from the same steps as in the text, with exact
Fractions, so the corners sit exactly at the computed points."""
import sys
import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
from fractions import Fraction as Fr

PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevD_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


def euler(F, x0, y0, h, n):
    """Return the list of Euler points (exact Fractions)."""
    pts = [(Fr(x0), Fr(y0))]
    x, y = Fr(x0), Fr(y0)
    h = Fr(h)
    for _ in range(n):
        y = y + F(x, y) * h
        x = x + h
        pts.append((x, y))
    return [(float(a), float(b)) for a, b in pts]


def path(ax, pts, c=RED, lw=1.9, ms=5.5, **kw):
    xs = [p[0] for p in pts]; ys = [p[1] for p in pts]
    ax.plot(xs, ys, color=c, lw=lw, zorder=6, **kw)
    ax.plot(xs, ys, "o", ms=ms, color=c, zorder=7)


# ---------- Example 7.1: dy/dx = x + y, y(0) = 1, two steps of 0.5, on the slope field ----------
def p07_idea():
    F = lambda x, y: x + y
    fig, ax = plt.subplots(figsize=(2.9, 2.7))
    boxaxes(ax, (-0.15, 1.2), (0.0, 3.9), xticks=[0, 0.5, 1], yticks=[1, 2, 3])
    ax.set_xticklabels(["0", "0.5", "1"])
    slopefield(ax, F, [0, 0.25, 0.5, 0.75, 1.0], [0.5, 1.0, 1.5, 2.0, 2.5, 3.0, 3.5], L=0.5, c="#95a5a6", lw=1.1)
    f = lambda x: 2 * np.exp(x) - x - 1
    curve(ax, f, -0.15, 1.12, c=BLUE, lw=2.2)
    pts = euler(F, 0, 1, Fr(1, 2), 2)
    path(ax, pts)
    ax.plot([1, 1], [2.5, f(1)], color=GRAY, lw=1.1, ls=":", zorder=5)
    ax.plot([1], [f(1)], "o", ms=5.5, color=BLUE, zorder=7)
    ax.text(0.06, 0.82, "$(0, 1)$", fontsize=10, ha="left", va="center", bbox=WB, zorder=8)
    ax.text(0.53, 1.30, "$(0.5, 1.5)$", fontsize=10, ha="left", va="center", bbox=WB, zorder=8)
    ax.text(1.04, 2.28, "$(1, 2.5)$", fontsize=10, ha="center", va="top", bbox=WB, zorder=8)
    ax.text(0.90, 3.72, "true\nsolution", fontsize=10, color=BLUE, ha="right", va="top", bbox=WB, zorder=8)
    done(fig, "p07_idea")


# ---------- Example 7.3: dy/dx = y, y(0) = 1: steps of 0.5 and of 0.25 against y = e^x ----------
def p07_steps():
    F = lambda x, y: y
    fig, ax = plt.subplots(figsize=(2.8, 2.5))
    boxaxes(ax, (-0.05, 1.3), (0.0, 3.0), xticks=[0, 0.25, 0.5, 0.75, 1], yticks=[1, 2, 3])
    ax.set_xticklabels(["0", "", "0.5", "", "1"])
    curve(ax, np.exp, -0.05, 1.0, c=BLUE, lw=2.2)
    ax.plot([1], [np.e], "o", ms=5, color=BLUE, zorder=7)
    path(ax, euler(F, 0, 1, Fr(1, 2), 2), c=RED)
    path(ax, euler(F, 0, 1, Fr(1, 4), 4), c=GREEN, ms=4.5)
    ax.text(0.55, 2.45, "$y = e^x$", fontsize=10.5, color=BLUE, ha="right", va="center", bbox=WB, zorder=8)
    ax.text(1.06, 2.80, "$e$", fontsize=10.5, color=BLUE, ha="left", va="center")
    ax.text(1.06, 2.47, "$2.44$", fontsize=10, color=GREEN, ha="left", va="center")
    ax.text(1.06, 2.17, "$2.25$", fontsize=10, color=RED, ha="left", va="center")
    ax.text(0.55, 0.62, r"$\Delta x = 0.5$", fontsize=10, color=RED, ha="left", va="center", bbox=WB, zorder=8)
    ax.text(0.55, 0.30, r"$\Delta x = 0.25$", fontsize=10, color=GREEN, ha="left", va="center", bbox=WB, zorder=8)
    done(fig, "p07_steps")


# ---------- Example 7.5: dy/dx = 2x - y, f(0) = 1, two steps of -0.2 (to the left) ----------
def p07_left():
    F = lambda x, y: 2 * x - y
    fig, ax = plt.subplots(figsize=(2.9, 2.7))
    boxaxes(ax, (-0.52, 0.12), (0.8, 1.85), xticks=[-0.4, -0.2, 0], yticks=[1, 1.2, 1.4, 1.6, 1.8])
    ax.set_xticklabels(["$-0.4$", "$-0.2$", "0"])
    ax.set_yticklabels(["1", "1.2", "1.4", "1.6", "1.8"])
    slopefield(ax, F, [-0.5, -0.4, -0.3, -0.2, -0.1, 0.0, 0.1], [0.9, 1.1, 1.3, 1.5, 1.7], L=0.5, c="#95a5a6", lw=1.1)
    f = lambda x: 2 * x - 2 + 3 * np.exp(-x)
    curve(ax, f, -0.5, 0.1, c=BLUE, lw=2.2)
    pts = euler(F, 0, 1, Fr(-1, 5), 2)
    path(ax, pts)
    ax.plot([-0.4, -0.4], [1.52, f(-0.4)], color=GRAY, lw=1.1, ls=":", zorder=5)
    ax.plot([-0.4], [f(-0.4)], "o", ms=5.5, color=BLUE, zorder=7)
    ax.text(-0.02, 0.96, "$(0, 1)$", fontsize=10, ha="right", va="top", bbox=WB, zorder=8)
    ax.text(-0.22, 1.15, "$(-0.2, 1.2)$", fontsize=10, ha="right", va="top", bbox=WB, zorder=8)
    ax.text(-0.512, 1.33, "$(-0.4, 1.52)$", fontsize=10, ha="left", va="top", bbox=WB, zorder=8)
    ax.text(-0.25, 1.78, "true solution", fontsize=10, color=BLUE, ha="left", va="center", bbox=WB, zorder=8)
    done(fig, "p07_left")


# ---------- Lesson 8: under (dy/dx = x + y, y(0) = 1) and over (dy/dx = 2 - y, y(0) = 0) ----------
def _uo(F, x0, y0, h, n, sol_through, xlim, ylim, yt, name, word, wordpos, lab_true, lab_eu):
    fig, ax = plt.subplots(figsize=(2.7, 2.3))
    boxaxes(ax, xlim, ylim, xticks=[0, 0.5, 1], yticks=yt)
    ax.set_xticklabels(["0", "0.5", "1"])
    pts = euler(F, x0, y0, Fr(h), n)
    xs = np.linspace(xlim[0], 1.08, 400)
    # the true solution
    ax.plot(xs, sol_through(x0, y0, xs), color=BLUE, lw=2.2, zorder=4)
    # the solution curve through the middle Euler point (thin, dashed)
    xm, ym = pts[1]
    xs2 = np.linspace(xm, 1.08, 200)
    ax.plot(xs2, sol_through(xm, ym, xs2), color=GRAY, lw=1.2, ls="--", zorder=3)
    path(ax, pts)
    ax.plot([1], [sol_through(x0, y0, np.array([1.0]))[0]], "o", ms=5.5, color=BLUE, zorder=7)
    ax.text(*lab_true, fontsize=10, color=BLUE, bbox=WB, zorder=8, ha="left", va="center")
    ax.text(*lab_eu, fontsize=10, color=RED, bbox=WB, zorder=8, ha="left", va="center")
    ax.text(*wordpos, word, fontsize=10.5, ha="left", va="center", bbox=WB, zorder=8, weight="bold")
    done(fig, name)


def p08_under():
    F = lambda x, y: x + y
    def sol(a, b, xs):          # solution of y' = x + y through (a, b): y = A e^x - x - 1
        A = (b + a + 1) / np.exp(a)
        return A * np.exp(xs) - xs - 1
    _uo(F, 0, 1, Fr(1, 2), 2, sol, (-0.08, 1.12), (0.6, 3.8), [1, 2, 3], "p08_under",
        "concave up", (0.02, 3.45), (0.02, 2.75, "true solution"), (0.55, 1.18, "Euler"))


def p08_over():
    F = lambda x, y: 2 - y
    def sol(a, b, xs):          # y' = 2 - y through (a, b): y = 2 - (2 - b) e^(a - x)
        return 2 - (2 - b) * np.exp(a - xs)
    _uo(F, 0, 0, Fr(1, 2), 2, sol, (-0.08, 1.12), (-0.15, 2.05), [0, 0.5, 1, 1.5, 2], "p08_over",
        "concave down", (0.40, 0.22), (0.58, 0.66, "true solution"), (0.17, 1.22, "Euler"))


# ---------- Example 8.4: dy/dx = y, y(0) = 1, step sizes 0.5, 0.25, 0.1 ----------
def p08_error():
    F = lambda x, y: y
    fig, ax = plt.subplots(figsize=(2.7, 2.5))
    boxaxes(ax, (-0.05, 1.1), (0.0, 3.0), xticks=[0, 0.5, 1], yticks=[1, 2, 3])
    ax.set_xticklabels(["0", "0.5", "1"])
    curve(ax, np.exp, -0.05, 1.0, c=BLUE, lw=2.2)
    ax.plot([1], [np.e], "o", ms=5, color=BLUE, zorder=7)
    path(ax, euler(F, 0, 1, Fr(1, 2), 2), c=RED, ms=5)
    path(ax, euler(F, 0, 1, Fr(1, 4), 4), c=ORANGE, ms=4.5)
    path(ax, euler(F, 0, 1, Fr(1, 10), 10), c=GREEN, ms=3.5, lw=1.6)
    ax.text(0.45, 2.2, "$y = e^x$", fontsize=10.5, color=BLUE, ha="right", va="center", bbox=WB, zorder=8)
    done(fig, "p08_error")


if __name__ == "__main__":
    p07_idea(); p07_steps(); p07_left()
    p08_under(); p08_over(); p08_error()
