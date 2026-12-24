import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

PREVIEW = len(sys.argv) > 1


def done(fig, name):
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevB_' + name + ".png", dpi=110, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


def tangent(ax, f, df, x0, half=0.35, c=RED, lw=1.5):
    xs = np.array([x0 - half, x0 + half])
    ax.plot(xs, f(x0) + df(x0) * (xs - x0), color=c, lw=lw, zorder=4)


# M04 signs: f(x) = x^3 - 3x, local max at x = -1, local min at x = 1, short tangent pieces
def m04_signs():
    f = lambda x: x**3 - 3 * x
    df = lambda x: 3 * x**2 - 3
    fig, ax = plt.subplots(figsize=(5.0, 3.0))
    axes(ax, (-2.3, 2.5), (-3.6, 3.9), xticks=[-1, 1], yticks=[], grid=False)
    curve(ax, f, -2.15, 2.15)
    for x0 in (-1.75,):
        tangent(ax, f, df, x0, half=0.2)
    for x0 in (-0.45, 0.45):
        tangent(ax, f, df, x0, half=0.3)
    for x0 in (1.75,):
        tangent(ax, f, df, x0, half=0.2)
    tangent(ax, f, df, -1, half=0.4, c=GREEN, lw=1.8)
    tangent(ax, f, df, 1, half=0.4, c=GREEN, lw=1.8)
    closedpt(ax, -1, 2, "k"); closedpt(ax, 1, -2, "k")
    ax.text(-1, 2.45, "local max", ha="center", va="bottom", fontsize=10)
    ax.text(1, -2.45, "local min", ha="center", va="top", fontsize=10)
    ax.text(-2.05, 0.6, "$f\\,'>0$", color=RED, fontsize=11, ha="center")
    ax.text(0.42, 0.95, "$f\\,'<0$", color=RED, fontsize=11, ha="left")
    ax.text(2.05, -0.6, "$f\\,'>0$", color=RED, fontsize=11, ha="center")
    ax.text(1.55, 2.8, "$y=f(x)$", color=BLUE, fontsize=11, ha="right")
    done(fig, "m04_signs")


# M04 fp1: graph of f'(x) = (x-1)^2 (4 - (x-1)^2)/2, zeros at -1 (- to +), 1 (touch), 3 (+ to -)
def m04_fp1():
    g = lambda x: (x - 1)**2 * (4 - (x - 1)**2) / 2
    fig, ax = plt.subplots(figsize=(4.6, 2.9))
    axes(ax, (-1.6, 3.7), (-3.0, 2.8), xticks=[1, 2], yticks=[-2, -1, 1])
    ax.set_xticks([-1, 1, 2, 3]); ax.set_xticklabels(["", "1", "2", ""])
    ax.text(-1.12, 0.15, "$-1$", fontsize=11, ha="right", va="bottom")
    ax.text(3.12, 0.15, "$3$", fontsize=11, ha="left", va="bottom")
    curve(ax, g, -1.25, 3.25)
    for z in (-1, 1, 3):
        closedpt(ax, z, 0, "k")
    ax.text(2.55, 2.25, "$y=f\\,'(x)$", color=BLUE, fontsize=11, ha="left")
    done(fig, "m04_fp1")


# M04 fp2: graph of f' on [0, 7]: 0.6(x-1)(x-4) on [0, 4], 0.45(x-4)(x-6)^2 on [4, 7]
def m04_fp2():
    def g(x):
        x = np.asarray(x, dtype=float)
        return np.where(x <= 4, 0.6 * (x - 1) * (x - 4), 0.45 * (x - 4) * (x - 6)**2)
    fig, ax = plt.subplots(figsize=(4.8, 2.7))
    axes(ax, (-0.3, 7.6), (-1.9, 3.2), xticks=range(1, 8), yticks=[-1, 1, 2])
    ax.set_xticklabels(["", "2", "3", "", "5", "6", "7"])
    ax.text(0.85, -0.12, "1", fontsize=10, ha="right", va="top")
    ax.text(4.15, -0.12, "4", fontsize=10, ha="left", va="top")
    curve(ax, g, 0, 7)
    closedpt(ax, 0, g(0)); closedpt(ax, 7, g(7))
    for z in (1, 4, 6):
        closedpt(ax, z, 0, "k")
    ax.text(5.0, 2.3, "$y=f\\,'(x)$", color=BLUE, fontsize=11, ha="center")
    done(fig, "m04_fp2")


# M05 candidates: g(x) = 0.5x^3 - 3.75x^2 + 7.5x + 1 on [0, 4.6]
def m05_candidates():
    g = lambda x: 0.5 * x**3 - 3.75 * x**2 + 7.5 * x + 1
    c1 = (5 - np.sqrt(5)) / 2; c2 = (5 + np.sqrt(5)) / 2; b = 4.6
    fig, ax = plt.subplots(figsize=(4.8, 3.0))
    axes(ax, (-0.3, 5.3), (-0.4, 7.0), xticks=[c1, c2, b], yticks=[], grid=False, ticklabels=False)
    ax.set_xticklabels(["$c_1$", "$c_2$", "$b$"])
    for lab in ax.get_xticklabels():
        lab.set_fontsize(11)
    ax.text(-0.12, -0.25, "$a$", fontsize=11, ha="right", va="top")
    curve(ax, g, 0, b)
    for xv in (c1, c2, b):
        ax.plot([xv, xv], [0, g(xv)], color=GRAY, lw=0.8, ls=":", zorder=2)
    closedpt(ax, 0, g(0), RED); closedpt(ax, c1, g(c1), RED); closedpt(ax, c2, g(c2), RED); closedpt(ax, b, g(b), RED)
    ax.text(c1, g(c1) + 0.35, "absolute max", ha="center", va="bottom", fontsize=10)
    ax.text(0.2, g(0) - 0.05, "absolute\nmin", ha="left", va="center", fontsize=10, linespacing=1.0)
    ax.text(c2 - 0.12, g(c2) - 0.35, "local min only", ha="right", va="top", fontsize=10)
    ax.text(b + 0.12, g(b) + 0.25, "endpoint", ha="left", va="bottom", fontsize=10)
    done(fig, "m05_candidates")


# M05 temp: T(t) = 0.5t^3 - 6t^2 + 18t + 60 on [0, 7]
def m05_temp():
    T = lambda t: 0.5 * t**3 - 6 * t**2 + 18 * t + 60
    fig, ax = plt.subplots(figsize=(3.7, 2.7))
    boxaxes(ax, (0, 7.6), (55, 81), xticks=range(0, 8), yticks=[60, 65, 70, 75, 80],
            xlabel="$t$ (hours)", ylabel="")
    ax.set_ylabel("$T$ (°F)", fontsize=10, rotation=90, labelpad=3)
    curve(ax, T, 0, 7)
    for tv, lab, dx, dy, ha in ((0, "(0, 60)", 0.25, -1.6, "left"), (2, "(2, 76)", 0, 1.3, "center"),
                                (6, "(6, 60)", 0, -1.6, "center"), (7, "(7, 63.5)", -0.1, 1.6, "right")):
        closedpt(ax, tv, T(tv), RED)
        ax.text(tv + dx, T(tv) + dy, lab, fontsize=10, ha=ha, va="center")
    done(fig, "m05_temp")


# M06 concavity: two panels with tangent lines
def m06_concavity():
    fig, axs = plt.subplots(1, 2, figsize=(6.6, 2.5))
    up = lambda x: 0.5 * x**2
    dup = lambda x: x
    dn = lambda x: 2.4 - 0.5 * x**2
    ddn = lambda x: -x
    for ax, f, df, title in ((axs[0], up, dup, "concave up: $f\\,'$ increasing"),
                             (axs[1], dn, ddn, "concave down: $f\\,'$ decreasing")):
        ax.set_xlim(-3.8, 3.8)
        ax.set_ylim(-1.25, 2.95)
        ax.axis("off")
        curve(ax, f, -2.2, 2.2)
        for x0 in (-1.6, 0.0, 1.6):
            tangent(ax, f, df, x0, half=0.6)
            closedpt(ax, x0, f(x0), RED)
            s_ = df(x0)
            txt = "slope " + ("$-$" if s_ < 0 else "") + ("%g" % abs(s_))
            if x0 < 0:
                ax.text(x0 - 0.3, f(x0) + (0.05 if f is up else -0.35), txt, fontsize=9.5, ha="right", va="center")
            elif x0 > 0:
                ax.text(x0 + 0.3, f(x0) + (0.05 if f is up else -0.35), txt, fontsize=9.5, ha="left", va="center")
            else:
                ax.text(0, f(0) + (-0.38 if f is up else 0.38), txt, fontsize=9.5, ha="center", va="center")
        ax.text(0, -1.05, title, ha="center", va="center", fontsize=11)
    done(fig, "m06_concavity")


# M06 inflection: f(x) = x^3 - 6x^2 + 5, inflection at (2, -11)
def m06_inflection():
    f = lambda x: x**3 - 6 * x**2 + 5
    df = lambda x: 3 * x**2 - 12 * x
    fig, ax = plt.subplots(figsize=(4.6, 3.0))
    axes(ax, (-1.4, 5.6), (-30, 11), xticks=[2, 4], yticks=[-10, -20], grid=False)
    curve(ax, f, -1.2, 5.25)
    xs = np.array([0.9, 3.1])
    ax.plot(xs, f(2) + df(2) * (xs - 2), color=RED, lw=1.5, ls="--", zorder=4)
    closedpt(ax, 2, -11, "k")
    ax.text(2.25, -10.0, "$(2,-11)$", fontsize=10, ha="left", va="bottom")
    ax.text(0.35, 8.3, "concave down", fontsize=10, ha="left", va="center", color=GREEN)
    ax.text(4.1, -17.5, "concave up", fontsize=10, ha="center", va="center", color=GREEN)
    ax.text(5.35, -7.5, "$y=f(x)$", color=BLUE, fontsize=11, ha="right")
    done(fig, "m06_inflection")


# M06 fprime: f'(x) = x^3/3 - x^2/2 - 2x + 1 on [-2.6, 3.8]; turning points at -1 and 2
def m06_fprime():
    g = lambda x: x**3 / 3 - x**2 / 2 - 2 * x + 1
    fig, ax = plt.subplots(figsize=(4.6, 3.0))
    axes(ax, (-2.9, 4.2), (-3.6, 5.0), xticks=[-1, 1, 2], yticks=[-3, -2, -1, 2, 3, 4])
    curve(ax, g, -2.6, 3.8)
    closedpt(ax, -1, g(-1), "k"); closedpt(ax, 2, g(2), "k")
    ax.text(2.6, 4.3, "$y=f\\,'(x)$", color=BLUE, fontsize=11, ha="right")
    done(fig, "m06_fprime")


if __name__ == "__main__":
    for fn in (m04_signs, m04_fp1, m04_fp2, m05_candidates, m05_temp, m06_concavity, m06_inflection, m06_fprime):
        fn()
    print("ok")
