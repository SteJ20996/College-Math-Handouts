import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
import numpy as np

PNG = ROOT + '/preview/png_E/'; os.makedirs(PNG, exist_ok=True)
AXC = RED  # color of the axis of revolution


def out(fig, name):
    """Save PNG preview and SVG. In 3D figures, the shaded surfaces (big Poly3DCollections from
    plot_surface) are rasterized at 200 dpi to keep the SVG small; lines and text stay vectors."""
    from mpl_toolkits.mplot3d.art3d import Poly3DCollection as _P3C
    fig.canvas.draw()
    for ax in fig.axes:
        for c in ax.collections:
            if isinstance(c, _P3C) and len(c.get_paths()) > 200:
                c.set_rasterized(True)
    fig.savefig(PNG + name + ".png", dpi=150, bbox_inches="tight", pad_inches=0.05)
    plt.rcParams["savefig.dpi"] = 200
    save(fig, name)


def dashed_axis(ax, p, q, label=None, lpos=None, ha="left", va="bottom", fs=10):
    """Axis of revolution as a dashed red line from p to q (2D)."""
    ax.plot([p[0], q[0]], [p[1], q[1]], ls=(0, (6, 4)), color=AXC, lw=1.8, zorder=6)
    if label:
        ax.text(lpos[0], lpos[1], label, color=AXC, fontsize=fs, ha=ha, va=va, zorder=7,
                bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.85))


def axis3(ax, p, q):
    """Axis of revolution in 3D (math coords), dashed red."""
    plot3(ax, [p[0], q[0]], [p[1], q[1]], [p[2], q[2]], color=AXC, lw=1.6, ls=(0, (6, 4)), zorder=9)


def text3(ax, p, s, fs=11, **kw):
    ax.text(*P3(*p), s, fontsize=fs, **kw)


def radius3(ax, s0, R0, axis="x", k=0.0, ang=np.pi / 2, c="k"):
    """Segment from the axis to the rim of the disc at angle ang (math coords)."""
    if axis == "x":
        a = (s0, k, 0); b = (s0, k + R0 * np.cos(ang), R0 * np.sin(ang))
    else:
        a = (k, s0, 0); b = (k + R0 * np.cos(ang), s0, R0 * np.sin(ang))
    plot3(ax, [a[0], b[0]], [a[1], b[1]], [a[2], b[2]], color=c, lw=1.5, zorder=10)
    return a, b


def zoom3(ax, z=1.3):
    xl, yl, zl = ax.get_xlim(), ax.get_ylim(), ax.get_zlim()
    ax.set_box_aspect((xl[1] - xl[0], yl[1] - yl[0], zl[1] - zl[0]), zoom=z)


def lab3(ax, p, s, fs=12, c="k"):
    """Label in 3D on a white background, drawn on top."""
    t = ax.text(*P3(*p), s, fontsize=fs, color=c, ha="center", va="center", zorder=50,
                bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.85))
    t.set_zorder(50)
    return t


def region3(ax, pts, fc=LIGHTGREEN, ec=GREEN):
    poly3(ax, pts, fc=fc, ec=ec, alpha=0.75, lw=1.4, zorder=3)

# ======================= Lesson 9 =======================

# p09_region1: y = sqrt(x) on [0, 4], strip at x = 2.5, radius R = sqrt(x), axis = x-axis
def p09_region1():
    fig, ax = plt.subplots(figsize=(3.6, 2.6))
    axes(ax, (-0.3, 5.0), (-0.6, 2.7), xticks=[1, 2, 3, 4], yticks=[1, 2])
    f = np.sqrt
    between(ax, f, lambda x: 0 * x, 0, 4)
    curve(ax, f, 0, 4.4)
    ax.plot([4, 4], [0, 2], color=BLUE, lw=1.2, ls=":")
    x0 = 2.5
    strip_x(ax, x0, f, lambda x: 0 * x, 0.22)
    bracket(ax, (x0 + 0.35, 0), (x0 + 0.35, f(x0)), r"$R=\sqrt{x}$", side=-1, off=0.62)
    dashed_axis(ax, (-0.3, 0), (4.95, 0))
    ax.text(4.3, 2.25, r"$y=\sqrt{x}$", color=BLUE, fontsize=11, ha="center")
    out(fig, "p09_region1")


def p09_solid1():
    fig, ax = ax3d(figsize=(4.6, 3.4), elev=20, azim=-60, box=(-0.3, 4.8, -2.2, 2.7, -2.2, 2.2))
    axes3d(ax, (-0.3, 4.9), (-0.2, 2.5))
    revolve(ax, np.sqrt, 0, 4, axis="x", rings=5)
    xs = np.linspace(0, 4, 100)
    region3(ax, [(0, 0, 0)] + [(v, np.sqrt(v), 0) for v in xs] + [(4, 0, 0)])
    disc3(ax, 2.5, np.sqrt(2.5), axis="x", w=0.16)
    a, b = radius3(ax, 2.5 + 0.09, np.sqrt(2.5), ang=0)
    lab3(ax, (2.2, 0.85, 0), "$R$", fs=13)
    axis3(ax, (-0.3, 0, 0), (4.6, 0, 0))
    text3(ax, (4.0, 2.25, 0), r"$y=\sqrt{x}$", fs=11, color=BLUE)
    zoom3(ax, 1.2)
    out(fig, "p09_solid1")


# p09_cone: y = x/2 on [0, 4] about the x-axis gives a cone with r = 2, h = 4
def p09_cone():
    fig, ax = ax3d(figsize=(4.4, 3.2), elev=20, azim=-60, box=(-0.3, 4.8, -2.2, 2.6, -2.2, 2.2))
    axes3d(ax, (-0.3, 4.9), (-0.2, 2.5))
    R = lambda v: v / 2
    revolve(ax, R, 0, 4, axis="x", rings=5)
    region3(ax, [(0, 0, 0), (4, 2, 0), (4, 0, 0)])
    disc3(ax, 2.6, R(2.6), axis="x", w=0.16)
    radius3(ax, 2.6 + 0.09, R(2.6), ang=0)
    lab3(ax, (2.25, 0.62, 0), "$R$", fs=12)
    axis3(ax, (-0.3, 0, 0), (4.8, 0, 0))
    text3(ax, (3.2, 2.15, 0), r"$y=\frac{r}{h}x$", fs=11, color=BLUE)
    text3(ax, (4.15, 1.0, 0), "$r$", fs=12, color=GREEN)
    zoom3(ax, 1.2)
    out(fig, "p09_cone")


# p09_yregion: region between x = sqrt(y) (y = x^2), the y-axis, and y = 4; axis = y-axis
def p09_yregion():
    fig, ax = plt.subplots(figsize=(2.9, 3.1))
    axes(ax, (-0.6, 3.0), (-0.4, 4.9), xticks=[1, 2], yticks=[1, 2, 3, 4])
    g = np.sqrt
    betweeny(ax, g, lambda y: 0 * y, 0, 4)
    curve(ax, lambda x: x ** 2, 0, 2.15)
    ax.plot([0, 2], [4, 4], color=BLUE, lw=1.4)
    y0 = 2.5
    strip_y(ax, y0, g, lambda y: 0 * y, 0.2)
    bracket(ax, (0, y0), (g(y0), y0), r"$R=\sqrt{y}$", side=1, off=0.4)
    dashed_axis(ax, (0, -0.4), (0, 4.85))
    ax.text(2.2, 3.3, "$y=x^2$\n" + r"($x=\sqrt{y}$)", color=BLUE, fontsize=10, ha="left", va="center")
    ax.text(1.0, 4.15, "$y=4$", color=BLUE, fontsize=10, ha="center", va="bottom")
    out(fig, "p09_yregion")


def p09_ysolid():
    fig, ax = ax3d(figsize=(4.0, 3.6), elev=18, azim=-62, box=(-2.3, 2.6, -0.3, 4.9, -2.3, 2.3))
    axes3d(ax, (-0.3, 2.6), (-0.3, 4.9))
    g = np.sqrt
    revolve(ax, g, 0, 4, axis="y", rings=5)
    ys = np.linspace(0, 4, 100)
    region3(ax, [(g(v), v, 0) for v in ys] + [(0, 4, 0), (0, 0, 0)])
    disc3(ax, 2.5, g(2.5), axis="y", w=0.16)
    radius3(ax, 2.5 + 0.09, g(2.5), axis="y", ang=0)
    lab3(ax, (0.8, 2.95, 0), "$R$", fs=12)
    axis3(ax, (0, -0.3, 0), (0, 4.8, 0))
    zoom3(ax, 1.2)
    out(fig, "p09_ysolid")

# ======================= Lesson 10 =======================

# p10_region1: region between y = x^2 and y = 4, about y = 4; strip at x = 1, R = 4 - x^2
def p10_region1():
    fig, ax = plt.subplots(figsize=(3.3, 2.9))
    axes(ax, (-2.7, 2.9), (-0.5, 5.2), xticks=[-2, -1, 1, 2], yticks=[1, 2, 3])
    f = lambda x: x ** 2
    four = lambda x: 4 + 0 * x
    between(ax, four, f, -2, 2)
    curve(ax, f, -2.2, 2.2)
    x0 = 1.2
    strip_x(ax, x0, four, f, 0.2)
    bracket(ax, (x0 - 0.33, f(x0)), (x0 - 0.33, 4), "", side=1)
    # label left of the y-axis, above the tick number 3, with a thin leader to the arrow
    ax.text(-0.93, 3.5, "$R=4-x^2$", fontsize=10, ha="center", va="center", zorder=8,
            bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9))
    ax.plot([-0.2, x0 - 0.36], [3.5, 3.3], color="k", lw=0.7, zorder=7)
    dashed_axis(ax, (-2.7, 4), (2.85, 4), label="axis $y=4$", lpos=(-1.0, 4.12), ha="center")
    ax.text(-1.95, 2.0, "$y=x^2$", color=BLUE, fontsize=10, ha="right")
    out(fig, "p10_region1")


def p10_solid1():
    # Show only the back half of the solid (the half behind the region), so the region, the axis y = 4
    # and the one disc stay clear; the disc itself is drawn whole.
    fig, ax = ax3d(figsize=(4.4, 3.8), elev=26, azim=-58, box=(-2.7, 2.9, -0.4, 8.3, -4.1, 4.1))
    axes3d(ax, (-2.7, 2.9), (-0.4, 8.6))
    R = lambda v: 4 - v ** 2
    revolve(ax, R, -2, 2, axis="x", k=4, rings=7, alpha=0.3, theta=(0, np.pi))
    xs = np.linspace(-2, 2, 120)
    region3(ax, [(v, v ** 2, 0) for v in xs])
    disc3(ax, 1.2, R(1.2), axis="x", k=4, w=0.12, alpha=0.85)
    radius3(ax, 1.2 + 0.07, R(1.2), axis="x", k=4, ang=np.pi)
    lab3(ax, (1.65, 2.75, 0), "$R$", fs=12)
    axis3(ax, (-2.7, 4, 0), (2.9, 4, 0))
    lab3(ax, (-2.3, 4.6, 0), "$y=4$", fs=11, c=RED)
    zoom3(ax, 1.15)
    text3(ax, (0.2, -1.6, 0), "back half of the solid shown", fs=9.5, color=GRAY, ha="center", va="center")
    out(fig, "p10_solid1")


# p10_two: left y = x^2 - 1 and y = -1 on [0, 2] about y = -1; right y = sqrt(x), y = 2, x = 0 about y = 2
def p10_two():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(5.6, 2.6))
    axes(a1, (-0.5, 2.7), (-1.6, 3.6), xticks=[1, 2], yticks=[1, 2, 3])
    f = lambda x: x ** 2 - 1
    m1 = lambda x: -1 + 0 * x
    between(a1, f, m1, 0, 2)
    curve(a1, f, -0.3, 2.15)
    a1.plot([2, 2], [-1, 3], color=BLUE, lw=1.2)
    strip_x(a1, 1.55, f, m1, 0.16)
    bracket(a1, (1.27, -1), (1.27, f(1.55)), "", side=1)
    a1.text(0.72, 0.55, "$R=x^2$", fontsize=10, ha="center", va="center",
            bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9), zorder=8)
    dashed_axis(a1, (-0.5, -1), (2.65, -1), label="axis $y=-1$", lpos=(0.05, -1.12), ha="left", va="top")
    a1.text(0.95, 1.7, "$y=x^2-1$", color=BLUE, fontsize=10, ha="right")
    a1.set_title("Example 10.2", fontsize=10, pad=20)
    for lab in a1.get_xticklabels():
        lab.set_horizontalalignment("left")
        lab.set_bbox(dict(fc="white", ec="none", pad=0.3, alpha=0.9))
    axes(a2, (-0.5, 4.8), (-0.4, 2.7), xticks=[1, 2, 3, 4], yticks=[1, 2])
    g = np.sqrt
    two = lambda x: 2 + 0 * x
    between(a2, two, g, 0, 4)
    curve(a2, g, 0, 4.6)
    x0 = 2.2
    strip_x(a2, x0, two, g, 0.18)
    bracket(a2, (x0 - 0.3, g(x0)), (x0 - 0.3, 2), r"$R=2-\sqrt{x}$", side=1, off=0.78)
    dashed_axis(a2, (0, 2), (4.75, 2), label="axis $y=2$", lpos=(2.1, 2.12), ha="left")
    a2.text(3.4, 1.45, r"$y=\sqrt{x}$", color=BLUE, fontsize=10, ha="left", va="top")
    a2.set_title("Example 10.3", fontsize=10, pad=20)
    fig.tight_layout(w_pad=2.0)
    out(fig, "p10_two")


# p10_region5: region under y = x^2 on [0, 1] (bounded by y = 0 and x = 1), about x = 1
def p10_region5():
    fig, ax = plt.subplots(figsize=(3.2, 2.8))
    axes(ax, (-0.3, 2.0), (-0.25, 1.35), xticks=[0.5, 1], yticks=[0.5, 1])
    ax.set_xticklabels(["0.5", "1"]); ax.set_yticklabels(["0.5", "1"])
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_fontsize(10)
    g = np.sqrt
    one = lambda y: 1 + 0 * y
    betweeny(ax, one, g, 0, 1)
    curve(ax, lambda x: x ** 2, 0, 1.12)
    y0 = 0.3
    strip_y(ax, y0, one, g, 0.06)
    yb = y0 + 0.1
    bracket(ax, (g(y0), yb), (1, yb), "", side=1)
    ax.text(1.45, 0.62, r"$R=1-\sqrt{y}$", fontsize=10, ha="center", va="center",
            bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.9), zorder=8)
    ax.annotate("", xy=(0.86, yb + 0.02), xytext=(1.3, 0.57),
                arrowprops=dict(arrowstyle="-", color="k", lw=0.8), zorder=8)
    dashed_axis(ax, (1, -0.02), (1, 1.32), label="axis $x=1$", lpos=(1.05, 1.2), ha="left")
    ax.text(0.42, 0.85, "$y=x^2$\n" + r"($x=\sqrt{y}$)", color=BLUE, fontsize=10, ha="center", va="center")
    out(fig, "p10_region5")


def p10_solid5():
    fig, ax = ax3d(figsize=(4.0, 3.2), elev=22, azim=-62, box=(-0.25, 2.3, -0.2, 1.35, -1.15, 1.15))
    axes3d(ax, (-0.25, 2.4), (-0.2, 1.4))
    R = lambda v: 1 - np.sqrt(v)
    revolve(ax, R, 0, 1, axis="y", k=1, rings=6)
    ys = np.linspace(0, 1, 100)
    region3(ax, [(np.sqrt(v), v, 0) for v in ys] + [(1, 0, 0)])
    y0 = 0.3
    disc3(ax, y0, R(y0), axis="y", k=1, w=0.035)
    radius3(ax, y0 + 0.02, R(y0), axis="y", k=1, ang=0)
    lab3(ax, (1.62, 0.42, 0), "$R$", fs=12)
    axis3(ax, (1, -0.2, 0), (1, 1.3, 0))
    text3(ax, (1.05, 1.36, 0), "$x=1$", fs=11, color=RED)
    zoom3(ax, 1.3)
    out(fig, "p10_solid5")


# p10_touch: region bounded by y = sqrt(x), y = 0, x = 4. Left: about x = 4 (touches, disc). Right: about y = 2 (gap, washer)
def p10_touch():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(5.8, 2.5))
    g = np.sqrt
    z = lambda x: 0 * x
    for a in (a1, a2):
        axes(a, (-0.4, 5.3), (-0.4, 2.7), xticks=[1, 2, 3, 4], yticks=[1, 2])
        between(a, g, z, 0, 4)
        curve(a, g, 0, 4.4)
        a.plot([4, 4], [0, 2], color=BLUE, lw=1.3)
    # left: about x = 4, horizontal strip from x = y^2 to 4
    y0 = 1.1
    strip_y(a1, y0, lambda y: 4 + 0 * y, lambda y: y ** 2, 0.14)
    bracket(a1, (y0 ** 2, y0 - 0.3), (4, y0 - 0.3), "$R=4-y^2$", side=-1, off=0.28)
    dashed_axis(a1, (4, 0), (4, 2.65), label="axis $x=4$", lpos=(4.1, 2.45), ha="left")
    a1.set_title("About $x=4$: touches, a disc", fontsize=10, pad=22)
    # right: about y = 2, vertical strip leaves a gap below y = 2
    x0 = 1.5
    strip_x(a2, x0, g, z, 0.18)
    dashed_axis(a2, (0, 2), (5.25, 2), label="axis $y=2$", lpos=(2.3, 2.12), ha="left")
    a2.annotate("", xy=(x0, 2), xytext=(x0, g(x0)), arrowprops=dict(arrowstyle="<->", color=RED, lw=1.2), zorder=8)
    a2.text(x0 + 0.15, (2 + g(x0)) / 2 + 0.05, "gap", color=RED, fontsize=10, ha="left", va="center",
            bbox=dict(fc="white", ec="none", pad=0.5, alpha=0.9), zorder=8)
    a2.set_title("About $y=2$: a gap, a washer", fontsize=10, pad=22)
    fig.tight_layout(w_pad=2.0)
    out(fig, "p10_touch")


if __name__ == "__main__":
    import sys as _s
    names = _s.argv[1:]
    for nm, fn in list(globals().items()):
        if nm.startswith(("p09_", "p10_")) and callable(fn) and (not names or nm in names):
            fn()
