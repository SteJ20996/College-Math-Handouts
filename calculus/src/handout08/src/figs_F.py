import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
import numpy as np
import os

PNG = ROOT + '/preview/png_F/'; os.makedirs(PNG, exist_ok=True)
os.makedirs(PNG, exist_ok=True)
AXC = RED  # color of the axis of revolution (same as Lessons 9 and 10)


def out(fig, name):
    """PNG preview plus SVG. In 3D pictures the big shaded surfaces are rasterized (200 dpi)
    so the SVG stays small; lines and text stay vectors."""
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection as _P3C
    fig.canvas.draw()
    for a in fig.axes:
        for c in a.collections:
            if isinstance(c, _P3C) and len(c.get_paths()) > 200:
                c.set_rasterized(True)
    fig.savefig(PNG + name + ".png", dpi=150, bbox_inches="tight", pad_inches=0.05)
    if "__" in name:
        plt.close(fig)
        return
    plt.rcParams["savefig.dpi"] = 200
    save(fig, name)


def dashed_axis(ax, p, q, label=None, lpos=None, ha="left", va="bottom", fs=10):
    """Axis of revolution: dashed red line from p to q (2D)."""
    ax.plot([p[0], q[0]], [p[1], q[1]], ls=(0, (6, 4)), color=AXC, lw=1.8, zorder=6)
    if label:
        ax.text(lpos[0], lpos[1], label, color=AXC, fontsize=fs, ha=ha, va=va, zorder=7,
                bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.85))


def lab(ax, x, y, s, c="k", fs=11, **kw):
    ax.text(x, y, s, color=c, fontsize=fs, zorder=8, bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.85), **kw)


def brk(ax, p, q, text, tx, ty, ha="center", fs=10.5, c="k"):
    """Double arrow from p to q, label placed at (tx, ty) on a white background."""
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="<->", color=c, lw=1.2, shrinkA=0, shrinkB=0), zorder=7)
    ax.text(tx, ty, text, fontsize=fs, ha=ha, va="center", color=c, zorder=8,
            bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.9))


def axis3(ax, p, q):
    plot3(ax, [p[0], q[0]], [p[1], q[1]], [p[2], q[2]], color=AXC, lw=1.6, ls=(0, (6, 4)), zorder=9)


def seg3(ax, a, b, c="k", lw=1.5):
    plot3(ax, [a[0], b[0]], [a[1], b[1]], [a[2], b[2]], color=c, lw=lw, zorder=10)


def lab3(ax, p, s, fs=12, c="k"):
    t = ax.text(*P3(*p), s, fontsize=fs, color=c, ha="center", va="center", zorder=50,
                bbox=dict(fc="white", ec="none", pad=0.4, alpha=0.85))
    t.set_zorder(50)
    return t


def text3(ax, p, s, fs=11, **kw):
    ax.text(*P3(*p), s, fontsize=fs, **kw)


def zoom3(ax, z=1.3, sx=1.0, sy=1.0):
    """Equal scale in all directions, then stretch the plot X direction (math x) by sx
    and the plot Z direction (math y) by sy."""
    xl, yl, zl = ax.get_xlim(), ax.get_ylim(), ax.get_zlim()
    ax.set_box_aspect((sx * (xl[1] - xl[0]), yl[1] - yl[0], sy * (zl[1] - zl[0])), zoom=z)


def region3(ax, pts, fc=LIGHTGREEN, ec=GREEN):
    poly3(ax, pts, fc=fc, ec=ec, alpha=0.75, lw=1.4, zorder=3)



def rev2(ax, R, r, a, b, axis="x", k=0.0, rings=5):
    """Washer solid: outer surface light blue, inner surface (the hole) light orange, drawn separately."""
    revolve(ax, R, a, b, axis=axis, k=k, rings=rings, alpha=0.22, n=40, m=50)
    revolve(ax, r, a, b, axis=axis, k=k, rings=rings, alpha=0.18, n=40, m=50, fc="#f5cba7", ec=ORANGE)

# ======================= Lesson 11 =======================

def p11_annulus():
    """One washer face: outer radius R, inner radius r."""
    fig, ax = plt.subplots(figsize=(2.6, 2.6))
    th = np.linspace(0, 2 * np.pi, 300)
    R, r = 2.0, 1.1
    xo, yo = R * np.cos(th), R * np.sin(th)
    xi, yi = r * np.cos(th), r * np.sin(th)
    ax.fill(np.r_[xo, xi[::-1]], np.r_[yo, yi[::-1]], color="#f8d9a8", ec="none", zorder=1)
    ax.plot(xo, yo, color=ORANGE, lw=1.6)
    ax.plot(xi, yi, color=ORANGE, lw=1.6)
    ax.plot([0], [0], "o", color="k", ms=4)
    # outer radius at angle 35 deg, inner radius at angle 200 deg
    a1 = np.radians(35)
    ax.annotate("", xy=(R * np.cos(a1), R * np.sin(a1)), xytext=(0, 0),
                arrowprops=dict(arrowstyle="->", lw=1.3, color="k", shrinkA=0, shrinkB=0))
    lab(ax, 1.2, 0.42, "$R$", fs=13, ha="center", va="center")
    a2 = np.radians(215)
    ax.annotate("", xy=(r * np.cos(a2), r * np.sin(a2)), xytext=(0, 0),
                arrowprops=dict(arrowstyle="->", lw=1.3, color="k", shrinkA=0, shrinkB=0))
    lab(ax, -0.31, -0.55, "$r$", fs=13, ha="center", va="center")
    ax.text(0, -0.35 - R, "area $=\\pi R^2-\\pi r^2$", ha="center", va="top", fontsize=11)
    ax.set_xlim(-2.3, 2.3); ax.set_ylim(-2.9, 2.2)
    ax.set_aspect("equal"); ax.axis("off")
    out(fig, "p11_annulus")


def p11_region1():
    """y = x and y = x^2 on [0, 1], strip at x = 0.6, R = x and r = x^2 from the x-axis."""
    fig, ax = plt.subplots(figsize=(3.4, 2.9))
    axes(ax, (-0.15, 1.35), (-0.12, 1.25), xticks=[0.5, 1], yticks=[0.5, 1])
    top = lambda x: x
    bot = lambda x: x ** 2
    between(ax, top, bot, 0, 1)
    curve(ax, top, 0, 1.15)
    curve(ax, bot, 0, 1.1, c=GREEN)
    closedpt(ax, 1, 1, "k"); closedpt(ax, 0, 0, "k")
    x0 = 0.6
    strip_x(ax, x0, top, bot, 0.05)
    dashed_axis(ax, (-0.15, 0), (1.32, 0))
    bracket(ax, (x0 + 0.08, 0), (x0 + 0.08, top(x0)), "$R=x$", side=-1, off=0.16)
    bracket(ax, (x0 - 0.08, 0), (x0 - 0.08, bot(x0)), "$r=x^2$", side=1, off=0.15)
    ax.text(1.17, 1.13, "$y=x$", color=BLUE, fontsize=11, ha="left", va="center")
    ax.text(1.12, 1.24, "$y=x^2$", color=GREEN, fontsize=11, ha="left", va="center")
    ax.text(1.05, 0.88, "$(1,1)$", fontsize=10, ha="left", va="center")
    out(fig, "p11_region1")


def p11_solid1(elev=None, azim=None, tag=""):
    """Region between y = x and y = x^2 revolved about the x-axis; washer at x = 0.6."""
    fig, ax = ax3d(figsize=(4.8, 3.4), elev=(elev if elev is not None else 25), azim=(azim if azim is not None else -70), box=(-0.15, 1.25, -1.05, 1.15, -1.05, 1.05))
    rev2(ax, lambda v: v, lambda v: v ** 2, 0, 1)
    xs = np.linspace(0, 1, 100)
    region3(ax, [(v, v, 0) for v in xs] + [(v, v ** 2, 0) for v in xs[::-1]])
    plot3(ax, [-0.15, 0], [0, 0], [0, 0], color="k", lw=1.0)
    plot3(ax, [0, 0], [0, 1.12], [0, 0], color="k", lw=1.0)
    text3(ax, (0, 1.17, 0), "$y$", fs=12, style="italic", ha="center")
    x0 = 0.6
    disc3(ax, x0, x0, axis="x", r0=x0 ** 2, w=0.05)
    # radii drawn on the front face, pointing straight up and down
    seg3(ax, (x0 + 0.03, 0, 0), (x0 + 0.03, x0, 0))
    seg3(ax, (x0 + 0.03, 0, 0), (x0 + 0.03, -x0 ** 2, 0), c="#6c3483")
    lab3(ax, (x0 + 0.13, 0.38, 0), "$R$", fs=12)
    lab3(ax, (x0 + 0.13, -0.2, 0), "$r$", fs=12, c="#6c3483")
    axis3(ax, (-0.15, 0, 0), (1.25, 0, 0))
    text3(ax, (1.29, 0, 0), "$x$", fs=12, style="italic", va="center")
    zoom3(ax, 1.15, sx=1.8)
    out(fig, "p11_solid1" + tag)


def p11_ex4():
    """y = 4 - x^2 and y = 3 on [-1, 1] about the x-axis: R = 4 - x^2, r = 3."""
    fig, ax = plt.subplots(figsize=(3.3, 3.0))
    axes(ax, (-2.1, 2.3), (-0.35, 4.75), xticks=[-1, 1], yticks=[1, 2])
    top = lambda x: 4 - x ** 2
    bot = lambda x: 3 + 0 * x
    between(ax, top, bot, -1, 1)
    curve(ax, top, -2.05, 2.05)
    ax.plot([-2.1, 2.2], [3, 3], color=GREEN, lw=2.0, zorder=3)
    closedpt(ax, -1, 3, "k"); closedpt(ax, 1, 3, "k")
    x0 = 0.45
    strip_x(ax, x0, top, bot, 0.12)
    dashed_axis(ax, (-2.1, 0), (2.25, 0))
    brk(ax, (x0 + 0.2, 0), (x0 + 0.2, top(x0)), "$R=4-x^2$", 1.2, 0.55)
    brk(ax, (x0 - 0.2, 0), (x0 - 0.2, 3), "$r=3$", -0.5, 1.6)
    ax.text(-2.05, 4.42, "$y=4-x^2$", color=BLUE, fontsize=11, ha="left")
    ax.text(1.95, 2.85, "$y=3$", color=GREEN, fontsize=11, ha="center", va="top")
    ax.text(-1.2, 3.1, "$(-1,3)$", fontsize=10, ha="right", va="bottom")
    ax.text(1.2, 3.1, "$(1,3)$", fontsize=10, ha="left", va="bottom")
    out(fig, "p11_ex4")


def p11_ex2():
    """y = sqrt(x) and y = x/2 on [0, 4] about the x-axis: R = sqrt(x), r = x/2."""
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    axes(ax, (-0.3, 4.9), (-0.3, 2.55), xticks=[1, 2, 3, 4], yticks=[1, 2])
    top = np.sqrt
    bot = lambda x: x / 2
    between(ax, top, bot, 0, 4)
    curve(ax, top, 0, 4.7)
    curve(ax, bot, -0.1, 4.7, c=GREEN)
    closedpt(ax, 0, 0, "k"); closedpt(ax, 4, 2, "k")
    x0 = 2.2
    strip_x(ax, x0, top, bot, 0.14)
    dashed_axis(ax, (-0.3, 0), (4.85, 0))
    brk(ax, (x0 + 0.22, 0), (x0 + 0.22, top(x0)), r"$R=\sqrt{x}$", 3.2, 0.42)
    brk(ax, (x0 - 0.22, 0), (x0 - 0.22, bot(x0)), r"$r=\frac{x}{2}$", 1.3, 0.3)
    ax.text(2.6, 1.86, r"$y=\sqrt{x}$", color=BLUE, fontsize=11, ha="center", va="bottom")
    ax.text(4.45, 1.95, r"$y=\frac{x}{2}$", color=GREEN, fontsize=11, ha="left", va="top")
    ax.text(3.9, 2.1, "$(4,2)$", fontsize=10, ha="right", va="bottom")
    out(fig, "p11_ex2")


def p11_exp():
    """y = e^x, y = 1, x = 1 about the x-axis: R = e^x, r = 1."""
    fig, ax = plt.subplots(figsize=(2.8, 3.0))
    axes(ax, (-0.35, 1.6), (-0.3, 3.2), xticks=[1], yticks=[2])
    top = np.exp
    bot = lambda x: 1 + 0 * x
    between(ax, top, bot, 0, 1)
    curve(ax, top, -0.3, 1.12)
    ax.plot([-0.35, 1.5], [1, 1], color=GREEN, lw=2.0, zorder=3)
    ax.plot([1, 1], [0, 3.0], color=GRAY, lw=1.6, zorder=3)
    closedpt(ax, 0, 1, "k"); closedpt(ax, 1, np.e, "k")
    x0 = 0.55
    strip_x(ax, x0, top, bot, 0.06)
    dashed_axis(ax, (-0.35, 0), (1.55, 0))
    brk(ax, (x0 + 0.1, 0), (x0 + 0.1, top(x0)), "$R=e^x$", 0.88, 0.5)
    brk(ax, (x0 - 0.1, 0), (x0 - 0.1, 1), "$r=1$", 0.22, 0.5)
    ax.text(0.62, 2.35, "$y=e^x$", color=BLUE, fontsize=11, ha="right")
    ax.text(1.5, 1.08, "$y=1$", color=GREEN, fontsize=11, ha="right", va="bottom")
    ax.text(1.08, 1.6, "$x=1$", color=GRAY, fontsize=10, ha="left", va="center")
    ax.text(-0.06, 1.2, "$(0,1)$", fontsize=10, ha="right", va="bottom")
    out(fig, "p11_exp")


def p11_ex6():
    """Region under y = x^2 on [0, 2] about the y-axis: horizontal strip from sqrt(y) to 2: R = 2, r = sqrt(y)."""
    fig, ax = plt.subplots(figsize=(3.0, 3.1))
    axes(ax, (-0.35, 2.75), (-0.35, 4.6), xticks=[1, 2], yticks=[1, 2, 3, 4])
    betweeny(ax, lambda y: 2 + 0 * y, np.sqrt, 0, 4)
    curve(ax, lambda x: x ** 2, 0, 2.12)
    ax.plot([2, 2], [0, 4], color=GREEN, lw=2.0, zorder=3)
    closedpt(ax, 2, 4, "k")
    y0 = 2.2
    strip_y(ax, y0, lambda y: 2 + 0 * y, np.sqrt, 0.14)
    dashed_axis(ax, (0, -0.35), (0, 4.5))
    brk(ax, (0, y0 + 0.3), (2, y0 + 0.3), "$R=2$", 1.0, y0 + 0.62)
    brk(ax, (0, y0 - 0.3), (np.sqrt(y0), y0 - 0.3), r"$r=\sqrt{y}$", 0.62, y0 - 0.65)
    ax.text(1.0, 3.4, "$y=x^2$", color=BLUE, fontsize=11, ha="right")
    ax.text(2.08, 1.0, "$x=2$", color=GREEN, fontsize=11, ha="left")
    ax.text(2.08, 4.12, "$(2,4)$", fontsize=10, ha="left", va="bottom")
    out(fig, "p11_ex6")


def out_square(fig, name, pad=0.06):
    """Like out(), but crop tightly to the drawing and then widen the shorter side so the picture
    stays square (its column in the page is square)."""
    from matplotlib.transforms import Bbox
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection as _P3C
    fig.canvas.draw()
    for a in fig.axes:
        for c in a.collections:
            if isinstance(c, _P3C) and len(c.get_paths()) > 200:
                c.set_rasterized(True)
    fig.canvas.draw()
    buf = np.asarray(fig.canvas.buffer_rgba())
    mask = (buf[:, :, :3] < 245).any(axis=2)
    rows = np.where(mask.any(axis=1))[0]; cols = np.where(mask.any(axis=0))[0]
    H, W = mask.shape; d = fig.dpi
    x0, x1 = cols[0] / d - pad, (cols[-1] + 1) / d + pad
    y0, y1 = (H - rows[-1] - 1) / d - pad, (H - rows[0]) / d + pad
    w, h = x1 - x0, y1 - y0
    if w < h:
        x0 -= (h - w) / 2; x1 += (h - w) / 2
    else:
        y0 -= (w - h) / 2; y1 += (w - h) / 2
    bb = Bbox([[x0, y0], [x1, y1]])
    fig.savefig(PNG + name + ".png", dpi=150, bbox_inches=bb)
    if "__" in name:
        plt.close(fig)
        return
    plt.rcParams["savefig.dpi"] = 200
    fig.savefig(OUT + name + ".svg", bbox_inches=bb, transparent=True)
    plt.close(fig)


def p11_solid4(elev=None, azim=None, tag=""):
    """Example 11.4 solid (a thick ring). Seen nearly along the x-axis, so the ring is large in its
    small square column; cropped tightly (out_square) so the labels print at about 10 pt."""
    fig, ax = ax3d(figsize=(4.2, 3.6), elev=(elev if elev is not None else 16), azim=(azim if azim is not None else -32), box=(-2.3, 2.6, -4.2, 4.6, -4.2, 4.2))
    rev2(ax, lambda v: 4 - v ** 2, lambda v: 3 + 0 * v, -1, 1)
    xs = np.linspace(-1, 1, 80)
    region3(ax, [(v, 4 - v ** 2, 0) for v in xs] + [(1, 3, 0), (-1, 3, 0)])
    x0 = 0.45
    disc3(ax, x0, 4 - x0 ** 2, axis="x", r0=3, w=0.1, alpha=0.7)
    seg3(ax, (x0 + 0.06, 0, 0), (x0 + 0.06, 4 - x0 ** 2, 0), lw=2.0)
    seg3(ax, (x0 + 0.06, 0, 0), (x0 + 0.06, -3, 0), c="#6c3483", lw=2.0)
    lab3(ax, (x0 + 0.06, 2.0, 0), "$R$", fs=15)
    lab3(ax, (x0 + 0.06, -1.6, 0), "$r$", fs=15, c="#6c3483")
    axis3(ax, (-2.3, 0, 0), (2.5, 0, 0))
    lab3(ax, (2.85, 0, 0), "$x$", fs=15)
    zoom3(ax, 1.35)
    out_square(fig, "p11_solid4" + tag)


def p11_yregion():
    """y = x and y = x^2 about the y-axis: horizontal strip at y = 0.5, R = sqrt(y), r = y."""
    fig, ax = plt.subplots(figsize=(3.4, 2.9))
    axes(ax, (-0.15, 1.4), (-0.12, 1.25), xticks=[0.5, 1], yticks=[0.5, 1])
    between(ax, lambda x: x, lambda x: x ** 2, 0, 1)
    curve(ax, lambda x: x, 0, 1.15)
    curve(ax, lambda x: x ** 2, 0, 1.1, c=GREEN)
    closedpt(ax, 1, 1, "k"); closedpt(ax, 0, 0, "k")
    y0 = 0.5
    strip_y(ax, y0, np.sqrt, lambda y: y, 0.045)
    dashed_axis(ax, (0, -0.12), (0, 1.22))
    bracket(ax, (0, y0 + 0.1), (np.sqrt(y0), y0 + 0.1), r"$R=\sqrt{y}$", side=1, off=0.1)
    bracket(ax, (0, y0 - 0.09), (y0, y0 - 0.09), "$r=y$", side=-1, off=0.09)
    ax.text(1.17, 1.13, "$x=y$", color=BLUE, fontsize=11, ha="left", va="center")
    ax.text(1.08, 1.25, r"$x=\sqrt{y}$", color=GREEN, fontsize=11, ha="left", va="center")
    out(fig, "p11_yregion")


def p11_ysolid(elev=None, azim=None, tag=""):
    """Same region about the y-axis; washer at y = 0.5."""
    fig, ax = ax3d(figsize=(4.2, 3.6), elev=(elev if elev is not None else 22), azim=(azim if azim is not None else -60), box=(-1.05, 1.15, -0.1, 1.2, -1.05, 1.05))
    rev2(ax, np.sqrt, lambda v: v, 0, 1, axis="y")
    ys = np.linspace(0, 1, 100)
    region3(ax, [(np.sqrt(v), v, 0) for v in ys] + [(v, v, 0) for v in ys[::-1]])
    plot3(ax, [0, 1.15], [0, 0], [0, 0], color="k", lw=1.0)
    text3(ax, (1.2, 0, 0), "$x$", fs=12, style="italic", va="center")
    y0 = 0.5
    disc3(ax, y0, np.sqrt(y0), axis="y", r0=y0, w=0.035)
    seg3(ax, (0, y0 + 0.02, 0), (np.sqrt(y0), y0 + 0.02, 0))
    seg3(ax, (0, y0 + 0.02, 0), (-y0, y0 + 0.02, 0), c="#6c3483")
    lab3(ax, (0.4, y0 + 0.1, 0), "$R$", fs=12)
    lab3(ax, (-0.25, y0 + 0.1, 0), "$r$", fs=12, c="#6c3483")
    axis3(ax, (0, -0.1, 0), (0, 1.2, 0))
    text3(ax, (0, 1.24, 0), "$y$", fs=12, style="italic", ha="center")
    zoom3(ax, 1.3)
    out(fig, "p11_ysolid" + tag)


# ======================= Lesson 12 =======================

def p12_below():
    """y = x and y = x^2 about y = -1: R = x + 1, r = x^2 + 1."""
    fig, ax = plt.subplots(figsize=(3.2, 3.2))
    axes(ax, (-0.25, 1.4), (-1.3, 1.3), xticks=[1], yticks=[-1, 1])
    between(ax, lambda x: x, lambda x: x ** 2, 0, 1)
    curve(ax, lambda x: x, -0.1, 1.15)
    curve(ax, lambda x: x ** 2, -0.1, 1.1, c=GREEN)
    x0 = 0.6
    strip_x(ax, x0, lambda x: x, lambda x: x ** 2, 0.05)
    dashed_axis(ax, (-0.02, -1), (1.38, -1), label="$y=-1$", lpos=(1.0, -0.93))
    brk(ax, (x0 + 0.09, -1), (x0 + 0.09, x0), "$R=x+1$", 0.97, -0.45)
    brk(ax, (x0 - 0.09, -1), (x0 - 0.09, x0 ** 2), "$r=x^2+1$", 0.26, -0.5)
    ax.text(1.17, 1.13, "$y=x$", color=BLUE, fontsize=11, ha="left", va="center")
    ax.text(1.1, 1.29, "$y=x^2$", color=GREEN, fontsize=11, ha="left", va="center")
    out(fig, "p12_below")


def p12_above():
    """y = x and y = x^2 about y = 2: R = 2 - x^2, r = 2 - x."""
    fig, ax = plt.subplots(figsize=(3.2, 3.2))
    axes(ax, (-0.25, 1.4), (-0.3, 2.3), xticks=[1], yticks=[1, 2])
    between(ax, lambda x: x, lambda x: x ** 2, 0, 1)
    curve(ax, lambda x: x, -0.1, 1.15)
    curve(ax, lambda x: x ** 2, -0.1, 1.1, c=GREEN)
    x0 = 0.6
    strip_x(ax, x0, lambda x: x, lambda x: x ** 2, 0.05)
    dashed_axis(ax, (-0.02, 2), (1.38, 2), label="$y=2$", lpos=(1.05, 2.05))
    brk(ax, (x0 + 0.09, 2), (x0 + 0.09, x0 ** 2), "$R=2-x^2$", 1.0, 1.55)
    brk(ax, (x0 - 0.09, 2), (x0 - 0.09, x0), "$r=2-x$", 0.25, 1.35)
    ax.text(1.17, 1.13, "$y=x$", color=BLUE, fontsize=11, ha="left", va="center")
    ax.text(1.0, 0.62, "$y=x^2$", color=GREEN, fontsize=11, ha="left", va="center")
    out(fig, "p12_above")


def p12_solid_below(elev=None, azim=None, tag=""):
    """Region between y = x and y = x^2 revolved about y = -1; washer at x = 0.6."""
    k = -1.0
    fig, ax = ax3d(figsize=(4.6, 3.6), elev=(elev if elev is not None else 22), azim=(azim if azim is not None else -70), box=(-0.2, 1.3, -3.1, 1.2, -2.1, 2.1))
    rev2(ax, lambda v: v + 1, lambda v: v ** 2 + 1, 0, 1, k=k)
    xs = np.linspace(0, 1, 100)
    region3(ax, [(v, v, 0) for v in xs] + [(v, v ** 2, 0) for v in xs[::-1]])
    plot3(ax, [-0.2, 0], [0, 0], [0, 0], color="k", lw=1.0)
    plot3(ax, [0, 0], [0, 1.3], [0, 0], color="k", lw=1.0)
    text3(ax, (0, 1.38, 0), "$y$", fs=12, style="italic", ha="center")
    x0 = 0.6
    disc3(ax, x0, x0 + 1, axis="x", k=k, r0=x0 ** 2 + 1, w=0.05)
    seg3(ax, (x0 + 0.03, k, 0), (x0 + 0.03, x0, 0))
    seg3(ax, (x0 + 0.03, k, 0), (x0 + 0.03, k - (x0 ** 2 + 1), 0), c="#6c3483")
    lab3(ax, (x0 + 0.16, -0.25, 0), "$R$", fs=12)
    lab3(ax, (x0 + 0.16, -1.65, 0), "$r$", fs=12, c="#6c3483")
    axis3(ax, (-0.2, k, 0), (1.3, k, 0))
    text3(ax, (-0.25, k, 0), "$y=-1$", fs=10, color=AXC, va="center", ha="right")
    zoom3(ax, 1.2, sx=1.8)
    out(fig, "p12_solid_below" + tag)


def p12_right():
    """y = 2x and y = x^2 about x = 3; horizontal strip at y = 2.5: R = 3 - y/2, r = 3 - sqrt(y)."""
    fig, ax = plt.subplots(figsize=(3.2, 3.3))
    axes(ax, (-0.3, 3.6), (-0.3, 4.6), xticks=[1, 2, 3], yticks=[1, 2, 3, 4])
    between(ax, lambda x: 2 * x, lambda x: x ** 2, 0, 2)
    curve(ax, lambda x: 2 * x, -0.1, 2.25)
    curve(ax, lambda x: x ** 2, -0.1, 2.12, c=GREEN)
    closedpt(ax, 2, 4, "k")
    y0 = 2.5
    strip_y(ax, y0, np.sqrt, lambda y: y / 2, 0.12)
    dashed_axis(ax, (3, -0.3), (3, 4.5), label="$x=3$", lpos=(3.08, 4.15))
    brk(ax, (y0 / 2, y0 + 0.2), (3, y0 + 0.2), r"$R=3-\frac{y}{2}$", 2.35, y0 + 0.62)
    brk(ax, (np.sqrt(y0), y0 - 0.2), (3, y0 - 0.2), r"$r=3-\sqrt{y}$", 2.35, y0 - 0.62)
    ax.text(0.85, 3.4, r"$x=\frac{y}{2}$", color=BLUE, fontsize=11, ha="center", va="center")
    ax.text(1.3, 0.9, r"$x=\sqrt{y}$", color=GREEN, fontsize=11, ha="left", va="center")
    ax.text(1.9, 4.3, "$(2,4)$", fontsize=10, ha="right", va="center")
    out(fig, "p12_right")


def p12_left():
    """y = x and y = x^2 about x = -1; horizontal strip at y = 0.5: R = sqrt(y) + 1, r = y + 1."""
    fig, ax = plt.subplots(figsize=(3.2, 3.3))
    axes(ax, (-1.4, 1.45), (-0.3, 1.45), xticks=[1], yticks=[1])
    between(ax, lambda x: x, lambda x: x ** 2, 0, 1)
    curve(ax, lambda x: x, -0.15, 1.2)
    curve(ax, lambda x: x ** 2, 0, 1.15, c=GREEN)
    closedpt(ax, 1, 1, "k"); closedpt(ax, 0, 0, "k")
    y0 = 0.45
    strip_y(ax, y0, np.sqrt, lambda y: y, 0.04)
    dashed_axis(ax, (-1, -0.3), (-1, 1.4), label="$x=-1$", lpos=(-0.95, 1.3))
    brk(ax, (-1, y0 + 0.1), (np.sqrt(y0), y0 + 0.1), r"$R=\sqrt{y}+1$", -0.5, y0 + 0.27)
    brk(ax, (-1, y0 - 0.1), (y0, y0 - 0.1), "$r=y+1$", -0.5, y0 - 0.25)
    ax.text(1.22, 1.25, "$x=y$", color=BLUE, fontsize=11, ha="left", va="center")
    ax.text(0.98, 1.38, r"$x=\sqrt{y}$", color=GREEN, fontsize=11, ha="right", va="center")
    out(fig, "p12_left")


A_FRQ = -1.9646355974888645
B_FRQ = 1.0580064010906363


def p12_frq():
    """FRQ region: f(x) = 4 - x^2 above g(x) = e^x on [A, B]; axis y = 5; R = 5 - e^x, r = 5 - f."""
    f = lambda x: 4 - x ** 2
    g = lambda x: np.exp(x)
    fig, ax = plt.subplots(figsize=(3.6, 3.4))
    axes(ax, (-2.6, 2.0), (-0.6, 5.6), xticks=[-1], yticks=[1, 2, 3])
    between(ax, f, g, A_FRQ, B_FRQ)
    curve(ax, f, -2.35, 1.6)
    curve(ax, g, -2.5, 1.5, c=GREEN)
    closedpt(ax, A_FRQ, g(A_FRQ), "k"); closedpt(ax, B_FRQ, g(B_FRQ), "k")
    ax.text(A_FRQ + 0.24, -0.4, "$A$", fontsize=11.5, ha="center", va="center")
    ax.text(B_FRQ + 0.2, -0.4, "$B$", fontsize=11.5, ha="center", va="center")
    ax.plot([B_FRQ, B_FRQ], [-0.15, g(B_FRQ)], color="k", lw=0.8, ls=":")
    ax.plot([A_FRQ, A_FRQ], [-0.2, g(A_FRQ)], color="k", lw=0.8, ls=":")
    x0 = -1.2
    strip_x(ax, x0, f, g, 0.1)
    dashed_axis(ax, (-2.6, 5), (1.95, 5), label="$y=5$", lpos=(1.25, 5.1))
    brk(ax, (x0 + 0.17, 5), (x0 + 0.17, g(x0)), "outer:\n$5-e^x$", -0.64, 1.5, fs=10.5)
    brk(ax, (x0 - 0.17, 5), (x0 - 0.17, f(x0)), "inner:\n$1+x^2$", -1.95, 3.85, fs=10.5)
    ax.text(0.25, 4.3, "$y=4-x^2$", color=BLUE, fontsize=11, ha="left", va="center")
    ax.text(1.5, 3.65, "$y=e^x$", color=GREEN, fontsize=11, ha="left", va="center")
    ax.text(0.35, 2.5, "$R$", fontsize=13, ha="center", va="center")
    out(fig, "p12_frq")


if __name__ == "__main__":
    names = sys.argv[1:]
    for nm, fn in list(globals().items()):
        if nm.startswith(("p11_", "p12_")) and callable(fn) and (not names or nm in names):
            fn()
