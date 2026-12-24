"""3D figures for Handout 5."""
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig")
from matplotlib import font_manager as _fm
_G = "/usr/share/texmf/fonts/opentype/public/tex-gyre/"
for _f in ["regular", "bold", "italic", "bolditalic"]:
    _fm.fontManager.addfont(_G + f"texgyrepagella-{_f}.otf")
plt.rcParams.update({"font.size": 13, "font.family": "TeX Gyre Pagella", "mathtext.fontset": "custom",
                     "mathtext.rm": "TeX Gyre Pagella", "mathtext.it": "TeX Gyre Pagella:italic",
                     "mathtext.bf": "TeX Gyre Pagella:bold", "pdf.fonttype": 42})
BLUE, ORANGE, GREEN, RED, PURPLE = "#4C78A8", "#F58518", "#54A24B", "#B71C1C", "#6A3D9A"


import subprocess, re

def save(fig, name):
    raw = os.path.join(D, name + "_raw.pdf"); out = os.path.join(D, name + ".pdf")
    fig.savefig(raw)
    plt.close(fig)
    bb = subprocess.run(["gs", "-q", "-dBATCH", "-dNOPAUSE", "-sDEVICE=bbox", raw], capture_output=True, text=True).stderr
    x0, y0, x1, y1 = map(float, re.search(r"%%HiResBoundingBox: ([\d.]+) ([\d.]+) ([\d.]+) ([\d.]+)", bb).groups())
    m = 4
    tmp = raw + ".crop.pdf"
    subprocess.run(["gs", "-q", "-dBATCH", "-dNOPAUSE", "-sDEVICE=pdfwrite", "-o", tmp, "-c",
                    f"[/CropBox [{x0-m} {y0-m} {x1+m} {y1+m}] /PAGES pdfmark", "-f", raw], check=True)
    subprocess.run(["gs", "-q", "-dBATCH", "-dNOPAUSE", "-sDEVICE=pdfwrite", "-dUseCropBox", "-o", out, tmp], check=True)
    os.remove(raw); os.remove(tmp)


def arrow(ax, p, q, color, lw=2.6, label=None, off=(0, 0, 0), fs=15):
    p, q = np.array(p, float), np.array(q, float)
    ax.quiver(*p, *(q - p), color=color, lw=lw, arrow_length_ratio=0.13)
    if label:
        ax.text(*(q + np.array(off)), label, color=color, fontsize=fs, fontweight="bold")


def plane(ax, a, b, smin, smax, tmin, tmax, color, alpha=0.25, base=(0, 0, 0)):
    a, b, base = np.array(a, float), np.array(b, float), np.array(base, float)
    pts = [base + s * a + t * b for s, t in [(smin, tmin), (smax, tmin), (smax, tmax), (smin, tmax)]]
    ax.add_collection3d(Poly3DCollection([pts], alpha=alpha, facecolor=color, edgecolor=color, linewidths=0.8))


def axes3(ax, L, names=("$x_1$", "$x_2$", "$x_3$"), elev=22, azim=-58, offs=None):
    for k in range(3):
        e = np.zeros(3); e[k] = L
        ax.plot(*zip(-0.75 * e, e), color="black", lw=0.9)
        o = np.array(offs[k]) if offs and k in offs else np.zeros(3)
        ax.text(*(1.07 * e + o), names[k], fontsize=14)
    ax.set_xlim(-L, L); ax.set_ylim(-L, L); ax.set_zlim(-L, L)
    ax.set_axis_off()
    ax.view_init(elev=elev, azim=azim)
    ax.set_box_aspect((1, 1, 1), zoom=1.15)


def origin(ax):
    ax.scatter([0], [0], [0], color="black", s=22, depthshade=False)
    ax.text(0.1, 0.1, -0.45, "$\\mathbf{0}$", fontsize=13)


# ---- Figure: subspaces of R^3 ----
fig = plt.figure(figsize=(10.5, 4.8))
ax = fig.add_subplot(1, 2, 1, projection="3d")
u, v = np.array([2.0, 0.0, 1.0]), np.array([0.0, 2.0, 1.0])
plane(ax, u, v, -1.0, 1.4, -1.0, 1.4, BLUE, alpha=0.22)
axes3(ax, 3.2, offs={1: (0.35, 0.1, -0.2)})
origin(ax)
arrow(ax, (0, 0, 0), u, ORANGE, label="$\\mathbf{u}$", off=(0.15, -0.1, -0.45))
arrow(ax, (0, 0, 0), v, GREEN, label="$\\mathbf{v}$", off=(-0.35, -0.2, 0.1))
arrow(ax, (0, 0, 0), u + v, RED, label="$\\mathbf{u}+\\mathbf{v}$", off=(0.05, 0.05, 0.2))
ax.plot(*zip(u, u + v), color="gray", ls="--", lw=1.2)
ax.plot(*zip(v, u + v), color="gray", ls="--", lw=1.2)
ax.text2D(0.5, 0.06, "(a) a plane through $\\mathbf{0}$", transform=ax.transAxes, ha="center", fontsize=15)
ax = fig.add_subplot(1, 2, 2, projection="3d")
d = np.array([1.0, 1.6, 1.4])
axes3(ax, 3.2)
ax.plot(*zip(-1.5 * d, 1.5 * d), color=BLUE, lw=2.8)
origin(ax)
arrow(ax, (0, 0, 0), d, ORANGE, label="$\\mathbf{w}$", off=(0.15, 0.0, 0.0))
arrow(ax, (0, 0, 0), -0.8 * d, GREEN, label="$-0.8\\mathbf{w}$", off=(0.15, 0.0, -0.3))
ax.text2D(0.5, 0.06, "(b) a line through $\\mathbf{0}$", transform=ax.transAxes, ha="center", fontsize=15)
fig.subplots_adjust(left=0, right=1, bottom=0.02, top=1, wspace=0.0)
save(fig, "sub3d")

VIEW = (18, 30)
# ---- Figure: column space of A = [a1 a2] ----
fig = plt.figure(figsize=(6.2, 5.6))
ax = fig.add_subplot(1, 1, 1, projection="3d")
a1, a2 = np.array([1.0, 2.0, 0.0]), np.array([-1.0, 1.0, 3.0])
b1, b2 = 2 * a1 + a2, np.array([1.0, -1.0, 2.0])
plane(ax, a1, a2, -1.2, 2.8, -0.9, 1.5, BLUE, alpha=0.2)
axes3(ax, 4.2, elev=VIEW[0], azim=VIEW[1])
origin(ax)
arrow(ax, (0, 0, 0), a1, ORANGE, label="$\\mathbf{a}_1$", off=(0.25, 0.1, -0.35))
arrow(ax, (0, 0, 0), a2, GREEN, label="$\\mathbf{a}_2$", off=(-0.2, 0.0, 0.25))
arrow(ax, (0, 0, 0), b1, PURPLE, label="$\\mathbf{b}_1$", off=(0.1, 0.1, 0.15))
arrow(ax, (0, 0, 0), b2, RED, label="$\\mathbf{b}_2$", off=(0.15, -0.1, 0.1))
n = np.array([2.0, -1.0, 1.0]); p = b2 - (b2 @ n) / (n @ n) * n
ax.plot(*zip(b2, p), color=RED, ls=":", lw=1.8)
ax.scatter(*p, color=RED, s=12, depthshade=False)
ax.plot(*zip(2 * a1, b1), color="gray", ls="--", lw=1.1)
ax.plot(*zip(a1, 2 * a1), color=ORANGE, ls="--", lw=1.1)
ax.plot(*zip(a2, b1), color="gray", ls="--", lw=1.1)
ax.text(*(2.6 * a1 - 0.85 * a2), "Col $A$", color=BLUE, fontsize=15)
fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
save(fig, "colspace")
