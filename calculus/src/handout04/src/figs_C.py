import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
try:
    from figlib import *
except SyntaxError:
    # the shared figlib.py has an empty save() body; load a patched copy in memory
    _src = open(ROOT + '/src/figlib.py').read().replace(
        'def save(fig, name):\nfrom', 'def save(fig, name):\n    fig.savefig(OUT + name + ".svg", bbox_inches="tight", pad_inches=0.05)\n    plt.close(fig)\n\nfrom')
    exec(compile(_src, 'figlib_patched', 'exec'))
from matplotlib.patches import Circle, Polygon, Rectangle, Ellipse, Arc, FancyArrowPatch


def done(fig, name):
    fig.patch.set_alpha(0)
    for a in fig.axes:
        a.patch.set_alpha(0)
    fig.savefig(ROOT + '/preview/prevC_' + name + ".png", dpi=110, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


def arrow(ax, p, q, c="k", lw=1.4, style="-|>", ms=12):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=ms, color=c, lw=lw, zorder=6))


def dim(ax, p, q, c=GRAY):
    """two-headed dimension arrow"""
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="<|-|>", mutation_scale=9, color=c, lw=1.0, zorder=4))


def blank(ax):
    ax.set_aspect("equal")
    ax.axis("off")


# ---------------- k06_ripple ----------------
fig, ax = plt.subplots(figsize=(2.1, 2.0))
ax.add_patch(Circle((0, 0), 1.0, fc="#dbe8f6", ec=BLUE, lw=2.2, zorder=2))
ax.add_patch(Circle((0, 0), 1.28, fc="none", ec=BLUE, lw=1.0, ls=(0, (4, 3)), zorder=2))
ax.plot([0], [0], "o", color="k", ms=4, zorder=5)
a = np.radians(35)
ax.plot([0, np.cos(a)], [0, np.sin(a)], color="k", lw=1.4, zorder=4)
ax.text(0.22, 0.50, "$r$", fontsize=14, ha="center", va="center")
arrow(ax, (1.04 * np.cos(a), 1.04 * np.sin(a)), (1.5 * np.cos(a), 1.5 * np.sin(a)), c=RED)
ax.text(1.55 * np.cos(a) + 0.05, 1.55 * np.sin(a) + 0.08, r"$\dfrac{dr}{dt}$", fontsize=14, color=RED, ha="left", va="bottom")
ax.text(0, -0.5, "$A$", fontsize=14, ha="center", va="center", color=BLUE)
ax.text(0, -1.45, "later", fontsize=10, ha="center", va="top", color=GRAY)
ax.set_xlim(-1.5, 2.0); ax.set_ylim(-1.7, 1.75)
blank(ax)
done(fig, "k06_ripple")

# ---------------- k07_ladder ----------------
fig, ax = plt.subplots(figsize=(2.2, 2.6))
ax.plot([0, 0], [0, 13.5], color="k", lw=2)
for yy in np.arange(0.5, 13.5, 1.0):
    ax.plot([-0.55, 0], [yy - 0.45, yy], color=GRAY, lw=0.8)
ax.plot([0, 8.5], [0, 0], color="k", lw=2)
for xx in np.arange(0.5, 8.5, 1.0):
    ax.plot([xx - 0.45, xx], [-0.55, 0], color=GRAY, lw=0.8)
ax.plot([5, 0], [0, 12], color=ORANGE, lw=4, solid_capstyle="round", zorder=3)
ax.text(3.0, 6.8, "13 ft", fontsize=12, ha="left", va="center", color=ORANGE)
dim(ax, (0, -1.4), (5, -1.4)); ax.text(2.5, -1.65, "$x$", fontsize=14, ha="center", va="top")
dim(ax, (-1.3, 0), (-1.3, 12)); ax.text(-1.55, 6, "$y$", fontsize=14, ha="right", va="center")
arrow(ax, (5.7, 0.55), (8.0, 0.55), c=RED)
ax.text(7.0, 1.5, r"$\dfrac{dx}{dt}$", fontsize=13, color=RED, ha="center", va="bottom")
arrow(ax, (1.5, 12.3), (1.5, 10.2), c=RED)
ax.text(1.85, 11.3, r"$\dfrac{dy}{dt}$", fontsize=13, color=RED, ha="left", va="center")
ax.set_xlim(-2.6, 8.8); ax.set_ylim(-3.0, 13.8)
blank(ax)
done(fig, "k07_ladder")

# ---------------- k07_cars ----------------
fig, ax = plt.subplots(figsize=(2.5, 2.4))
ax.plot([-1, 5.2], [0, 0], color=GRAY, lw=6, alpha=0.35, solid_capstyle="butt")
ax.plot([0, 0], [-1, 5.2], color=GRAY, lw=6, alpha=0.35, solid_capstyle="butt")
ax.plot([0, 3], [0, 0], color="k", lw=1.2)
ax.plot([0, 0], [0, 4], color="k", lw=1.2)
ax.plot([3, 0], [0, 4], color=BLUE, lw=1.8, ls=(0, (5, 3)))
ax.add_patch(Rectangle((0, 0), 0.3, 0.3, fc="none", ec="k", lw=0.8))
ax.add_patch(Rectangle((2.75, -0.2), 0.5, 0.4, fc=RED, ec="k", lw=0.8, zorder=5))
ax.add_patch(Rectangle((-0.2, 3.75), 0.4, 0.5, fc=GREEN, ec="k", lw=0.8, zorder=5))
ax.text(3.45, 0.22, "A", fontsize=12, ha="left", va="bottom", color=RED)
ax.text(-0.4, 4.0, "B", fontsize=12, ha="right", va="center", color=GREEN)
arrow(ax, (3.35, 0), (4.6, 0), c=RED)
arrow(ax, (0, 4.35), (0, 5.4), c=GREEN)
dim(ax, (0, -0.65), (3, -0.65)); ax.text(1.5, -0.85, "$x$", fontsize=14, ha="center", va="top")
dim(ax, (-0.65, 0), (-0.65, 3.6)); ax.text(-0.85, 1.8, "$y$", fontsize=14, ha="right", va="center")
ax.text(1.75, 2.25, "$z$", fontsize=14, ha="left", va="bottom", color=BLUE)
ax.text(4.55, -0.25, "east", fontsize=10, ha="center", va="top", color=GRAY)
ax.text(0.25, 5.2, "north", fontsize=10, ha="left", va="center", color=GRAY)
ax.set_xlim(-1.4, 5.2); ax.set_ylim(-1.5, 5.6)
blank(ax)
done(fig, "k07_cars")

# ---------------- k07_shadow ----------------
fig, ax = plt.subplots(figsize=(3.4, 2.3))
tip = 5 + 10 / 3
ax.add_patch(Polygon([(0, 0), (0, 15), (tip, 0)], closed=True, fc="#eef4fb", ec="none", zorder=1))
ax.add_patch(Polygon([(5, 0), (5, 6), (tip, 0)], closed=True, fc="#cfe0f3", ec="none", zorder=1))
ax.plot([-1, 10.5], [0, 0], color="k", lw=1.6)
ax.plot([0, 0], [0, 15], color="k", lw=3)
ax.plot([0], [15], "o", color=ORANGE, ms=10, zorder=5)
ax.plot([0, tip], [15, 0], color=ORANGE, lw=1.2, ls=(0, (5, 3)))
ax.text(0.45, 15.3, "light", fontsize=10, ha="left", va="bottom", color=GRAY)
ax.plot([5, 5], [0, 6], color=GREEN, lw=4, solid_capstyle="round", zorder=4)
ax.text(-0.45, 7.5, "15 ft", fontsize=11, ha="right", va="center")
ax.text(4.7, 2.6, "6 ft", fontsize=11, ha="right", va="center", color=GREEN)
dim(ax, (0, -1.4), (5, -1.4)); ax.text(2.5, -1.8, "$x$", fontsize=14, ha="center", va="top")
dim(ax, (5, -1.4), (tip, -1.4)); ax.text((5 + tip) / 2, -1.8, "$s$", fontsize=14, ha="center", va="top")
ax.plot([5, 5], [-0.3, -2.0], color=GRAY, lw=0.6)
ax.plot([tip, tip], [-0.3, -2.0], color=GRAY, lw=0.6)
ax.plot([0, 0], [-0.3, -2.0], color=GRAY, lw=0.6)
ax.text(tip + 0.3, 0.6, "tip", fontsize=10, ha="left", va="bottom", color=GRAY)
arrow(ax, (5.6, 8.0), (7.4, 8.0), c=RED)
ax.text(6.5, 8.6, r"$\dfrac{dx}{dt}$", fontsize=13, color=RED, ha="center", va="bottom")
ax.set_xlim(-2.4, 10.6); ax.set_ylim(-3.2, 16)
ax.set_aspect(0.55); ax.axis("off")
done(fig, "k07_shadow")

# ---------------- k08_cone ----------------
fig, ax = plt.subplots(figsize=(2.1, 2.4))
R, H, h = 1.0, 3.0, 1.8
r = R / H * h
ax.add_patch(Polygon([(0, 0), (-r, h), (r, h)], closed=True, fc="#cfe0f3", ec="none", zorder=1))
ax.add_patch(Ellipse((0, h), 2 * r, 0.18, fc="#b5cfec", ec=BLUE, lw=1.0, zorder=2))
ax.plot([0, -R], [0, H], color="k", lw=1.8, zorder=3)
ax.plot([0, R], [0, H], color="k", lw=1.8, zorder=3)
ax.add_patch(Ellipse((0, H), 2 * R, 0.28, fc="none", ec="k", lw=1.6, zorder=3))
ax.plot([0, 0], [0, H], color=GRAY, lw=0.8, ls=(0, (4, 3)), zorder=2)
# R on top, r on the water surface (labels above their lines)
dim(ax, (0, H + 0.32), (R, H + 0.32), c="k"); ax.text(R / 2, H + 0.42, "$R$", fontsize=14, ha="center", va="bottom")
ax.plot([0, r], [h, h], color="k", lw=1.0, zorder=4)
ax.text(r / 2 + 0.02, h + 0.2, "$r$", fontsize=14, ha="center", va="bottom")
# H on the right, h on the left
dim(ax, (R + 0.35, 0), (R + 0.35, H), c="k"); ax.text(R + 0.5, H / 2, "$H$", fontsize=14, ha="left", va="center")
ax.plot([R + 0.1, R + 0.45], [H, H], color=GRAY, lw=0.6)
ax.plot([0.1, R + 0.45], [0, 0], color=GRAY, lw=0.6)
dim(ax, (-R - 0.2, 0), (-R - 0.2, h), c=BLUE); ax.text(-R - 0.35, h / 2, "$h$", fontsize=14, ha="right", va="center", color=BLUE)
ax.plot([-r - 0.1, -R - 0.3], [h, h], color=GRAY, lw=0.6)
ax.plot([-0.1, -R - 0.3], [0, 0], color=GRAY, lw=0.6)
ax.set_xlim(-1.75, 1.85); ax.set_ylim(-0.2, 3.85)
blank(ax)
done(fig, "k08_cone")

# ---------------- k08_angle ----------------
fig, ax = plt.subplots(figsize=(2.5, 1.9))
d, hh = 4.0, 3.0
ax.plot([-0.6, 5.2], [0, 0], color="k", lw=1.6)
ax.plot([0, d], [0, hh], color=BLUE, lw=1.6)
ax.plot([d, d], [0, hh - 0.32], color=GRAY, lw=1.2, ls=(0, (4, 3)))
ax.add_patch(Rectangle((d - 0.22, 0), 0.22, 0.22, fc="none", ec="k", lw=0.8))
ax.add_patch(Circle((d, hh), 0.3, fc=RED, ec="k", lw=0.8, zorder=5))
ax.plot([d, d], [hh - 0.3, hh - 0.55], color="k", lw=0.8)
ax.plot([0], [0], "o", color="k", ms=6, zorder=5)
ax.text(0, -0.25, "observer", fontsize=10, ha="center", va="top", color=GRAY)
ax.add_patch(Arc((0, 0), 1.6, 1.6, theta1=0, theta2=np.degrees(np.arctan2(hh, d)), color="k", lw=1.0))
ax.text(1.0, 0.3, r"$\theta$", fontsize=14, ha="left", va="center")
ax.text(d + 0.2, hh / 2 - 0.2, "$h$", fontsize=14, ha="left", va="center")
dim(ax, (0, -1.0), (d, -1.0)); ax.text(d / 2, -1.12, "$d$", fontsize=14, ha="center", va="top")
ax.plot([d, d], [-0.15, -1.15], color=GRAY, lw=0.6)
arrow(ax, (d + 0.5, hh - 0.1), (d + 0.5, hh + 0.9), c=RED)
ax.text(d + 0.65, hh + 0.4, r"$\dfrac{dh}{dt}$", fontsize=13, color=RED, ha="left", va="center")
ax.set_xlim(-0.8, 5.8); ax.set_ylim(-1.65, 4.1)
blank(ax)
done(fig, "k08_angle")
