import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
from figlib import axes as _axes

PREVIEW = len(sys.argv) > 1


def done(fig, name):
    # tick numbers at 11pt so that they still print at about 9.5pt or more once the figure is placed
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(11, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevA_' + name + ".png", dpi=110, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


def sz(w, h, k):
    """figure size scaled by k: a smaller figure prints its text larger when placed at a fixed width"""
    return (w * k, h * k)


def axes(ax, *args, xunit=None, **kw):
    """figlib axes(), plus the unit of t written under the axis name t"""
    _axes(ax, *args, **kw)
    if xunit:
        ax.annotate("(%s)" % xunit, xy=(1.0, 0), xycoords=ax.get_yaxis_transform(), xytext=(9, -13),
                    textcoords="offset points", ha="center", va="center", fontsize=10.5, zorder=8)


def pl(pts):
    """piecewise-linear function through the given corner points"""
    xs = np.array([p[0] for p in pts], dtype=float)
    ys = np.array([p[1] for p in pts], dtype=float)
    return lambda x: np.interp(x, xs, ys)


def hermite(pts):
    """pts: list of (x, y, slope); returns a vectorized C1 piecewise cubic."""
    def f(x):
        scalar = np.ndim(x) == 0
        x = np.atleast_1d(np.asarray(x, dtype=float))
        out = np.zeros_like(x)
        for (x0, y0, m0), (x1, y1, m1) in zip(pts[:-1], pts[1:]):
            h = x1 - x0
            sel = (x >= x0) & (x <= x1)
            s = (x[sel] - x0) / h
            h00 = 2 * s**3 - 3 * s**2 + 1
            h10 = s**3 - 2 * s**2 + s
            h01 = -2 * s**3 + 3 * s**2
            h11 = s**3 - s**2
            out[sel] = h00 * y0 + h10 * h * m0 + h01 * y1 + h11 * h * m1
        return out[0] if scalar else out
    return f


def lab(ax, x, y, s, **kw):
    kw.setdefault("fontsize", 10.5)
    kw.setdefault("ha", "center")
    kw.setdefault("va", "center")
    ax.text(x, y, s, zorder=8, **kw)


# ---------------- Lesson 1 ----------------
def n01_const():
    fig, ax = plt.subplots(figsize=sz(3.3, 2.5, 0.86))
    axes(ax, (-0.3, 7.0), (-0.5, 4.8), xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2, 3, 4], xlabel="$t$", xunit="min", ylabel="$R$")
    ax.add_patch(Rectangle((0, 0), 5, 3, fc=LIGHTBLUE, ec="none", alpha=0.75, zorder=1))
    ax.plot([0, 6.5], [3, 3], color=BLUE, lw=2.2, zorder=3)
    ax.plot([5, 5], [0, 3], color=GRAY, lw=0.9, ls=":", zorder=2)
    lab(ax, 2.5, 1.5, "area $= 3\\cdot 5$\n$= 15$ gal", fontsize=10.5)
    lab(ax, 4.6, 3.55, "$R = 3$ gal/min", color=BLUE, fontsize=10.5)
    done(fig, "n01_const")


def n01_steps():
    fig, ax = plt.subplots(figsize=sz(3.4, 2.6, 0.73))
    axes(ax, (-0.25, 4.4), (-8, 78), xticks=[1, 2, 3.5], yticks=[20, 40, 60], xlabel="$t$", xunit="h", ylabel="$v$")
    ax.set_xticklabels(["1", "2", "3.5"], fontsize=10)
    ax.add_patch(Rectangle((0, 0), 2, 40, fc=LIGHTBLUE, ec="none", alpha=0.75, zorder=1))
    ax.add_patch(Rectangle((2, 0), 1.5, 60, fc=LIGHTGREEN, ec="none", alpha=0.85, zorder=1))
    ax.plot([0, 2], [40, 40], color=BLUE, lw=2.2, zorder=3)
    ax.plot([2, 3.5], [60, 60], color=BLUE, lw=2.2, zorder=3)
    ax.plot([2, 2], [40, 60], color=GRAY, lw=0.9, ls=":", zorder=2)
    ax.plot([3.5, 3.5], [0, 60], color=GRAY, lw=0.9, ls=":", zorder=2)
    lab(ax, 1.0, 20, "$40\\cdot 2$\n$= 80$")
    lab(ax, 2.75, 30, "$60\\cdot 1.5$\n$= 90$")
    lab(ax, 0.22, 83, "(mi/h)", fontsize=10, ha="left")
    done(fig, "n01_steps")


RUN = pl([(0, 0), (4, 6), (10, 6)])


def n01_runner():
    fig, ax = plt.subplots(figsize=sz(3.4, 2.5, 0.78))
    axes(ax, (-0.4, 11.5), (-0.8, 8.0), xticks=[2, 4, 6, 8, 10], yticks=[2, 4, 6], xlabel="$t$", xunit="s", ylabel="$v$")
    ax.add_patch(Polygon([(0, 0), (4, 6), (4, 0)], fc=LIGHTBLUE, ec="none", alpha=0.8, zorder=1))
    ax.add_patch(Rectangle((4, 0), 6, 6, fc=LIGHTGREEN, ec="none", alpha=0.85, zorder=1))
    curve(ax, RUN, 0, 10)
    ax.plot([4, 4], [0, 6], color=GRAY, lw=0.9, ls=":", zorder=2)
    ax.plot([10, 10], [0, 6], color=GRAY, lw=0.9, ls=":", zorder=2)
    closedpt(ax, 4, 6)
    lab(ax, 2.9, 1.5, "$12$")
    lab(ax, 7.0, 3.0, "$36$")
    lab(ax, 4.0, 6.8, "$(4, 6)$", fontsize=10)
    done(fig, "n01_runner")


RAIN = pl([(0, 0.1), (2, 0.3), (5, 0.3), (6, 0)])


def n01_rain():
    fig, ax = plt.subplots(figsize=sz(3.4, 2.5, 0.73))
    axes(ax, (-0.3, 7.0), (-0.04, 0.42), xticks=[1, 2, 3, 4, 5, 6], yticks=[0.1, 0.2, 0.3], xlabel="$t$", xunit="h", ylabel="$r$")
    ax.add_patch(Polygon([(0, 0), (0, 0.1), (2, 0.3), (2, 0)], fc=LIGHTBLUE, ec="none", alpha=0.8, zorder=1))
    ax.add_patch(Rectangle((2, 0), 3, 0.3, fc=LIGHTGREEN, ec="none", alpha=0.85, zorder=1))
    ax.add_patch(Polygon([(5, 0), (5, 0.3), (6, 0)], fc=LIGHTBLUE, ec="none", alpha=0.8, zorder=1))
    curve(ax, RAIN, 0, 6)
    for xx, yy in [(0, 0.1), (2, 0.3), (5, 0.3), (6, 0)]:
        closedpt(ax, xx, yy)
    for xx in (2, 5):
        ax.plot([xx, xx], [0, 0.3], color=GRAY, lw=0.9, ls=":", zorder=2)
    lab(ax, 1.0, 0.08, "$0.4$")
    lab(ax, 3.5, 0.15, "$0.9$")
    ax.annotate("$0.15$", xy=(5.3, 0.07), xytext=(6.55, 0.2), fontsize=10, ha="center", va="center", zorder=8,
                arrowprops=dict(arrowstyle="->", color="k", lw=0.8))
    done(fig, "n01_rain")


TANK = pl([(0, 0), (2, 6), (4, 0), (5, -3), (7, -3), (8, 0)])


def n01_tank():
    fig, ax = plt.subplots(figsize=sz(3.6, 2.9, 0.78))
    boxaxes(ax, (-0.3, 8.6), (-4.0, 7.2), xticks=[0, 1, 2, 3, 4, 5, 6, 7, 8], yticks=[-3, -2, -1, 1, 2, 3, 4, 5, 6], xlabel="$t$", ylabel="$R$")
    ax.set_yticklabels(["$-3$", "", "", "", "", "$3$", "", "", "$6$"], fontsize=10)
    shade(ax, TANK, 0, 8)
    curve(ax, TANK, 0, 8)
    for xx, yy in [(0, 0), (2, 6), (4, 0), (5, -3), (7, -3), (8, 0)]:
        closedpt(ax, xx, yy)
    lab(ax, 2.0, 2.0, "$12$\nin", fontsize=10.5)
    lab(ax, 6.0, -2.1, "$9$ out", fontsize=10.5)
    lab(ax, 3.4, 5.3, "$y = R(t)$", color=BLUE, ha="left")
    ax.spines["left"].set_position(("data", 0))   # one vertical axis line at t = 0
    done(fig, "n01_tank")


VEL = pl([(0, 0), (1, 4), (3, 4), (4, 0), (6, -2), (8, 0)])


def n01_vel():
    fig, ax = plt.subplots(figsize=sz(3.5, 2.6, 0.8))
    boxaxes(ax, (-0.3, 8.6), (-2.7, 5.0), xticks=[0, 1, 2, 3, 4, 5, 6, 7, 8], yticks=[-2, -1, 1, 2, 3, 4], xlabel="$t$", ylabel="$v$")
    ax.set_yticklabels(["$-2$", "", "", "$2$", "", "$4$"], fontsize=10)
    shade(ax, VEL, 0, 8)
    curve(ax, VEL, 0, 8)
    for xx, yy in [(0, 0), (1, 4), (3, 4), (4, 0), (6, -2), (8, 0)]:
        closedpt(ax, xx, yy)
    lab(ax, 2.0, 1.8, "$12$")
    lab(ax, 6.0, -0.8, "$4$")
    lab(ax, 4.6, 3.6, "$y = v(t)$", color=BLUE, ha="left")
    ax.spines["left"].set_position(("data", 0))   # one vertical axis line at t = 0
    done(fig, "n01_vel")


PRAC1 = pl([(0, 2), (2, 6), (4, 6), (6, 0), (8, -3), (10, -3), (11, 0)])


def n01_prac():
    fig, ax = plt.subplots(figsize=sz(3.6, 2.6, 0.8))
    boxaxes(ax, (-0.3, 11.6), (-3.8, 7.0), xticks=range(0, 12), yticks=[-3, -2, -1, 1, 2, 3, 4, 5, 6], xlabel="$t$", ylabel="$v$")
    ax.set_xticklabels(["$0$", "", "$2$", "", "$4$", "", "$6$", "", "$8$", "", "$10$", ""], fontsize=10)
    ax.set_yticklabels(["$-3$", "", "", "", "$2$", "", "$4$", "", "$6$"], fontsize=10)
    curve(ax, PRAC1, 0, 11)
    for xx, yy in [(0, 2), (2, 6), (4, 6), (6, 0), (8, -3), (10, -3), (11, 0)]:
        closedpt(ax, xx, yy)
    lab(ax, 6.6, 4.4, "$y = v(t)$", color=BLUE, ha="left")
    ax.spines["left"].set_position(("data", 0))   # one vertical axis line at t = 0
    done(fig, "n01_prac")


# ---------------- Lesson 2 ----------------
F2 = lambda x: x**2 + 1


def n02_lrm():
    fig, axs = plt.subplots(1, 3, figsize=sz(9.6, 2.75, 0.68))
    for ax, kind, title, tot in zip(axs, ["left", "right", "mid"], ["left sum", "right sum", "midpoint sum"], [18, 34, 25]):
        axes(ax, (-0.3, 4.7), (-1.0, 19.5), xticks=[1, 2, 3, 4], yticks=[5, 10, 15], xlabel="$x$", ylabel="$y$")
        riemann(ax, F2, [0, 1, 2, 3, 4], kind=kind)
        curve(ax, F2, 0, 4.25)
        ax.annotate("%s $= %d$" % (title, tot), xy=(0.5, 0), xycoords=("axes fraction", "data"), xytext=(0, -19), textcoords="offset points", fontsize=11, ha="center", va="top")
    lab(axs[0], 2.55, 15.5, "$y = x^2 + 1$", color=BLUE, ha="right")
    fig.tight_layout(w_pad=2.2)
    done(fig, "n02_lrm")


TAB23 = [(0, 2), (3, 4.5), (5, 5.5), (9, 6), (12, 6.2)]


def n02_uneven():
    fig, ax = plt.subplots(figsize=sz(3.6, 2.5, 0.82))
    axes(ax, (-0.4, 13.4), (-0.6, 7.6), xticks=[3, 5, 9, 12], yticks=[2, 4, 6], xlabel="$t$", xunit="s", ylabel="$v$")
    for (a0, h), (b0, _) in zip(TAB23[:-1], TAB23[1:]):
        ax.add_patch(Rectangle((a0, 0), b0 - a0, h, fc=LIGHTGREEN, ec=GREEN, lw=1.2, alpha=0.6, zorder=2))
        ax.add_patch(Rectangle((a0, 0), b0 - a0, h, fc="none", ec=GREEN, lw=1.2, zorder=2.5))
    for xx, yy in TAB23[:-1]:
        closedpt(ax, xx, yy)
    openpt(ax, *TAB23[-1])
    for (a0, h), (b0, _) in zip(TAB23[:-1], TAB23[1:]):
        lab(ax, (a0 + b0) / 2, h / 2, "%g" % ((b0 - a0) * h), fontsize=10)
    done(fig, "n02_uneven")


F_OU = lambda x: 0.25 * x**2 + 1


def n02_overunder():
    fig, axs = plt.subplots(1, 2, figsize=sz(6.4, 2.5, 0.76))
    for ax, kind, title in zip(axs, ["left", "right"], ["left sum: underestimate", "right sum: overestimate"]):
        axes(ax, (-0.3, 4.6), (-0.6, 6.4), xticks=[1, 2, 3, 4], yticks=[], xlabel="$x$", ylabel="$y$")
        riemann(ax, F_OU, [0, 1, 2, 3, 4], kind=kind)
        curve(ax, F_OU, 0, 4.2)
        ax.annotate(title, xy=(0.5, 0), xycoords=("axes fraction", "data"), xytext=(0, -19), textcoords="offset points", fontsize=10.5, ha="center", va="top")
    lab(axs[0], 1.6, 4.6, "$f$ increasing", color=BLUE, fontsize=10)
    fig.tight_layout(w_pad=2.5)
    done(fig, "n02_overunder")


P2 = hermite([(0, 1, 2.4), (1, 3, 1.6), (2, 4, 0.5), (3, 4, -0.5), (4, 3, -1.0), (5, 2, -0.4), (6, 2, 0.4)])


def n02_prac():
    fig, ax = plt.subplots(figsize=sz(3.6, 2.5, 0.88))
    axes(ax, (-0.3, 6.8), (-0.4, 5.3), xticks=[1, 2, 3, 4, 5, 6], yticks=[1, 2, 3, 4, 5], xlabel="$x$", ylabel="$y$")
    curve(ax, P2, 0, 6)
    for xx in range(7):
        closedpt(ax, xx, P2(xx))
    lab(ax, 5.6, 3.0, "$y = f(x)$", color=BLUE)
    done(fig, "n02_prac")


# ---------------- Lesson 3 ----------------
def n03_trap():
    fig, ax = plt.subplots(figsize=sz(3.3, 2.6, 0.82))
    axes(ax, (-0.3, 4.7), (-1.0, 19.0), xticks=[1, 2, 3, 4], yticks=[5, 10, 15], xlabel="$x$", ylabel="$y$")
    trapezoids(ax, F2, [0, 1, 2, 3, 4])
    curve(ax, F2, 0, 4.25)
    for xx in range(5):
        closedpt(ax, xx, F2(xx), ORANGE)
    lab(ax, 2.6, 15.0, "$y = x^2 + 1$", color=BLUE, ha="right")
    done(fig, "n03_trap")


F_W = lambda x: 0.45 * (x - 0.6)**2 + 0.6


def n03_why():
    a, b = 1.0, 4.0
    m = (a + b) / 2
    fig, axs = plt.subplots(1, 2, figsize=sz(6.4, 2.7, 0.8))
    for ax in axs:
        axes(ax, (-0.2, 5.0), (-0.4, 6.8), xticks=[a, m, b], yticks=[], xlabel="$x$", ylabel="$y$")
        ax.set_xticklabels(["$a$", "$m$", "$b$"], fontsize=11)
    ax = axs[0]
    trapezoids(ax, F_W, [a, b])
    curve(ax, F_W, 0.3, 4.4)
    closedpt(ax, a, F_W(a), ORANGE); closedpt(ax, b, F_W(b), ORANGE)
    lab(ax, 0.15, 6.0, "chord above\nthe curve", color=ORANGE, fontsize=10, ha="left", bbox=dict(fc="white", ec="none", pad=1))
    ax.annotate("trapezoid: overestimate", xy=(0.5, 0), xycoords=("axes fraction", "data"), xytext=(0, -19), textcoords="offset points", fontsize=10.5, ha="center", va="top")
    ax = axs[1]
    fm = F_W(m)
    sl = 0.9 * (m - 0.6)
    ax.add_patch(Rectangle((a, 0), b - a, fm, fc=LIGHTGREEN, ec=GREEN, lw=1.2, alpha=0.6, zorder=2))
    ax.add_patch(Rectangle((a, 0), b - a, fm, fc="none", ec=GREEN, lw=1.2, zorder=2.5))
    tx = np.linspace(a + 0.3, b - 0.15, 10)
    ax.plot(tx, fm + sl * (tx - m), color=RED, lw=1.5, ls="--", zorder=4)
    curve(ax, F_W, 0.3, 4.4)
    closedpt(ax, m, fm, GREEN)
    lab(ax, 0.15, 6.0, "tangent line at $m$\n(below the curve)", color=RED, fontsize=10, ha="left", bbox=dict(fc="white", ec="none", pad=1))
    ax.annotate("midpoint: underestimate", xy=(0.5, 0), xycoords=("axes fraction", "data"), xytext=(0, -19), textcoords="offset points", fontsize=10.5, ha="center", va="top")
    fig.tight_layout(w_pad=2.5)
    done(fig, "n03_why")


TAB33 = [(0, 30), (1, 28), (3, 22), (6, 14), (8, 12)]


def n03_uneven():
    fig, ax = plt.subplots(figsize=sz(3.5, 2.5, 0.82))
    axes(ax, (-0.4, 9.2), (-3.0, 36.0), xticks=[1, 3, 6, 8], yticks=[10, 20, 30], xlabel="$t$", xunit="h", ylabel="$D$")
    fx = pl(TAB33)
    trapezoids(ax, fx, [p[0] for p in TAB33])
    for xx, yy in TAB33:
        closedpt(ax, xx, yy, ORANGE)
    for (a0, h0), (b0, h1) in zip(TAB33[:-1], TAB33[1:]):
        val = (b0 - a0) * (h0 + h1) / 2
        lab(ax, (a0 + b0) / 2 + (0.05 if b0 - a0 > 1 else 0), 8 if b0 - a0 > 1 else 5, "%g" % val, fontsize=10)
    done(fig, "n03_uneven")


if __name__ == "__main__":
    for fn in [n01_const, n01_steps, n01_runner, n01_rain, n01_tank, n01_vel, n01_prac,
               n02_lrm, n02_uneven, n02_overunder, n02_prac, n03_trap, n03_why, n03_uneven]:
        fn()
    print("done")
