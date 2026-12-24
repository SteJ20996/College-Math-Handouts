import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import Polygon, Wedge

import os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
OUT = ROOT + "/fig/"
os.makedirs(OUT, exist_ok=True); os.makedirs(ROOT + '/preview', exist_ok=True)
# Figure text in Computer Modern, to match the body font (New Computer Modern).
# No CMU / Latin Modern font is installed, so use matplotlib's bundled cmr10 and register
# its italic (cmti10) and bold (cmb10) faces under the same family name. Glyphs that cmr10
# lacks (the minus sign U+2212, Greek letters, the root sign) fall back to DejaVu Serif.
import os as _os
import matplotlib.font_manager as _fm
_ttf = _os.path.join(matplotlib.get_data_path(), "fonts", "ttf")
for _f, _st, _wt in (("cmti10.ttf", "italic", 400), ("cmb10.ttf", "normal", 700)):
    _fm.fontManager.ttflist.append(_fm.FontEntry(fname=_os.path.join(_ttf, _f), name="cmr10", style=_st,
                                                 variant="normal", weight=_wt, stretch="normal", size="scalable"))
plt.rcParams.update({
    "font.family": ["cmr10", "DejaVu Serif"],
    "mathtext.fontset": "cm",
    "font.serif": ["cmr10", "DejaVu Serif"],
    "axes.formatter.use_mathtext": True,
    "axes.unicode_minus": True,
    "savefig.transparent": True,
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
    fig.savefig(OUT + name + ".svg", bbox_inches="tight", pad_inches=0.05, transparent=True)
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


# ---------- Handout 8 helpers: regions between curves, strips, solids ----------
def between(ax, top, bot, a, b, c=LIGHTBLUE, alpha=0.75, n=500, **kw):
    """Shade the region between y = top(x) and y = bot(x) for a <= x <= b (vertical strips)."""
    xs = np.linspace(a, b, n)
    ax.fill_between(xs, top(xs), bot(xs), color=c, alpha=alpha, lw=0, zorder=1, **kw)


def betweeny(ax, right, left, c0, d0, c=LIGHTBLUE, alpha=0.75, n=500, **kw):
    """Shade the region between x = right(y) and x = left(y) for c0 <= y <= d0 (horizontal strips)."""
    ys = np.linspace(c0, d0, n)
    ax.fill_betweenx(ys, left(ys), right(ys), color=c, alpha=alpha, lw=0, zorder=1, **kw)


def strip_x(ax, x0, top, bot, w, fc="#f8d9a8", ec=ORANGE, label=None, lfs=10):
    """A representative vertical rectangle at x0 of width w from bot(x0) up to top(x0).
    label: text put just right of the strip, at mid height (e.g. r'$\\Delta x$')."""
    y1, y2 = float(bot(x0)), float(top(x0))
    ax.add_patch(Rectangle((x0 - w / 2, min(y1, y2)), w, abs(y2 - y1), fc=fc, ec=ec, lw=1.3, alpha=0.9, zorder=4))
    if label:
        ax.text(x0 + w * 0.9, (y1 + y2) / 2, label, fontsize=lfs, va="center", ha="left", zorder=6)


def strip_y(ax, y0, right, left, h, fc="#f8d9a8", ec=ORANGE, label=None, lfs=10):
    """A representative horizontal rectangle at height y0 of height h from left(y0) to right(y0)."""
    x1, x2 = float(left(y0)), float(right(y0))
    ax.add_patch(Rectangle((min(x1, x2), y0 - h / 2), abs(x2 - x1), h, fc=fc, ec=ec, lw=1.3, alpha=0.9, zorder=4))
    if label:
        ax.text((x1 + x2) / 2, y0 + h * 0.9, label, fontsize=lfs, va="bottom", ha="center", zorder=6)


def bracket(ax, p, q, text, side=1, off=0.15, fs=10, c="k"):
    """Draw a double-headed arrow from point p to point q with a text label beside its middle.
    side=+1 puts the label to the right/above (perpendicular offset off, in data units)."""
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="<->", color=c, lw=1.2, shrinkA=0, shrinkB=0), zorder=7)
    mx, my = (p[0] + q[0]) / 2, (p[1] + q[1]) / 2
    dx, dy = q[0] - p[0], q[1] - p[1]
    L = np.hypot(dx, dy) or 1.0
    nx, ny = -dy / L * side, dx / L * side
    ax.text(mx + nx * off, my + ny * off, text, fontsize=fs, ha="center", va="center", color=c, zorder=7,
            bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.85))


# ----- 3D pictures -----
# Convention for every 3D picture: the math x-axis points right, the math y-axis points UP,
# and the third direction (z) points toward the viewer. Matplotlib's 3D vertical axis is its
# own "z", so a math point (x, y, z) is plotted at (X, Y, Z) = (x, z, y).
from mpl_toolkits.mplot3d.art3d import Poly3DCollection


def ax3d(figsize=(4.6, 3.6), elev=16, azim=-62, box=None):
    """New 3D axes with no panes or grid. box = (xmin, xmax, ymin, ymax, zmin, zmax) in MATH coordinates
    sets the limits and an equal visual scale."""
    fig = plt.figure(figsize=figsize)
    ax = fig.add_subplot(111, projection="3d")
    ax.view_init(elev=elev, azim=azim)
    ax.set_axis_off()
    if box is not None:
        x0, x1, y0, y1, z0, z1 = box
        ax.set_xlim(x0, x1); ax.set_ylim(z0, z1); ax.set_zlim(y0, y1)
        ax.set_box_aspect((x1 - x0, z1 - z0, y1 - y0))
    return fig, ax


def P3(x, y, z):
    """math (x, y, z) -> plot coordinates (X, Y, Z)."""
    return (x, z, y)


def axes3d(ax, xr, yr, zr=None, labels=("x", "y", "z"), fs=12, c="k"):
    """Draw math axes as arrows: x from xr[0] to xr[1], y from yr[0] to yr[1], optional z (toward viewer)."""
    def arrow(p, q, lab):
        P, Q = P3(*p), P3(*q)
        ax.plot([P[0], Q[0]], [P[1], Q[1]], [P[2], Q[2]], color=c, lw=1.0, zorder=1)
        ax.text(*P3(q[0] * 1.0 + (0.15 if lab == labels[0] else 0), q[1] + (0.15 if lab == labels[1] else 0),
                    q[2] + (0.15 if lab == labels[2] else 0)), lab, fontsize=fs, style="italic", ha="center", va="center")
    arrow((xr[0], 0, 0), (xr[1], 0, 0), labels[0])
    arrow((0, yr[0], 0), (0, yr[1], 0), labels[1])
    if zr is not None:
        arrow((0, 0, zr[0]), (0, 0, zr[1]), labels[2])


def plot3(ax, xs, ys, zs, **kw):
    ax.plot(np.asarray(xs), np.asarray(zs), np.asarray(ys), **kw)


def poly3(ax, pts, fc=LIGHTBLUE, ec=BLUE, alpha=0.55, lw=1.0, zorder=2):
    """Filled flat polygon from a list of math points (x, y, z)."""
    P = [P3(*p) for p in pts]
    pc = Poly3DCollection([P], facecolors=fc, edgecolors=ec, linewidths=lw, alpha=alpha)
    pc.set_zorder(zorder)
    ax.add_collection3d(pc)
    return pc


def revolve(ax, R, a, b, axis="x", k=0.0, r=None, n=70, m=60, fc=LIGHTBLUE, ec=BLUE, alpha=0.28, rings=6,
            theta=(0, 2 * np.pi)):
    """Surface of revolution.
    axis='x': revolve about the horizontal line y = k; R(x) (and inner r(x)) are DISTANCES from that line, a <= x <= b.
    axis='y': revolve about the vertical line x = k; R(y), r(y) are distances from it, a <= y <= b.
    Draws the outer surface (and the inner one, if r is given) lightly, plus `rings` circle outlines.
    theta: angle range (use (0, pi) etc. to draw a cut-away half)."""
    s = np.linspace(a, b, n)
    th = np.linspace(theta[0], theta[1], m)
    S, TH = np.meshgrid(s, th)
    for F, col in ((R, fc), (r, "#f6e3c4")):
        if F is None:
            continue
        RR = np.vectorize(lambda v: float(F(v)))(S)
        if axis == "x":
            X, Y, Z = S, k + RR * np.cos(TH), RR * np.sin(TH)
        else:
            X, Y, Z = k + RR * np.cos(TH), S, RR * np.sin(TH)
        ax.plot_surface(X, Z, Y, color=col, alpha=alpha, linewidth=0, antialiased=True, shade=False)
    for v in np.linspace(a, b, rings):
        for F in (R, r):
            if F is None:
                continue
            rv = float(F(v))
            if axis == "x":
                plot3(ax, np.full_like(th, v), k + rv * np.cos(th), rv * np.sin(th), color=ec, lw=0.6, alpha=0.6)
            else:
                plot3(ax, k + rv * np.cos(th), np.full_like(th, v), rv * np.sin(th), color=ec, lw=0.6, alpha=0.6)


def disc3(ax, s0, R0, axis="x", k=0.0, r0=None, w=0.12, fc=ORANGE, alpha=0.85, m=90):
    """One representative disc (r0=None) or washer (inner radius r0) of thickness w, centered at s0 along the axis."""
    th = np.linspace(0, 2 * np.pi, m)
    def ring(rad, s):
        if axis == "x":
            return [(s, k + rad * np.cos(t), rad * np.sin(t)) for t in th]
        return [(k + rad * np.cos(t), s, rad * np.sin(t)) for t in th]
    for s in (s0 - w / 2, s0 + w / 2):
        outer = ring(R0, s)
        if r0 is None:
            poly3(ax, outer, fc=fc, ec="#a04000", alpha=alpha, lw=0.8, zorder=5)
        else:
            inner = ring(r0, s)[::-1]
            # an annulus as one polygon: outer circle, then inner circle backwards (with a thin seam)
            poly3(ax, outer + [outer[0], inner[-1]] + inner, fc=fc, ec="none", alpha=alpha, lw=0, zorder=5)
            plot3(ax, *zip(*[(p[0], p[1], p[2]) for p in outer]), color="#a04000", lw=0.8)
            plot3(ax, *zip(*[(p[0], p[1], p[2]) for p in inner]), color="#a04000", lw=0.8)


def xsection_shape(shape, s, k=1.0):
    """Cross-section outline in local coords (u along the base segment from 0 to s, h up/out).
    shape: 'square', 'rect' (height k*s), 'equi' (equilateral triangle), 'rtri_leg' (isosceles right
    triangle with a LEG on the base: vertical leg s at u = s), 'rtri_hyp' (isosceles right triangle with
    its HYPOTENUSE on the base, apex height s/2), 'semi' (semicircle with diameter on the base)."""
    if shape == "square":
        return [(0, 0), (s, 0), (s, s), (0, s)]
    if shape == "rect":
        return [(0, 0), (s, 0), (s, k * s), (0, k * s)]
    if shape == "equi":
        return [(0, 0), (s, 0), (s / 2, np.sqrt(3) / 2 * s)]
    if shape == "rtri_leg":
        return [(0, 0), (s, 0), (s, s)]
    if shape == "rtri_hyp":
        return [(0, 0), (s, 0), (s / 2, s / 2)]
    if shape == "semi":
        t = np.linspace(np.pi, 0, 40)
        return [(s / 2 + s / 2 * np.cos(v), s / 2 * np.sin(v)) for v in t]
    raise ValueError(shape)


def xsections(ax, lo, hi, a, b, shape, perp="x", nslices=7, k=1.0, fc=LIGHTBLUE, ec=BLUE, alpha=0.35,
              hl=None, hlfc=ORANGE, base_fc=LIGHTGREEN):
    """Solid with known cross sections standing UP (in the math z direction, toward the viewer is z;
    here the sections stand in the direction 'out of the base plane').
    The BASE lies flat in the math xy-plane, and is drawn as a floor: we plot math (x, y) on the floor
    and the section height along the vertical. So for these pictures use plot coords (X, Y, Z) =
    (x, y, height) directly.
    perp='x': sections perpendicular to the x-axis; at each x the base segment runs from y = lo(x) to y = hi(x).
    perp='y': sections perpendicular to the y-axis; at each y the segment runs from x = lo(y) to x = hi(y).
    hl: position of one highlighted section (drawn solid orange)."""
    def section(s):
        l, h = float(lo(s)), float(hi(s))
        side = h - l
        pts = xsection_shape(shape, side, k)
        if perp == "x":
            return [(s, l + u, v) for (u, v) in pts]
        return [(l + u, s, v) for (u, v) in pts]
    # floor (base region)
    ss = np.linspace(a, b, 120)
    if perp == "x":
        outline = [(s, float(lo(s)), 0) for s in ss] + [(s, float(hi(s)), 0) for s in ss[::-1]]
    else:
        outline = [(float(lo(s)), s, 0) for s in ss] + [(float(hi(s)), s, 0) for s in ss[::-1]]
    pc = Poly3DCollection([outline], facecolors=base_fc, edgecolors=GREEN, linewidths=1.2, alpha=0.7)
    ax.add_collection3d(pc)
    for s in np.linspace(a, b, nslices + 2)[1:-1]:
        if hl is not None and abs(s - hl) < 1e-9:
            continue
        pc = Poly3DCollection([section(s)], facecolors=fc, edgecolors=ec, linewidths=0.9, alpha=alpha)
        ax.add_collection3d(pc)
    if hl is not None:
        pc = Poly3DCollection([section(hl)], facecolors=hlfc, edgecolors="#a04000", linewidths=1.2, alpha=0.9)
        ax.add_collection3d(pc)
    # top edge of the solid (trace of the section tops)
    tops = [section(s) for s in ss]
    for idx in range(len(tops[0])):
        if shape == "semi" and idx not in (len(tops[0]) // 2,):
            continue
        tr = [t[idx] for t in tops]
        if all(abs(p[2]) < 1e-12 for p in tr):
            continue
        ax.plot([p[0] for p in tr], [p[1] for p in tr], [p[2] for p in tr], color=ec, lw=1.0, alpha=0.8)


def floorax(ax, xr, yr, labels=("x", "y"), fs=12):
    """Axes lying on the floor for cross-section pictures (plot coords = math x, math y, height)."""
    ax.plot([xr[0], xr[1]], [0, 0], [0, 0], color="k", lw=1.0)
    ax.plot([0, 0], [yr[0], yr[1]], [0, 0], color="k", lw=1.0)
    ax.text(xr[1] * 1.04 + 0.1, 0, 0, labels[0], fontsize=fs, style="italic")
    ax.text(0, yr[1] * 1.04 + 0.1, 0, labels[1], fontsize=fs, style="italic")


# ---------- Handout 10 helpers: parametric paths, vectors, polar graphs ----------
def param(ax, X, Y, t0, t1, c=BLUE, lw=2.2, n=800, arrows=(), ams=13, zorder=3, **kw):
    """Plot the parametric path (X(t), Y(t)) for t0 <= t <= t1 (X, Y numpy-callables).
    arrows: list of t-values where a direction arrowhead is drawn (pointing in the direction of increasing t)."""
    ts = np.linspace(t0, t1, n)
    ax.plot(X(ts), Y(ts), color=c, lw=lw, zorder=zorder, **kw)
    for ta in arrows:
        h = 1e-3 * (t1 - t0)
        p0 = (float(X(ta - h)), float(Y(ta - h)))
        p1 = (float(X(ta + h)), float(Y(ta + h)))
        ax.annotate("", xy=p1, xytext=p0, zorder=zorder + 1,
                    arrowprops=dict(arrowstyle="-|>,head_length=0.7,head_width=0.35", color=c, lw=0, mutation_scale=ams))


def vec(ax, p, v, c=RED, lw=1.8, label=None, loff=(0.0, 0.0), fs=11, zorder=6, ms=14):
    """Draw the vector v (dx, dy) as an arrow starting at point p. Optional label near its tip, shifted by loff."""
    x0, y0 = p
    ax.annotate("", xy=(x0 + v[0], y0 + v[1]), xytext=(x0, y0), zorder=zorder,
                arrowprops=dict(arrowstyle="-|>,head_length=0.6,head_width=0.3", color=c, lw=lw, mutation_scale=ms,
                                shrinkA=0, shrinkB=0))
    if label:
        ax.text(x0 + v[0] + loff[0], y0 + v[1] + loff[1], label, color=c, fontsize=fs, ha="center", va="center",
                zorder=zorder + 1, bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))


def polaraxes(ax, rmax, rings=None, rays=12, ringlabels=True, fs=10, c="#d5d5d5", lab_angle=None, pad=1.12):
    """Draw a polar grid on a normal (equal-aspect) matplotlib axis: circles r = rings, rays every 360/rays degrees,
    the polar axis (theta = 0) and theta = pi/2 drawn darker. Axis limits [-rmax*pad, rmax*pad]."""
    ax.set_aspect("equal")
    ax.set_xlim(-rmax * pad, rmax * pad)
    ax.set_ylim(-rmax * pad, rmax * pad)
    ax.axis("off")
    if rings is None:
        rings = list(range(1, int(rmax) + 1))
    th = np.linspace(0, 2 * np.pi, 400)
    for r0 in rings:
        ax.plot(r0 * np.cos(th), r0 * np.sin(th), color=c, lw=0.7, zorder=0)
    R = max(rings) if rings else rmax
    for i in range(rays):
        a = 2 * np.pi * i / rays
        ax.plot([0, R * np.cos(a)], [0, R * np.sin(a)], color=c, lw=0.7, zorder=0)
    ax.plot([-R, R], [0, 0], color="#555555", lw=0.9, zorder=1)
    ax.plot([0, 0], [-R, R], color="#555555", lw=0.9, zorder=1)
    if ringlabels:
        for r0 in rings:
            ax.text(r0, -0.04 * R, f"{r0:g}", fontsize=fs, ha="center", va="top", color="#444444", zorder=2)


def polarcurve(ax, f, a, b, c=BLUE, lw=2.2, n=1200, arrows=(), **kw):
    """Plot the polar curve r = f(theta) for a <= theta <= b on cartesian axes (negative r allowed)."""
    X = lambda t: f(t) * np.cos(t)
    Y = lambda t: f(t) * np.sin(t)
    param(ax, X, Y, a, b, c=c, lw=lw, n=n, arrows=arrows, **kw)


def polarshade(ax, fout, a, b, fin=None, c=LIGHTBLUE, alpha=0.75, n=800, zorder=1, **kw):
    """Shade the polar region between r = fin(theta) (default the pole) and r = fout(theta) for a <= theta <= b."""
    th = np.linspace(a, b, n)
    ro = fout(th) * np.ones_like(th)
    ri = (fin(th) * np.ones_like(th)) if fin is not None else np.zeros_like(th)
    xo, yo = ro * np.cos(th), ro * np.sin(th)
    xi, yi = ri * np.cos(th), ri * np.sin(th)
    pts = np.column_stack([np.concatenate([xo, xi[::-1]]), np.concatenate([yo, yi[::-1]])])
    ax.add_patch(Polygon(pts, closed=True, fc=c, ec="none", alpha=alpha, zorder=zorder, **kw))


# ---------------- Handout 11 helpers: sequences and series ----------------
def seqdots(ax, ns, vals, c=BLUE, ms=6, zorder=5, **kw):
    """Terms of a sequence as dots at whole numbers n."""
    ax.plot(list(ns), list(vals), "o", ms=ms, color=c, mec=c, zorder=zorder, ls="none", **kw)


def limline(ax, L, x0, x1, label=None, c=GRAY, fs=10, lx=None, ly_off=0.0, ha="right", va="bottom"):
    """Dashed horizontal line y = L from x0 to x1, with an optional label."""
    ax.plot([x0, x1], [L, L], "--", color=c, lw=1.3, zorder=2)
    if label:
        ax.text(x1 if lx is None else lx, L + ly_off, label, fontsize=fs, ha=ha, va=va, color="k",
                bbox=dict(fc="white", ec="none", pad=0.8, alpha=0.9), zorder=7)


def psums(vals):
    """Partial sums S_1, S_2, ... of a list of terms."""
    out, s = [], 0.0
    for v in vals:
        s += v
        out.append(s)
    return out
