"""Figures for Handout 8."""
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


# ------------------------------------------------------------------ Handout 8 figures
def ax2(ax, lim, names=("$x_1$", "$x_2$"), grid=True):
    ax.set_aspect("equal"); ax.set_xlim(-lim, lim); ax.set_ylim(-lim, lim)
    ax.axhline(0, color="black", lw=0.8); ax.axvline(0, color="black", lw=0.8)
    ax.set_xticks(range(-int(lim), int(lim) + 1)); ax.set_yticks(range(-int(lim), int(lim) + 1))
    ax.tick_params(labelsize=10)
    if grid: ax.grid(color="#E4E4E4", lw=0.6)
    for sp in ax.spines.values(): sp.set_visible(False)
    ax.text(lim * 0.97, -lim * 0.09, names[0], ha="right", fontsize=13)
    ax.text(lim * 0.05, lim * 0.92, names[1], fontsize=13)


def arr2(ax, p, q, color, lw=2.2, label=None, off=(0, 0), fs=13, ha="left"):
    ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color=color, lw=lw, mutation_scale=16, shrinkA=0, shrinkB=0))
    if label:
        ax.text(q[0] + off[0], q[1] + off[1], label, color="black", fontsize=fs, ha=ha,
                bbox=dict(fc="white", ec="none", pad=0.6, alpha=0.85))


def qf(A):
    A = np.array(A, float)
    return lambda x, y: A[0, 0] * x * x + 2 * A[0, 1] * x * y + A[1, 1] * y * y


def fig_contours():
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.9))
    g = np.linspace(-2.2, 2.2, 500); X, Y = np.meshgrid(g, g)
    for ax, A, title in [(axs[0], [[5, 0], [0, 10]], r"(a) $Q(\mathbf{x}) = 5x_1^2 + 10x_2^2$"),
                         (axs[1], [[6, -2], [-2, 9]], r"(b) $Q(\mathbf{x}) = 6x_1^2 - 4x_1x_2 + 9x_2^2$")]:
        ax2(ax, 2)
        cs = ax.contour(X, Y, qf(A)(X, Y), levels=[5, 10, 20, 30], colors=[BLUE], linewidths=1.6)
        ax.clabel(cs, fmt=lambda v: f"{v:g}", fontsize=10, inline_spacing=2)
        ax.set_title(title, fontsize=13)
    u1 = np.array([2, 1]) / np.sqrt(5); u2 = np.array([1, -2]) / np.sqrt(5)
    for u in (u1, u2):
        axs[1].plot(*zip(-2.4 * u, 2.4 * u), color=PURPLE, lw=1.3, ls=(0, (5, 3)))
    axs[1].text(*(1.95 * u1 + np.array([0.0, 0.18])), "$\\mathbf{u}_1$", color=PURPLE, fontsize=13)
    axs[1].text(*(1.95 * u2 + np.array([0.12, 0.0])), "$\\mathbf{u}_2$", color=PURPLE, fontsize=13)
    fig.tight_layout(); save(fig, "contours")


def fig_axes():
    fig, axs = plt.subplots(1, 2, figsize=(10, 4.9))
    g = np.linspace(-3.2, 3.2, 700); X, Y = np.meshgrid(g, g)
    # ellipse 6x^2-4xy+9y^2 = 10
    ax = axs[0]; ax2(ax, 2)
    ax.contour(X, Y, qf([[6, -2], [-2, 9]])(X, Y), levels=[10], colors=[BLUE], linewidths=2)
    u1 = np.array([2, 1]) / np.sqrt(5); u2 = np.array([1, -2]) / np.sqrt(5)
    for u, nm, o in [(u1, "$y_1$", (0.05, 0.1)), (u2, "$y_2$", (0.12, 0.0))]:
        ax.plot(*zip(-2.4 * u, 2.4 * u), color=PURPLE, lw=1.3, ls=(0, (5, 3)))
        ax.text(*(2.05 * u + np.array(o)), nm, color=PURPLE, fontsize=14)
    arr2(ax, (0, 0), np.sqrt(2) * u1, ORANGE, label=r"√2 $\mathbf{u}_1$", off=(0.08, -0.05))
    arr2(ax, (0, 0), u2, GREEN, label=r"$\mathbf{u}_2$", off=(-0.45, -0.15))
    ax.set_title(r"(a) $6x_1^2 - 4x_1x_2 + 9x_2^2 = 10$, that is, $5y_1^2 + 10y_2^2 = 10$", fontsize=12)
    # hyperbola 3x^2+8xy-3y^2 = 5
    ax = axs[1]; ax2(ax, 3)
    ax.contour(X, Y, qf([[3, 4], [4, -3]])(X, Y), levels=[5], colors=[BLUE], linewidths=2)
    for u, nm, o in [(u1, "$y_1$", (0.05, 0.12)), (u2, "$y_2$", (0.15, 0.0))]:
        ax.plot(*zip(-3.4 * u, 3.4 * u), color=PURPLE, lw=1.3, ls=(0, (5, 3)))
        ax.text(*(3.0 * u + np.array(o)), nm, color=PURPLE, fontsize=14)
    for w in (u1 + u2, u1 - u2):
        w = w / np.linalg.norm(w); ax.plot(*zip(-4.5 * w, 4.5 * w), color="gray", lw=0.9, ls=":")
    arr2(ax, (0, 0), u1, ORANGE, label=r"$\mathbf{u}_1$", off=(0.05, -0.38))
    ax.set_title(r"(b) $3x_1^2 + 8x_1x_2 - 3x_2^2 = 5$, that is, $5y_1^2 - 5y_2^2 = 5$", fontsize=12)
    fig.tight_layout(); save(fig, "axes")


def fig_classify():
    fig = plt.figure(figsize=(12, 3.6))
    g = np.linspace(-1, 1, 41); X, Y = np.meshgrid(g, g)
    cases = [(3, 7, "(a) $3x_1^2 + 7x_2^2$\npositive definite"), (3, 0, "(b) $3x_1^2$\npositive semidefinite"),
             (3, -7, "(c) $3x_1^2 - 7x_2^2$\nindefinite"), (-3, -7, "(d) $-3x_1^2 - 7x_2^2$\nnegative definite")]
    for k, (a, b, t) in enumerate(cases):
        ax = fig.add_subplot(1, 4, k + 1, projection="3d")
        Z = a * X ** 2 + b * Y ** 2
        ax.plot_surface(X, Y, Z, cmap="coolwarm", vmin=-10, vmax=10, linewidth=0.2, edgecolor="#555555", alpha=0.9, rstride=2, cstride=2)
        ax.set_zlim(-10, 10); ax.set_xticks([]); ax.set_yticks([]); ax.set_zticks([-10, 0, 10]); ax.tick_params(labelsize=8)
        ax.set_xlabel("$x_1$", labelpad=-12); ax.set_ylabel("$x_2$", labelpad=-12)
        ax.view_init(elev=24, azim=-55)
        ax.set_title(t, fontsize=12, y=1.0)
    fig.subplots_adjust(left=0, right=1, wspace=0.02)
    save(fig, "classify")


def fig_opt():
    fig, ax = plt.subplots(figsize=(5.4, 5.4))
    ax2(ax, 1.6)
    ax.set_ylim(-2.0, 1.6)
    g = np.linspace(-2.2, 1.8, 600); X, Y = np.meshgrid(g, g)
    cs = ax.contour(X, Y, qf([[6, -2], [-2, 9]])(X, Y), levels=[5, 7.5, 10], colors=[BLUE, "gray", RED], linewidths=1.6)
    from matplotlib.lines import Line2D
    ax.legend([Line2D([], [], color=c, lw=1.6) for c in (RED, "gray", BLUE)] + [Line2D([], [], color="black", lw=2.2)],
              ["$Q = 10$", "$Q = 7.5$", "$Q = 5$", "unit circle"], loc="lower left", fontsize=10, framealpha=0.95)
    t = np.linspace(0, 2 * np.pi, 400); ax.plot(np.cos(t), np.sin(t), color="black", lw=2.2)
    u1 = np.array([2, 1]) / np.sqrt(5); u2 = np.array([1, -2]) / np.sqrt(5)
    for s in (1, -1):
        ax.plot(*(s * u1), "o", color=BLUE, ms=8, zorder=5); ax.plot(*(s * u2), "o", color=RED, ms=8, zorder=5)
    ax.text(0.98 * u1[0] + 0.07, u1[1] + 0.06, "min $5$", color=BLUE, fontsize=12, fontweight="bold")
    ax.text(-u1[0] - 0.5, -u1[1] - 0.15, "min $5$", color=BLUE, fontsize=12, fontweight="bold")
    ax.text(u2[0] + 0.08, u2[1] - 0.05, "max $10$", color=RED, fontsize=12, fontweight="bold")
    ax.text(-u2[0] - 0.62, -u2[1] + 0.1, "max $10$", color=RED, fontsize=12, fontweight="bold")
    fig.tight_layout(); save(fig, "opt")


def ellipse_panel(ax, M, lim, vecs, title):
    t = np.linspace(0, 2 * np.pi, 400); C = np.vstack([np.cos(t), np.sin(t)])
    E = np.array(M, float) @ C
    ax2(ax, lim)
    ax.fill(E[0], E[1], color=BLUE, alpha=0.12); ax.plot(E[0], E[1], color=BLUE, lw=2)
    for p, c, lab, off in vecs:
        arr2(ax, (0, 0), p, c, label=lab, off=off)
    ax.set_title(title, fontsize=12)


def fig_svdmap():
    A = np.array([[3, 0], [4, 5]], float)
    v1 = np.array([1, 1]) / np.sqrt(2); v2 = np.array([1, -1]) / np.sqrt(2)
    fig, axs = plt.subplots(1, 2, figsize=(10, 5.2), gridspec_kw=dict(width_ratios=[1, 1.9]))
    ellipse_panel(axs[0], np.eye(2), 1.5, [(v1, ORANGE, r"$\mathbf{v}_1$", (0.05, 0.05)), (v2, GREEN, r"$\mathbf{v}_2$", (0.05, -0.2))],
                  "unit circle")
    ellipse_panel(axs[1], A, 7, [(A @ v1, ORANGE, r"$A\mathbf{v}_1 = \sigma_1\mathbf{u}_1$", (0.25, -0.3)),
                                 (A @ v2, GREEN, r"$A\mathbf{v}_2 = \sigma_2\mathbf{u}_2$", (0.3, -0.5))],
                  r"its image under $A$")
    axs[1].set_xticks(range(-7, 8, 2)); axs[1].set_yticks(range(-7, 8, 2))
    fig.tight_layout(); save(fig, "svdmap")


def fig_svd4():
    A = np.array([[3, 0], [4, 5]], float)
    V = np.array([[1, 1], [1, -1]]) / np.sqrt(2); S = np.diag([3 * np.sqrt(5), np.sqrt(5)]); U = np.array([[1, 3], [3, -1]]) / np.sqrt(10)
    v1, v2 = V[:, 0], V[:, 1]
    steps = [(np.eye(2), "$\\mathbf{x}$ on the unit circle", 1.7),
             (V.T, "after $V^T$ (a reflection)", 1.7),
             (S @ V.T, "after $\\Sigma$ (stretch)", 8),
             (U @ S @ V.T, "after $U$: this is $A\\mathbf{x}$", 8)]
    fig, axs = plt.subplots(1, 4, figsize=(15, 4.3), gridspec_kw=dict(width_ratios=[1, 1, 1.8, 1.8]))
    for ax, (M, title, lim) in zip(axs, steps):
        ellipse_panel(ax, M, lim, [(M @ v1, ORANGE, None, (0, 0)), (M @ v2, GREEN, None, (0, 0))], title)
        if lim > 2: ax.set_xticks(range(-6, 7, 3)); ax.set_yticks(range(-6, 7, 3))
    fig.tight_layout(); save(fig, "svd4")


def house(n=48):
    img = np.zeros((n, n))
    img[22:44, 8:40] = 0.55                       # walls
    for r in range(4, 22):                        # roof
        h = int((r - 4) * 20 / 18)
        img[r, 24 - h:24 + h] = 0.85
    img[32:44, 20:28] = 0.15                      # door
    img[26:32, 11:17] = 1.0; img[26:32, 31:37] = 1.0   # windows
    yy, xx = np.mgrid[0:n, 0:n]
    img[(yy - 7) ** 2 + (xx - 40) ** 2 <= 16] = 1.0   # sun
    img[44:48, :] = 0.3                           # ground
    return img


def fig_lowrank():
    M = house(); U, s, Vt = np.linalg.svd(M)
    r = np.linalg.matrix_rank(M)
    ks = [1, 2, 5, r]
    fig, axs = plt.subplots(1, 4, figsize=(12, 3.5))
    for ax, k in zip(axs, ks):
        Ak = (U[:, :k] * s[:k]) @ Vt[:k]
        ax.imshow(Ak, cmap="gray_r", vmin=0, vmax=1, interpolation="nearest")
        ax.set_xticks([]); ax.set_yticks([])
        ax.set_title(f"rank {k}" if k < r else f"original (rank {r})", fontsize=13)
    fig.tight_layout(); save(fig, "lowrank")
    return M, s, r


def fig_pca():
    P = np.array([(2, 1), (4, 3), (5, 3), (6, 5), (8, 3)], float)
    m = P.mean(0); u = np.array([2, 1]) / np.sqrt(5); w = np.array([-1, 2]) / np.sqrt(5)
    fig, ax = plt.subplots(figsize=(6.2, 4.3))
    ax.set_aspect("equal"); ax.set_xlim(0, 10); ax.set_ylim(-0.5, 6.5)
    ax.grid(color="#E4E4E4", lw=0.6); ax.set_xticks(range(0, 11)); ax.set_yticks(range(0, 7)); ax.tick_params(labelsize=10)
    ax.plot(*zip(m - 4.6 * u, m + 4.6 * u), color=ORANGE, lw=2, label="first principal direction")
    ax.plot(*zip(m - 2 * w, m + 2 * w), color=GREEN, lw=1.6, ls=(0, (5, 3)), label="second principal direction")
    for p in P:
        f = m + np.dot(p - m, u) * u
        ax.plot(*zip(p, f), color="gray", lw=0.9, ls=":")
    ax.plot(P[:, 0], P[:, 1], "o", color=BLUE, ms=8, zorder=5)
    ax.plot(*m, "s", color="black", ms=7, zorder=6)
    ax.text(m[0] + 0.15, m[1] - 0.45, "mean $(5, 3)$", fontsize=12)
    ax.set_xlabel("$x_1$"); ax.set_ylabel("$x_2$", rotation=0, labelpad=10)
    ax.legend(loc="upper left", fontsize=10, framealpha=0.95)
    fig.tight_layout(); save(fig, "pca")


if __name__ == "__main__":
    fig_contours(); fig_axes(); fig_classify(); fig_opt(); fig_svdmap(); fig_svd4(); fig_pca()
    M, s, r = fig_lowrank()
    print("house rank", r, "sv", np.round(s[:8], 3))
    for k in (1, 2, 5):
        Ak = None
    tot = (s ** 2).sum()
    for k in (1, 2, 5): print(k, "energy", round((s[:k] ** 2).sum() / tot, 4))
