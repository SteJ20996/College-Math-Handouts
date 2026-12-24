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



def rmark3(ax, c, d1, d2, s=0.28, color="black"):
    """right-angle mark at corner c, along unit-ish directions d1, d2"""
    c, d1, d2 = np.array(c, float), np.array(d1, float), np.array(d2, float)
    d1, d2 = d1 / np.linalg.norm(d1) * s, d2 / np.linalg.norm(d2) * s
    ax.plot(*zip(c + d1, c + d1 + d2, c + d2), color=color, lw=1.0)


def plane_from_normal(n):
    n = np.array(n, float)
    a = np.cross(n, [1, 0, 0]) if abs(n[0]) < 0.9 else np.cross(n, [0, 1, 0])
    a /= np.linalg.norm(a); b = np.cross(n, a); b /= np.linalg.norm(b)
    return a, b


# ---- Figure: Row A and Nul A, Col A and Nul A^T for A = [[1,0,-1],[0,1,1],[1,1,0]] ----
A = np.array([[1, 0, -1], [0, 1, 1], [1, 1, 0]], float)
RN_VIEW = tuple(map(float, os.environ.get('RN_VIEW', '18,10').split(',')))
RN_LAB = tuple(map(float, os.environ.get('RN_LAB', '-0.2,0,0.55').split(',')))
for name, (r1, r2), nv, (lp, ll), (pa, pb, tn) in [
        ("rownul", ((1, 0, -1), (0, 1, 1)), (1, -1, 1), ("Row $A$", "Nul $A$"), (-1.9, 1.7, 2.75)),
        ("colnul", ((1, 0, 1), (0, 1, 1)), (-1, -1, 1), ("Col $A$", "Nul $A^T$"), (-1.2, -1.9, 2.75))]:
    VIEW = {"rownul": RN_VIEW, "colnul": (20, -62)}[name]
    r1, r2, nv = np.array(r1, float), np.array(r2, float), np.array(nv, float)
    assert abs(r1 @ nv) < 1e-12 and abs(r2 @ nv) < 1e-12
    a, b = plane_from_normal(nv)
    fig = plt.figure(figsize=(5.2, 5.0))
    ax = fig.add_subplot(1, 1, 1, projection="3d")
    plane(ax, a, b, -2.0, 2.0, -2.0, 2.0, BLUE, alpha=0.28)
    axes3(ax, 2.6, elev=VIEW[0], azim=VIEW[1], offs=({0: (0, -0.5, 0)} if name == 'rownul' else None))
    nn = nv / np.linalg.norm(nv)
    ax.plot(*zip(-1.2 * nn, 2.7 * nn), color=PURPLE, lw=2.8)
    arrow(ax, (0, 0, 0), r1, BLUE, lw=2.2)
    arrow(ax, (0, 0, 0), r2, BLUE, lw=2.2)
    arrow(ax, (0, 0, 0), nv, PURPLE, lw=2.6)
    rmark3(ax, (0, 0, 0), nn, r1, s=0.32)
    rmark3(ax, (0, 0, 0), nn, r2, s=0.32)
    origin(ax)
    ax.text(*(pa * a + pb * b), lp, color=BLUE, fontsize=15)
    ax.text(*(tn * nn + (np.array(RN_LAB) if name == 'rownul' else np.array([0.1, 0, 0.05]))), ll, color=PURPLE, fontsize=15)
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    save(fig, name)


def proj_fig(name, w1, w2, y, labels, L, lim, elev, azim, other=None, extra_lab=None, wlab=None, lpos=None):
    w1, w2, y = np.array(w1, float), np.array(w2, float), np.array(y, float)
    W = np.column_stack([w1, w2])
    c = np.linalg.solve(W.T @ W, W.T @ y); yh = W @ c; z = y - yh
    assert abs(z @ w1) < 1e-9 and abs(z @ w2) < 1e-9
    n = np.cross(w1, w2); a, b = plane_from_normal(n)
    fig = plt.figure(figsize=(5.6, 5.0))
    ax = fig.add_subplot(1, 1, 1, projection="3d")
    plane(ax, a, b, -lim, lim, -lim, lim, BLUE, alpha=0.22)
    axes3(ax, L, elev=elev, azim=azim)
    arrow(ax, (0, 0, 0), w1, BLUE, lw=2.0)
    arrow(ax, (0, 0, 0), w2, BLUE, lw=2.0)
    arrow(ax, (0, 0, 0), y, ORANGE, lw=2.6)
    arrow(ax, (0, 0, 0), yh, GREEN, lw=2.6)
    ax.plot(*zip(yh, y), color=RED, lw=2.0, ls="--")
    rmark3(ax, yh, y - yh, -yh if np.linalg.norm(yh) > 1e-9 else w1, s=0.45)
    if other is not None:
        o = np.array(other, float); ax.plot(*zip(y, o), color="gray", lw=1.2)
        ax.plot(*zip(yh, o), color="gray", lw=1.0, ls=":")
        ax.scatter(*o, color="gray", s=18, depthshade=False)
    origin(ax)
    for key, (txt, col_, off) in labels.items():
        p = {"w1": w1, "w2": w2, "y": y, "yh": yh, "z": (y + yh) / 2, "o": np.array(other if other is not None else (0, 0, 0), float)}[key]
        ax.text(*(p + np.array(off)), txt, color=col_, fontsize=15)
    if wlab:
        ax.text(*(wlab[1] * a + wlab[2] * b), wlab[0], color=BLUE, fontsize=15)
    fig.subplots_adjust(left=0, right=1, bottom=0, top=1)
    save(fig, name)
    return yh, z


# Section 6: projection onto the plane W = Span{u1, u2} (Example 6.2)
yh, z = proj_fig("projplane", (5, -2, 1), (1, 2, -1), (-1, -5, 10),
    {"w1": ("$\\mathbf{u}_1$", BLUE, (0.3, 0, -0.9)), "w2": ("$\\mathbf{u}_2$", BLUE, (0.3, 0.3, 0.2)),
     "y": ("$\\mathbf{y}$", ORANGE, (0.3, 0, 0.3)), "yh": ("$\\hat{\\mathbf{y}}$", GREEN, (1.2, -2.2, -0.6)),
     "z": ("$\\mathbf{z}$", RED, (-0.2, -1.6, 0.3)), "o": ("$\\mathbf{v}$", "gray", (0.3, 0, -1.2))},
    L=10.5, lim=8.5, elev=25, azim=35, other=(4, -4, 2), wlab=("$W$", 6.5, -6.8))
assert np.allclose(yh, (-1, -8, 4)) and np.allclose(z, (0, 3, 6))

# Section 10: least squares, A = [[4,0],[0,2],[1,1]], b = (2,0,11)
yh, z = proj_fig("lsq", (4, 0, 1), (0, 2, 1), (2, 0, 11),
    {"w1": ("$\\mathbf{a}_1$", BLUE, (0.3, 0, -0.6)), "w2": ("$\\mathbf{a}_2$", BLUE, (-1.9, 0, 0.1)),
     "y": ("$\\mathbf{b}$", ORANGE, (0.3, 0, 0.3)), "yh": ("$A\\hat{\\mathbf{x}} = \\hat{\\mathbf{b}}$", GREEN, (0.4, 0.4, -1.4)),
     "z": ("$\\mathbf{b} - A\\hat{\\mathbf{x}}$", RED, (1.0, 0, 0.3))},
    L=10, lim=7.5, elev=28, azim=-75, wlab=("Col $A$", 6.5, -6.5))
assert np.allclose(yh, (4, 4, 3)) and np.allclose(z, (-2, -4, 8))
