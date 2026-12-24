"""3D figures for Handout 3."""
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

def axes(ax, L, names=("$x_1$", "$x_2$", "$x_3$")):
    for k in range(3):
        e = np.zeros(3); e[k] = L
        ax.plot(*zip(-0.1 * e, e), color="black", lw=0.9)
        ax.text(*(1.06 * e), names[k], fontsize=14)
    ax.set_xlim(0, L); ax.set_ylim(0, L); ax.set_zlim(0, L)
    ax.set_axis_off()
    ax.set_box_aspect((1, 1, 1), zoom=1.05)


def box(ax, a, b, c, color, alpha=0.18):
    a, b, c = (np.array(v, float) for v in (a, b, c))
    o = np.zeros(3)
    faces = [(o, a, b), (o, a, c), (o, b, c), (c, a, b), (b, a, c), (a, b, c)]
    for base, u, v in faces:
        base = np.array(base) if base is not o else o
        pts = [base, base + u, base + u + v, base + v]
        ax.add_collection3d(Poly3DCollection([pts], alpha=alpha, facecolor=color, edgecolor=color, linewidths=1.0))


# ---------- unit cube and its image, a parallelepiped ----------
fig = plt.figure(figsize=(11, 5.2))
for k, (cols, title) in enumerate([(((1, 0, 0), (0, 1, 0), (0, 0, 1)), "unit cube, volume 1"),
                                   (((2, 0.3, 0), (0.6, 1.8, 0.2), (0.4, 0.5, 1.6)), r"image: volume $|\,\det A\,|$")]):
    ax = fig.add_axes([k * 0.5, 0.1, 0.5, 0.9], projection="3d")
    axes(ax, 3.0)
    ax.view_init(18, -60)
    a, b, c = cols
    box(ax, a, b, c, GREEN)
    lab = ["$\\mathbf{e}_1$", "$\\mathbf{e}_2$", "$\\mathbf{e}_3$"] if k == 0 else ["$A\\mathbf{e}_1$", "$A\\mathbf{e}_2$", "$A\\mathbf{e}_3$"]
    arrow(ax, (0, 0, 0), a, BLUE, lw=2.8, label=lab[0], off=(0.05, -0.35, -0.25) if k == 0 else (0.15, 0.0, 0.22))
    arrow(ax, (0, 0, 0), b, ORANGE, lw=2.8, label=lab[1], off=(0.05, 0.1, 0.18) if k == 0 else (0.15, -0.2, -0.32))
    arrow(ax, (0, 0, 0), c, PURPLE, lw=2.8, label=lab[2], off=(-0.35, 0.0, 0.12))
    fig.text(k * 0.5 + 0.21, 0.04, title, ha="center", fontsize=16)
save(fig, "cube")
