import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection
D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig")
plt.rcParams.update({"font.size": 13, "mathtext.fontset": "stix", "font.family": "STIXGeneral"})
COL = ["#4C78A8", "#F58518", "#54A24B"]

def plane_patch(ax, pts, color, alpha=0.32):
    poly = Poly3DCollection([pts], alpha=alpha, facecolor=color, edgecolor=color, linewidths=0.8)
    ax.add_collection3d(poly)

def solve_z(n, d, x, y):  # n.x = d -> z
    return (d - n[0]*x - n[1]*y) / n[2]

def setup(ax, lims, title):
    ax.set_xlim(*lims[0]); ax.set_ylim(*lims[1]); ax.set_zlim(*lims[2])
    ax.set_xlabel("$x$", labelpad=-8); ax.set_ylabel("$y$", labelpad=-8); ax.set_zlabel("$z$", labelpad=-8)
    ax.set_xticklabels([]); ax.set_yticklabels([]); ax.set_zticklabels([])
    ax.set_title(title, fontsize=14, pad=0)
    ax.set_box_aspect((1, 1, 0.85))

def rect_over_xy(n, d, xr, yr):
    xs = [xr[0], xr[1], xr[1], xr[0]]; ys = [yr[0], yr[0], yr[1], yr[1]]
    return [(x, y, solve_z(n, d, x, y)) for x, y in zip(xs, ys)]

fig = plt.figure(figsize=(10, 9.2))
# (a) one point: running example planes, near (1,2,3)
ax = fig.add_subplot(2, 2, 1, projection="3d")
planes = [((1, 1, 1), 6), ((2, -1, 1), 3), ((1, 2, -1), 2)]
xr, yr = (0, 2), (1, 3)
for (n, d), c in zip(planes, COL):
    plane_patch(ax, rect_over_xy(n, d, xr, yr), c)
ax.scatter([1], [2], [3], color="k", s=45, depthshade=False)
ax.text(1.05, 2.05, 3.5, "$(1,2,3)$", fontsize=13)
setup(ax, [xr, yr, (0, 6)], "(a) Exactly one solution")
ax.view_init(22, -60)
# (b) a common line (pages of a book) along the x-axis
ax = fig.add_subplot(2, 2, 2, projection="3d")
L = 1.6
for ang, c in zip([0, 60, 120], COL):
    a = np.deg2rad(ang)
    v = np.array([0, np.cos(a), np.sin(a)])
    pts = [(-L, *(-1.3 * v[1:])), (L, *(-1.3 * v[1:])), (L, *(1.3 * v[1:])), (-L, *(1.3 * v[1:]))]
    plane_patch(ax, pts, c)
ax.plot([-L, L], [0, 0], [0, 0], color="k", lw=2.5)
setup(ax, [(-L, L), (-1.3, 1.3), (-1.3, 1.3)], "(b) Infinitely many: a common line")
ax.view_init(18, -55)
# (c) tent / prism: no common point
ax = fig.add_subplot(2, 2, 3, projection="3d")
X = (-1.5, 1.5)
tri = [(-1, 0), (1, 0), (0, 2)]
ext = 0.45
def seg(p, q):
    p, q = np.array(p), np.array(q); d = q - p
    return p - ext * d, q + ext * d
for (p, q), c in zip([(tri[0], tri[1]), (tri[0], tri[2]), (tri[1], tri[2])], COL):
    a, b = seg(p, q)
    pts = [(X[0], *a), (X[1], *a), (X[1], *b), (X[0], *b)]
    plane_patch(ax, pts, c)
for p in tri:
    ax.plot(list(X), [p[0]] * 2, [p[1]] * 2, color="k", lw=1.8)
setup(ax, [X, (-1.6, 1.6), (-0.8, 2.8)], "(c) No solution: pairs meet, all three do not")
ax.view_init(12, -20)
# (d) two parallel planes
ax = fig.add_subplot(2, 2, 4, projection="3d")
for d0, c in zip([0, 1.4], COL[:2]):
    plane_patch(ax, [(-1, -1, d0), (1, -1, d0), (1, 1, d0), (-1, 1, d0)], c)
plane_patch(ax, [(-1, -1, -0.4), (1, 1, -0.4), (1, 1, 1.9), (-1, -1, 1.9)], COL[2])
setup(ax, [(-1, 1), (-1, 1), (-0.5, 2)], "(d) No solution: two parallel planes")
ax.view_init(15, -65)
plt.subplots_adjust(left=0.0, right=1.0, top=0.95, bottom=0.02, wspace=0.0, hspace=0.12)
fig.savefig(os.path.join(D, "planes.pdf"), bbox_inches="tight")

# Section 8: two planes meeting in a line
fig = plt.figure(figsize=(6.2, 5.2))
ax = fig.add_subplot(1, 1, 1, projection="3d")
t0, t1 = -1.6, 1.6
x2r = (-3.2, 1.2); x1r = (-0.5, 6.5)
# plane 1: x1 = 3 + 2 x3 (any x2)
pts = [(3 + 2 * t0, x2r[0], t0), (3 + 2 * t0, x2r[1], t0), (3 + 2 * t1, x2r[1], t1), (3 + 2 * t1, x2r[0], t1)]
plane_patch(ax, pts, COL[0])
# plane 2: x2 = -1 - x3 (any x1)
pts = [(x1r[0], -1 - t0, t0), (x1r[1], -1 - t0, t0), (x1r[1], -1 - t1, t1), (x1r[0], -1 - t1, t1)]
plane_patch(ax, pts, COL[1])
ts = np.linspace(t0, t1, 2)
ax.plot(3 + 2 * ts, -1 - ts, ts, color="k", lw=2.5)
for t in (-1, 0, 1):
    P = (3 + 2 * t, -1 - t, t)
    ax.scatter(*P, color="#E45756", s=40, depthshade=False)
    ax.text(P[0] - 0.2, P[1] - 0.3, P[2] + 0.45, f"$t={t}$", fontsize=13, color="#B22222")
ax.set_xlim(*x1r); ax.set_ylim(*x2r); ax.set_zlim(t0, t1)
ax.set_xlabel("$x_1$", labelpad=2); ax.set_ylabel("$x_2$", labelpad=2); ax.zaxis.set_rotate_label(False); ax.set_zlabel("$x_3$", labelpad=0, rotation=0)
ax.tick_params(labelsize=10)
ax.set_xticks([0, 2, 4, 6]); ax.set_yticks([-3, -2, -1, 0, 1]); ax.set_zticks([-1, 0, 1])
ax.view_init(22, -110)
fig.savefig(os.path.join(D, "line_of_solutions.pdf"), bbox_inches="tight")
print("figs ok")
