"""3D figures for Handout 2."""
import os, numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d.art3d import Poly3DCollection

D = os.path.join(os.path.dirname(os.path.abspath(__file__)), "fig")
plt.rcParams.update({"font.size": 13, "mathtext.fontset": "stix", "font.family": "STIXGeneral"})
BLUE, ORANGE, GREEN, RED = "#4C78A8", "#F58518", "#54A24B", "#B71C1C"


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


def axes(ax, L, title=None, names=("$x_1$", "$x_2$", "$x_3$")):
    for k in range(3):
        e = np.zeros(3); e[k] = L
        ax.plot(*zip(-0.15 * e, e), color="black", lw=0.9)
        ax.text(*(1.05 * e), names[k], fontsize=13)
    ax.set_xlim(-L, L); ax.set_ylim(-L, L); ax.set_zlim(-L, L)
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=1.0)
    ax.scatter([0], [0], [0], color="black", s=18, depthshade=False)



def new(L, elev, azim):
    fig = plt.figure(figsize=(6, 6))
    ax = fig.add_axes([0, 0, 1, 1], projection="3d")
    axes(ax, L)
    ax.view_init(elev, azim)
    return fig, ax

# ---------- span ----------
fig, ax = new(3, 18, -55)
v = np.array([1.2, 0.8, 1.0])
ax.plot(*zip(-2.2 * v, 2.2 * v), color=BLUE, lw=1.6, alpha=0.6)
arrow(ax, (0, 0, 0), v, BLUE, label="$\\mathbf{v}$", off=(-0.35, 0.1, 0.15))
arrow(ax, (0, 0, 0), 2 * v, BLUE, lw=1.4, label="$2\\mathbf{v}$", off=(0.1, 0.1, 0.1), fs=14)
arrow(ax, (0, 0, 0), -1.5 * v, BLUE, lw=1.4, label="$-1.5\\mathbf{v}$", off=(0.15, 0.15, -0.4), fs=14)
save(fig, "span_a")

fig, ax = new(3, 24, -62)
u = np.array([1.4, -0.4, 0.3]); v = np.array([0.2, 1.2, 0.6])
plane(ax, u, v, -1.6, 2.4, -1.6, 2.0, BLUE)
arrow(ax, (0, 0, 0), u, ORANGE, label="$\\mathbf{u}$", off=(0.05, -0.35, 0.1))
arrow(ax, (0, 0, 0), v, GREEN, label="$\\mathbf{v}$", off=(-0.3, 0.1, 0.15))
w = 2 * u + v
ax.plot(*zip(u, 2 * u), color=ORANGE, lw=1.4, ls="--")
ax.plot(*zip(2 * u, w), color=GREEN, lw=1.4, ls="--")
arrow(ax, (0, 0, 0), w, "black", label="$2\\mathbf{u}+\\mathbf{v}$", off=(0.05, 0.1, 0.2), fs=14)
save(fig, "span_b")

# ---------- homog ----------
fig, ax = new(7, 24, -75)
v = np.array([7, -3, 1.0])
ax.plot(*zip(-1.15 * v, 1.15 * v), color=BLUE, lw=1.6, alpha=0.6)
arrow(ax, (0, 0, 0), v, BLUE, label="$\\mathbf{v}$", off=(0.0, 0.3, 0.6))
save(fig, "homog_a")

fig, ax = new(4, 22, -70)
u = np.array([3, 1, 0.0]); v = np.array([-2, 0, 1.0])
plane(ax, u, v, -0.9, 0.9, -1.6, 1.6, BLUE)
arrow(ax, (0, 0, 0), u, ORANGE, label="$\\mathbf{u}$", off=(0.1, 0.1, 0.15))
arrow(ax, (0, 0, 0), v, GREEN, label="$\\mathbf{v}$", off=(0.0, 0.1, 0.2))
save(fig, "homog_b")

# ---------- shift ----------
fig, ax = new(7, 18, -35)
u = np.array([3, 1, 0.0]); v = np.array([-2, 0, 1.0]); p = np.array([6, 0, 0.0])
plane(ax, u, v, -1.3, 1.3, -2.3, 2.3, BLUE, alpha=0.28)
plane(ax, u, v, -1.3, 1.3, -2.3, 2.3, ORANGE, alpha=0.28, base=p)
arrow(ax, (0, 0, 0), p, "black", label="$\\mathbf{p}$", off=(0.2, -0.2, -0.9))
ax.text(-5.5, -2.0, 3.0, "through $\\mathbf{0}$", color=BLUE, fontsize=15)
ax.text(5.5, 1.5, 3.0, "through $\\mathbf{p}$", color="#C1501B", fontsize=15)
save(fig, "shift")

# ---------- independence ----------
u = np.array([1.6, -0.3, 0.2]); v = np.array([0.1, 1.5, 0.4])
for name, w in [("indep_a", 0.6 * u + 0.9 * v), ("indep_b", np.array([0.2, 0.3, 1.9]))]:
    fig, ax = new(2.4, 24, -62)
    plane(ax, u, v, -0.9, 1.4, -0.9, 1.4, BLUE)
    arrow(ax, (0, 0, 0), u, ORANGE, label="$\\mathbf{u}$", off=(0.05, -0.3, 0.1))
    arrow(ax, (0, 0, 0), v, GREEN, label="$\\mathbf{v}$", off=(-0.25, 0.1, 0.12))
    arrow(ax, (0, 0, 0), w, RED, label="$\\mathbf{w}$", off=(0.05, 0.05, 0.15))
    save(fig, name)
print("figs ok")
