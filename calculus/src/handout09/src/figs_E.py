"""Figures for Lessons 9 and 10 (writer E): logistic models.
Every curve is computed from the stated k, L and P(0), so the pictures match the text."""
import sys
import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevE_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


def logistic(L, k, P0):
    A = (L - P0) / P0
    return lambda t: L / (1 + A * np.exp(-k * t))


# ---------- Lesson 9: exponential vs logistic, same start 10 and same k = 0.5, L = 100 ----------
def expvslog():
    fig, ax = plt.subplots(figsize=(3.0, 2.5))
    axes(ax, (-0.3, 13.0), (-5, 135), xticks=[2, 4, 6, 8, 10, 12], yticks=[20, 40, 60, 80, 100, 120],
         xlabel="t", ylabel="P")
    ax.axhline(100, color=GRAY, lw=1.1, ls="--", zorder=2)
    curve(ax, lambda t: 10 * np.exp(0.5 * t), 0, 2 * np.log(13.0), c=RED)
    curve(ax, logistic(100, 0.5, 10), 0, 12.8, c=BLUE)
    closedpt(ax, 0, 10, c="k")
    ax.text(5.5, 124, "exponential", fontsize=10.5, color=RED, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(7.3, 58, "logistic", fontsize=10.5, color=BLUE, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(12.8, 104, "$L = 100$", fontsize=10.5, color=GRAY, ha="right", va="bottom", zorder=7)
    done(fig, "p09_expvslog")


# ---------- Lesson 9: slope field of dP/dt = 0.6 P (1 - P/10) with solution curves ----------
F9 = lambda t, P: 0.6 * P * (1 - P / 10)


def field():
    fig, ax = plt.subplots(figsize=(3.3, 2.9))
    boxaxes(ax, (-0.4, 12.4), (-0.6, 14.6), xticks=[0, 2, 4, 6, 8, 10, 12], yticks=[0, 2, 4, 6, 8, 10, 12, 14],
            xlabel="t", ylabel="P")
    ax.axhline(0, color="k", lw=0.9, zorder=1)
    slopefield(ax, F9, list(range(0, 13)), list(range(0, 15, 2)), L=0.6, lw=1.1)
    for P0 in (1, 3):
        solcurve(ax, F9, 0, P0, 0, 12.4, c=BLUE, lw=2.0, ylim=(-0.6, 14.6))
    solcurve(ax, F9, 0, 14, 0, 12.4, c=RED, lw=2.0, ylim=(-0.6, 14.6))
    ax.text(12.3, 10.35, "$P = 10$", fontsize=10.5, color=GRAY, ha="right", va="bottom", bbox=WB, zorder=7)
    done(fig, "p09_field")


# ---------- Lesson 9: dP/dt against P for dP/dt = 0.6 P (1 - P/10) ----------
def parab():
    fig, ax = plt.subplots(figsize=(3.2, 2.4))
    axes(ax, (-0.6, 14.2), (-2.9, 2.3), xticks=[2, 4, 6, 8, 10, 12], yticks=[-2, -1, 1, 2],
         xlabel="P", ylabel=r"$\dfrac{\mathrm{d}P}{\mathrm{d}t}$")
    g = lambda P: 0.6 * P * (1 - P / 10)
    curve(ax, g, 0, 13.3)
    closedpt(ax, 0, 0); closedpt(ax, 10, 0)
    ax.text(5.0, 0.95, "$P$ increases", fontsize=10.5, ha="center", va="center", bbox=WB, zorder=7)
    ax.text(10.7, -1.75, "$P$ decreases", fontsize=10.5, ha="right", va="center", bbox=WB, zorder=7)
    for (x1, x2) in ((2.3, 3.8), (6.0, 7.5)):
        ax.annotate("", xy=(x2, 0.22), xytext=(x1, 0.22),
                    arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.6), zorder=6)
    ax.annotate("", xy=(11.1, 0.22), xytext=(12.6, 0.22),
                arrowprops=dict(arrowstyle="->", color=GREEN, lw=1.6), zorder=6)
    ax.text(9.7, 0.45, "$L$", fontsize=11, ha="right", va="bottom", zorder=7)
    done(fig, "p09_parab")


# ---------- Lesson 10: dP/dt against P for dP/dt = 0.4 P (1 - P/500), vertex (250, 50) ----------
def vertex():
    fig, ax = plt.subplots(figsize=(3.0, 2.3))
    axes(ax, (-25, 590), (-12, 66), xticks=[100, 200, 300, 400, 500], yticks=[10, 20, 30, 40, 50],
         xlabel="P", ylabel=r"$\frac{dP}{dt}$")
    g = lambda P: 0.4 * P * (1 - P / 500)
    curve(ax, g, 0, 500)
    ax.plot([250, 250], [0, 50], color=GRAY, lw=1.1, ls="--", zorder=2)
    closedpt(ax, 250, 50, c=RED)
    ax.text(268, 55, "$(250, 50)$", fontsize=10.5, color=RED, ha="left", va="bottom", bbox=WB, zorder=7)
    done(fig, "p10_vertex")


# ---------- Lesson 10: P(t) = 500 / (1 + 9 e^{-0.4 t}), inflection at (5 ln 3, 250) ----------
def scurve():
    fig, ax = plt.subplots(figsize=(3.3, 2.5))
    axes(ax, (-0.5, 17.2), (-25, 590), xticks=[2, 4, 6, 8, 10, 12, 14, 16], yticks=[100, 200, 300, 400, 500],
         xlabel="t", ylabel="P")
    P = logistic(500, 0.4, 50)
    ti = 5 * np.log(3)
    ax.axhline(500, color=GRAY, lw=1.1, ls="--", zorder=2)
    ax.plot([0, 17], [250, 250], color=GRAY, lw=1.0, ls=":", zorder=2)
    ax.plot([ti, ti], [0, 250], color=GRAY, lw=1.0, ls=":", zorder=2)
    curve(ax, P, 0, 16.8)
    closedpt(ax, 0, 50, c="k")
    closedpt(ax, ti, 250, c=RED)
    ax.text(16.9, 510, "$L = 500$", fontsize=10.5, color=GRAY, ha="right", va="bottom", zorder=7)
    ax.text(16.9, 262, r"$\frac{L}{2} = 250$", fontsize=10.5, color=GRAY, ha="right", va="bottom", zorder=7)
    ax.text(ti - 0.4, 262, "inflection\npoint", fontsize=10, color=RED, ha="right", va="bottom", bbox=WB, zorder=7)
    ax.text(4.6, 70, "concave up", fontsize=10, ha="center", va="center", bbox=WB, zorder=7)
    ax.text(10.2, 380, "concave down", fontsize=10, ha="left", va="center", bbox=WB, zorder=7)
    done(fig, "p10_scurve")


if __name__ == "__main__":
    expvslog(); field(); parab(); vertex(); scurve()
