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

from matplotlib.patches import Rectangle, Polygon, Wedge, FancyArrowPatch, Circle


# ---------- Handout 6 helpers: areas, Riemann rectangles, trapezoids ----------
LIGHTBLUE = "#aac8ec"
LIGHTRED = "#f2b8b0"
LIGHTGREEN = "#b7e0c4"


def shade(ax, f, a, b, pos=LIGHTBLUE, neg=LIGHTRED, alpha=0.75, n=400):
    """Shade the signed area between y = f(x) and the x-axis on [a, b]:
    blue where f >= 0, red where f < 0."""
    xs = np.linspace(a, b, n)
    ys = f(xs)
    ax.fill_between(xs, ys, 0, where=ys >= 0, color=pos, alpha=alpha, lw=0, zorder=1, interpolate=True)
    ax.fill_between(xs, ys, 0, where=ys < 0, color=neg, alpha=alpha, lw=0, zorder=1, interpolate=True)


def riemann(ax, f, xs, kind="left", fc=LIGHTGREEN, ec=GREEN, alpha=0.6, dots=True):
    """Draw Riemann rectangles on the partition xs (a list, may be uneven).
    kind: 'left', 'right', 'mid'. Height = f at that point. Dot marks the point used."""
    for i in range(len(xs) - 1):
        a0, b0 = xs[i], xs[i + 1]
        xp = {"left": a0, "right": b0, "mid": (a0 + b0) / 2}[kind]
        h = float(f(xp))
        ax.add_patch(Rectangle((a0, min(0, h)), b0 - a0, abs(h), fc=fc, ec=ec, lw=1.2, alpha=alpha, zorder=2))
        ax.add_patch(Rectangle((a0, min(0, h)), b0 - a0, abs(h), fc="none", ec=ec, lw=1.2, zorder=2.5))
        if dots:
            ax.plot([xp], [h], "o", ms=5, color=ec, zorder=6)


def trapezoids(ax, f, xs, fc="#f8d9a8", ec=ORANGE, alpha=0.6):
    """Draw trapezoids on the partition xs using the values f(xs)."""
    for i in range(len(xs) - 1):
        a0, b0 = xs[i], xs[i + 1]
        pts = [(a0, 0), (a0, float(f(a0))), (b0, float(f(b0))), (b0, 0)]
        ax.add_patch(Polygon(pts, closed=True, fc=fc, ec=ec, lw=1.2, alpha=alpha, zorder=2))
        ax.add_patch(Polygon(pts, closed=True, fc="none", ec=ec, lw=1.2, zorder=2.5))


# ---------- Handout 7 helpers: slope fields and solution curves ----------
def slopefield(ax, F, xs, ys, L=0.55, c="#34495e", lw=1.4, dot=False):
    """Draw a slope field for dy/dx = F(x, y) at every grid point (x in xs, y in ys).
    Call AFTER axes()/boxaxes() and AFTER the figure size and limits are final, because each
    segment is drawn with the same LENGTH ON THE PAGE (L is a fraction of one x-grid step).
    Where F is undefined (division by zero), a vertical segment is drawn only if vertical=True
    is wanted; here such points are skipped. Slopes are computed exactly from F, so the
    picture always matches the equation."""
    fig = ax.figure
    fig.canvas.draw()
    T = ax.transData
    xs = list(xs); ys = list(ys)
    step = (xs[1] - xs[0]) if len(xs) > 1 else 1.0
    # display length of one x step
    p0 = T.transform((xs[0], ys[0])); p1 = T.transform((xs[0] + step, ys[0]))
    seg = L * abs(p1[0] - p0[0])
    inv = T.inverted()
    for x0 in xs:
        for y0 in ys:
            try:
                m = float(F(x0, y0))
            except ZeroDivisionError:
                continue
            if not np.isfinite(m):
                continue
            P = T.transform((x0, y0))
            Q = T.transform((x0 + 1.0, y0 + m))
            d = Q - P
            d = d / np.hypot(*d)
            A = inv.transform(P - d * seg / 2)
            B = inv.transform(P + d * seg / 2)
            ax.plot([A[0], B[0]], [A[1], B[1]], color=c, lw=lw, solid_capstyle="round", zorder=4)
            if dot:
                ax.plot([x0], [y0], "o", ms=2, color=c, zorder=4)


def solcurve(ax, F, x0, y0, xmin, xmax, c=BLUE, lw=2.4, ylim=None, **kw):
    """Draw the solution curve of dy/dx = F(x, y) through (x0, y0) from xmin to xmax
    (numeric RK45 with tight tolerances, both directions). Stops when y leaves ylim."""
    from scipy.integrate import solve_ivp
    if ylim is None:
        ylim = ax.get_ylim()
    lo, hi = ylim
    def ev(t, y):
        return (y[0] - lo) * (y[0] - hi)
    ev.terminal = True
    pieces = []
    for end in (xmin, xmax):
        if end == x0:
            continue
        s = solve_ivp(lambda t, y: [F(t, y[0])], (x0, end), [y0], max_step=abs(end - x0) / 400,
                      rtol=1e-9, atol=1e-11, events=ev)
        pieces.append((s.t, s.y[0]))
    for tt, yy in pieces:
        ax.plot(tt, yy, color=c, lw=lw, zorder=5, **kw)
    closedpt(ax, x0, y0, c)
