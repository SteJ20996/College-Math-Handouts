"""3D figures for Handout 3."""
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

# ---------- shadow (projection onto the floor) ----------
fig = plt.figure(figsize=(6, 6))
ax = fig.add_axes([0, 0, 1, 1], projection="3d")
axes(ax, 3)
ax.view_init(20, -58)
plane(ax, (1, 0, 0), (0, 1, 0), -1.2, 3, -1.2, 3, BLUE, alpha=0.15)
for p in [(2.0, 1.4, 2.3), (-0.8, 2.0, 1.5)]:
    p = np.array(p); q = p.copy(); q[2] = 0
    ax.plot(*zip(p, q), color="gray", lw=1.3, ls="--")
    ax.scatter(*p, color=ORANGE, s=40, depthshade=False)
    ax.scatter(*q, color=GREEN, s=40, depthshade=False)
arrow(ax, (0, 0, 0), (2.0, 1.4, 2.3), ORANGE, label="$\\mathbf{x}$", off=(0.1, 0.1, 0.1))
arrow(ax, (0, 0, 0), (2.0, 1.4, 0), GREEN, label="$A\\mathbf{x}$", off=(0.25, -0.1, 0.2))
save(fig, "shadow")
