"""Figures for Handout 6."""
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


# ---- Figure: eigenspaces of B = [[5,3,-3],[3,5,-3],[3,3,-1]] ----
B = np.array([[5, 3, -3], [3, 5, -3], [3, 3, -1]], float)
p1, p2, w0 = np.array([-1.0, 1, 0]), np.array([1.0, 0, 1]), np.array([1.0, 1, 1])
fig = plt.figure(figsize=(6.4, 5.6))
ax = fig.add_subplot(1, 1, 1, projection="3d")
plane(ax, p1, p2, -1.6, 1.6, -1.3, 1.7, BLUE, alpha=0.32)
axes3(ax, 2.8, elev=24, azim=-75)
ax.plot(*zip(-1.0 * w0, 2.45 * w0), color=PURPLE, lw=2.6)
origin(ax)
u = 0.9 * p1 + 0.15 * p2
assert np.allclose(B @ u, 2 * u)
arrow(ax, (0, 0, 0), 2 * u, ORANGE, lw=1.4)
arrow(ax, (0, 0, 0), u, ORANGE, lw=3.0)
ax.text(*(0.5 * u + np.array([0, 0, 0.25])), "$\\mathbf{u}$", color=ORANGE, fontsize=15, fontweight="bold")
ax.text(*(2 * u + np.array([-0.2, 0, 0.18])), "$B\\mathbf{u}=2\\mathbf{u}$", color=ORANGE, fontsize=13)
w = 0.38 * w0
assert np.allclose(B @ w, 5 * w)
arrow(ax, (0, 0, 0), 5 * w, RED, lw=1.4)
arrow(ax, (0, 0, 0), w, RED, lw=3.0)
ax.text(*(0.5 * w + np.array([0.2, 0, -0.35])), "$\\mathbf{w}$", color=RED, fontsize=15, fontweight="bold")
ax.text(*(5 * w + np.array([0.25, 0, -0.35])), "$B\\mathbf{w}=5\\mathbf{w}$", color=RED, fontsize=13)
ax.text(*(-1.5 * p1 - 1.1 * p2 + np.array([0, 0, -0.1])), "$E_2$", color=BLUE, fontsize=16)
ax.text(*(-0.95 * w0 + np.array([0.15, 0, 0])), "$E_5$", color=PURPLE, fontsize=16)
fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
save(fig, "espace3d")
