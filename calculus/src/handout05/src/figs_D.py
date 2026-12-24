import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
from matplotlib.patches import Rectangle, Polygon, FancyArrowPatch


def done(fig, name):
    fig.patch.set_alpha(0)
    for a in fig.axes:
        a.patch.set_alpha(0)
    fig.savefig(ROOT + '/preview/prevD_' + name + ".png", dpi=110, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


def arrow(ax, p, q, c="k", lw=1.4, style="-|>", ms=12):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=ms, color=c, lw=lw, zorder=6))


def dim(ax, p, q, c=GRAY):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle="<|-|>", mutation_scale=9, color=c, lw=1.0, zorder=4))


def blank(ax):
    ax.set_aspect("equal")
    ax.axis("off")


# ---------------- m10_river ----------------
fig, ax = plt.subplots(figsize=(2.5, 2.05))
ax.add_patch(Rectangle((-1.2, 4.2), 10.4, 1.6, fc="#dbe8f6", ec="none", zorder=1))
xs = np.linspace(-1.2, 9.2, 200)
for yy in (4.75, 5.35):
    ax.plot(xs, yy + 0.08 * np.sin(3 * xs), color=BLUE, lw=0.8, zorder=2)
ax.plot([-1.2, 9.2], [4.2, 4.2], color=BLUE, lw=1.4, zorder=2)
ax.text(4, 5.95, "river", fontsize=11, ha="center", va="bottom", color=BLUE, style="italic")
ax.add_patch(Rectangle((0, 0), 8, 4.2, fc="#eaf7ef", ec="none", zorder=1))
ax.plot([0, 0, 8, 8], [4.2, 0, 0, 4.2], color=GREEN, lw=3, zorder=3, solid_joinstyle="miter")
ax.plot([0, 8], [4.2, 4.2], color=GRAY, lw=1.2, ls=(0, (4, 3)), zorder=3)
ax.text(4, 3.75, "no fence", fontsize=10, ha="center", va="top", color=GRAY)
ax.text(-0.35, 2.1, "$x$", fontsize=14, ha="right", va="center")
ax.text(8.35, 2.1, "$x$", fontsize=14, ha="left", va="center")
ax.text(4, -0.35, "$y$", fontsize=14, ha="center", va="top")
ax.text(4, 1.9, "field", fontsize=11, ha="center", va="center", color=GREEN)
ax.set_xlim(-1.6, 9.6); ax.set_ylim(-1.4, 6.8)
blank(ax)
done(fig, "m10_river")

# ---------------- m11_box ----------------
fig, (a1, a2) = plt.subplots(1, 2, figsize=(5.6, 2.6), gridspec_kw={"width_ratios": [1, 1.15]})
S, c = 12, 2
a1.add_patch(Rectangle((0, 0), S, S, fc="#eef4fb", ec="k", lw=1.4, zorder=1))
for (px, py) in [(0, 0), (S - c, 0), (0, S - c), (S - c, S - c)]:
    a1.add_patch(Rectangle((px, py), c, c, fc="#f6d5cf", ec=RED, lw=1.2, hatch="////", zorder=2))
for v in (c, S - c):
    a1.plot([v, v], [c, S - c], color=GRAY, lw=1.0, ls=(0, (4, 3)), zorder=3)
    a1.plot([c, S - c], [v, v], color=GRAY, lw=1.0, ls=(0, (4, 3)), zorder=3)
a1.text(c / 2, S + 0.35, "$x$", fontsize=12, ha="center", va="bottom", color=RED)
a1.text(S + 0.35, S - c / 2, "$x$", fontsize=12, ha="left", va="center", color=RED)
dim(a1, (c, -1.0), (S - c, -1.0)); a1.text(S / 2, -1.3, "$12-2x$", fontsize=11, ha="center", va="top")
dim(a1, (-1.0, 0), (-1.0, S)); a1.text(-1.3, S / 2, "12 in", fontsize=10, ha="right", va="center")
a1.text(S / 2, S / 2, "fold up\nthe sides", fontsize=9.5, ha="center", va="center", color=GRAY)
a1.set_xlim(-4.6, 14.2); a1.set_ylim(-3.6, 14.4)
blank(a1)
# oblique box: base w x w, height h
w, h, dx, dy = 8, 3.2, 3.2, 2.2
A = np.array
P = {"a": A([0, 0]), "b": A([w, 0]), "c": A([w + dx, dy]), "d": A([dx, dy])}
up = A([0, h])
face = lambda pts, fc: a2.add_patch(Polygon(pts, closed=True, fc=fc, ec="k", lw=1.2, zorder=2))
face([P["d"], P["c"], P["c"] + up, P["d"] + up], "#dde6ef")      # back
face([P["a"], P["d"], P["d"] + up, P["a"] + up], "#cfdbe8")      # left
face([P["b"], P["c"], P["c"] + up, P["b"] + up], "#c3d3e3")      # right
face([P["a"], P["b"], P["b"] + up, P["a"] + up], "#eef4fb")      # front
dim(a2, (-0.0, -0.8), (w, -0.8)); a2.text(w / 2, -1.1, "$12-2x$", fontsize=11, ha="center", va="top")
dim(a2, (w + 0.9, -0.3), (w + dx + 0.9, dy - 0.3)); a2.text(w + dx / 2 + 1.9, dy / 2 - 1.0, "$12-2x$", fontsize=11, ha="left", va="center")
dim(a2, (-0.8, 0), (-0.8, h)); a2.text(-1.1, h / 2, "$x$", fontsize=12, ha="right", va="center", color=RED)
a2.text((w + dx) / 2, h + dy + 0.5, "open top", fontsize=10, ha="center", va="bottom", color=GRAY)
a2.set_xlim(-2.6, w + dx + 5.6); a2.set_ylim(-3.4, h + dy + 2.0)
blank(a2)
fig.subplots_adjust(wspace=0.05)
done(fig, "m11_box")

# ---------------- m11_closest ----------------
fig, ax = plt.subplots(figsize=(2.7, 1.95))
axes(ax, (-0.4, 6.2), (-0.5, 2.8), xticks=[1, 2, 3, 4, 5], yticks=[1, 2])
curve(ax, np.sqrt, 0, 6.2)
ax.text(5.3, np.sqrt(5.3) + 0.15, r"$y=\sqrt{x}$", fontsize=11, ha="center", va="bottom", color=BLUE)
qx, qy = 2.5, np.sqrt(2.5)
ax.plot([3, qx], [0, qy], color=RED, lw=1.6, ls=(0, (4, 2.5)), zorder=4)
closedpt(ax, 3, 0, RED)
closedpt(ax, qx, qy, BLUE)
ax.text(3.15, 0.12, "$(3, 0)$", fontsize=10, ha="left", va="bottom", color=RED)
ax.text(2.25, 0.95, "closest\npoint", fontsize=10, ha="right", va="top", color=BLUE, linespacing=1.0)
ax.plot([2.2, 2.42], [0.98, 1.42], color=BLUE, lw=0.8, zorder=4)
ax.text(2.95, 0.85, "$d$", fontsize=12, ha="left", va="center", color=RED)
done(fig, "m11_closest")

# ---------------- m11_parab ----------------
fig, ax = plt.subplots(figsize=(2.4, 2.25))
axes(ax, (-4.4, 4.4), (-1.2, 14.2), xticks=[], yticks=[])
f = lambda x: 12 - x ** 2
ax.add_patch(Rectangle((-2, 0), 4, 8, fc="#eef4fb", ec=GREEN, lw=2.0, zorder=2))
curve(ax, f, -3.6, 3.6)
closedpt(ax, 2, 8, GREEN); closedpt(ax, -2, 8, GREEN)
ax.text(2.25, 8.4, "$(x,\\ 12-x^2)$", fontsize=10.5, ha="left", va="bottom", color=GREEN)
ax.text(2, -0.4, "$x$", fontsize=12, ha="center", va="top")
ax.text(-2, -0.4, "$-x$", fontsize=12, ha="center", va="top")
ax.plot([2, 2], [-0.15, 0.15], color="k", lw=1)
ax.plot([-2, -2], [-0.15, 0.15], color="k", lw=1)
ax.text(3.55, 3.4, "$y=12-x^2$", fontsize=10.5, ha="left", va="center", color=BLUE)
ax.text(0.6, 4.0, "$A$", fontsize=13, ha="center", va="center", color=GREEN)
done(fig, "m11_parab")

# ---------------- m11_pipe ----------------
fig, ax = plt.subplots(figsize=(3.6, 1.65))
W, L, xp = 3.0, 10.0, 2.25
ax.add_patch(Rectangle((-1.0, 0), L + 2.0, W, fc="#dbe8f6", ec="none", zorder=1))
ax.plot([-1.0, L + 1.0], [0, 0], color=BLUE, lw=1.4, zorder=2)
ax.plot([-1.0, L + 1.0], [W, W], color=BLUE, lw=1.4, zorder=2)
ax.text(L - 1.0, W / 2, "river", fontsize=11, ha="center", va="center", color=BLUE, style="italic")
ax.plot([0, xp], [0, W], color=ORANGE, lw=2.6, zorder=4)
ax.plot([xp, L], [W, W], color=GREEN, lw=3.4, zorder=4)
ax.plot([0, 0], [0, W], color=GRAY, lw=1.0, ls=(0, (3, 3)), zorder=3)
for (px, py, lab, va) in [(0, 0, "A", "top"), (0, W, "O", "bottom"), (xp, W, "P", "bottom"), (L, W, "B", "bottom")]:
    closedpt(ax, px, py, "k")
    ax.text(px, py + (0.3 if va == "bottom" else -0.3), lab, fontsize=12, ha="center", va=va)
ax.text(-0.25, W / 2, "300 m", fontsize=10, ha="right", va="center")
dim(ax, (0, W + 1.45), (xp, W + 1.45)); ax.text(xp / 2, W + 1.65, "$x$", fontsize=12, ha="center", va="bottom")
dim(ax, (xp, W + 1.45), (L, W + 1.45)); ax.text((xp + L) / 2, W + 1.65, "$1000-x$", fontsize=11, ha="center", va="bottom")
ax.text(1.55, 1.0, "under water", fontsize=9.5, ha="left", va="center", color=ORANGE)
ax.text((xp + L) / 2, W + 0.3, "on land", fontsize=9.5, ha="center", va="bottom", color=GREEN)
ax.text(L / 2, -0.35, "south bank", fontsize=9.5, ha="center", va="top", color=GRAY)
ax.set_xlim(-2.2, L + 1.2); ax.set_ylim(-1.0, W + 2.6)
blank(ax)
done(fig, "m11_pipe")

# ---------------- m12_ellipse ----------------
fig, ax = plt.subplots(figsize=(2.5, 2.5))
axes(ax, (-3.7, 3.7), (-3.0, 3.0), xticks=[], yticks=[])
th = np.linspace(0, 2 * np.pi, 800)
# x^2 + xy + y^2 = 3: rotate by 45 deg; u=(x+y)/sqrt2, v=(y-x)/sqrt2: 1.5u^2 + 0.5v^2 = 3
u = np.sqrt(2) * np.cos(th); v = np.sqrt(6) * np.sin(th)
X = (u - v) / np.sqrt(2); Y = (u + v) / np.sqrt(2)
ax.plot(X, Y, color=BLUE, lw=2.2, zorder=3)
for (px, py) in [(1, -2), (-1, 2)]:
    ax.plot([px - 0.7, px + 0.7], [py, py], color=RED, lw=1.4, ls=(0, (4, 2)), zorder=4)
    closedpt(ax, px, py, RED)
for (px, py) in [(-2, 1), (2, -1)]:
    ax.plot([px, px], [py - 0.7, py + 0.7], color=GREEN, lw=1.4, ls=(0, (4, 2)), zorder=4)
    closedpt(ax, px, py, GREEN)
ax.text(-1.0, 2.25, "$(-1, 2)$", fontsize=11, ha="center", va="bottom", color=RED)
ax.text(1.0, -2.25, "$(1, {-2})$", fontsize=11, ha="center", va="top", color=RED)
ax.text(-2.35, 1.0, "$(-2, 1)$", fontsize=11, ha="right", va="center", color=GREEN)
ax.text(2.35, -1.0, "$(2, {-1})$", fontsize=11, ha="left", va="center", color=GREEN)
done(fig, "m12_ellipse")

# ---------------- m12_cubic ----------------
fig, ax = plt.subplots(figsize=(2.7, 2.3))
axes(ax, (-2.8, 2.8), (-3.4, 3.4), xticks=[], yticks=[])
r0 = np.roots([1, 0, -3, 3]); r0 = float(np.real(r0[np.isreal(r0)][0]))
xx = r0 + (2.35 - r0) * np.linspace(0, 1, 1200) ** 2
yy = np.sqrt(np.maximum(xx ** 3 - 3 * xx + 3, 0))
ax.plot(np.r_[xx[::-1], xx], np.r_[yy[::-1], -yy], color=BLUE, lw=2.2, zorder=3)
s5 = np.sqrt(5)
for (px, py, c) in [(1, 1, GREEN), (1, -1, RED), (-1, s5, RED), (-1, -s5, GREEN)]:
    ax.plot([px - 0.55, px + 0.55], [py, py], color=c, lw=1.3, ls=(0, (4, 2)), zorder=4)
    closedpt(ax, px, py, c)
ax.text(1.65, 0.95, "min", fontsize=11, ha="left", va="center", color=GREEN)
ax.text(1.65, -0.95, "max", fontsize=11, ha="left", va="center", color=RED)
ax.text(-1.0, s5 + 0.25, "max", fontsize=11, ha="center", va="bottom", color=RED)
ax.text(-1.0, -s5 - 0.25, "min", fontsize=11, ha="center", va="top", color=GREEN)
done(fig, "m12_cubic")
print("ok")
