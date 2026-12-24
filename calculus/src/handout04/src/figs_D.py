# Figures for Lessons 9 and 10 (writer D): k09_*, k10_*
import sys
import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
try:
    from figlib import *
except Exception:
    # figlib.py may be incomplete (its save() body was missing); load the part before save()
    src = open(ROOT + '/src/figlib.py').read().split('def save(fig, name):')[0]
    exec(src)
import numpy as np
import matplotlib.pyplot as plt

def save(fig, name):
    fig.savefig(OUT + name + ".svg", bbox_inches="tight", pad_inches=0.05)
    fig.savefig(ROOT + '/preview/prev_D_' + name + ".png", bbox_inches="tight", pad_inches=0.05, dpi=110)
    plt.close(fig)

# ---------- k09_zoom: zooming in on y = x^2/2 at (1, 1/2) ----------
f = lambda x: 0.5 * x**2
L = lambda x: x - 0.5
fig, axs = plt.subplots(1, 3, figsize=(7.4, 2.7))
for ax, h, title in zip(axs, [1.2, 0.3, 0.06], ["window width 2.4", "window width 0.6", "window width 0.12"]):
    xs = np.linspace(1 - h, 1 + h, 400)
    ax.plot(xs, f(xs), color=BLUE, lw=2.2, zorder=3)
    ax.plot(xs, L(xs), color=RED, lw=1.6, ls="--", zorder=4)
    ax.plot([1], [0.5], "o", color="k", ms=5, zorder=5)
    ax.set_xlim(1 - h, 1 + h)
    ax.set_ylim(0.5 - 1.25 * h, 0.5 + 1.25 * h)
    ax.set_xticks([1 - h, 1, 1 + h])
    ax.set_xticklabels([f"{1-h:g}", "1", f"{1+h:g}"], fontsize=9.5)
    ax.set_yticks([])
    ax.set_title(title, fontsize=11)
    for s in ["top", "right"]:
        ax.spines[s].set_visible(False)
    ax.grid(True, color="#dddddd", linewidth=0.6, zorder=0)
from matplotlib.lines import Line2D
fig.legend([Line2D([0], [0], color=BLUE, lw=2.2), Line2D([0], [0], color=RED, lw=1.6, ls="--")],
           [r"curve $y = \dfrac{1}{2}x^2$", r"tangent line $y = x - \dfrac{1}{2}$ at $\left(1, \dfrac{1}{2}\right)$"],
           loc="lower center", ncol=2, fontsize=12, frameon=False, bbox_to_anchor=(0.5, -0.2),
           handlelength=2.6, columnspacing=2.5)
fig.tight_layout(w_pad=2.0)
save(fig, "k09_zoom")

# ---------- k09_overunder: concave up (under) and concave down (over) ----------
fig, axs = plt.subplots(1, 2, figsize=(7.4, 3.3))
# left: bends up, f(x) = 0.35 x^2 + 0.6, a = 1
ax = axs[0]
g = lambda x: 0.35 * (x - 0.2)**2 + 0.6
a = 1.4
ga, gpa = g(a), 0.7 * (a - 0.2)
Lg = lambda x: ga + gpa * (x - a)
xs = np.linspace(0, 3.4, 400)
ax.plot(xs, g(xs), color=BLUE, lw=2.2, zorder=3)
xsl = np.linspace(0, 3.0, 400)
ax.plot(xsl, Lg(xsl), color=RED, lw=1.6, ls="--", zorder=4)
ax.plot([a], [ga], "o", color="k", ms=5, zorder=5)
xb = 2.9
ax.plot([xb, xb], [Lg(xb), g(xb)], color=GREEN, lw=2.2, zorder=4)
ax.plot([xb], [g(xb)], "o", color=BLUE, ms=5, zorder=5)
ax.plot([xb], [Lg(xb)], "o", color=RED, ms=5, zorder=5)
ax.text(xb + 0.12, g(xb) + 0.02, r"true value $f(x)$", fontsize=10, va="center", ha="left")
ax.text(xb + 0.12, Lg(xb) - 0.05, r"estimate $L(x)$", fontsize=10, va="center", ha="left")
ax.text(a + 0.05, ga + 0.42, r"$(a, f(a))$", fontsize=10, ha="right")
ax.text(0.15, 2.95, "curve", color=BLUE, fontsize=10.5)
ax.text(1.85, 0.55, "tangent line", color=RED, fontsize=10.5)
ax.set_title("Bends up (concave up): $f'' > 0$\ntangent below curve, so underestimate", fontsize=10.5)
ax.set_xlim(0, 4.3); ax.set_ylim(0, 3.5)
ax.set_xticks([a, xb]); ax.set_xticklabels(["$a$", "$x$"], fontsize=11); ax.set_yticks([])
for s in ["top", "right"]: ax.spines[s].set_visible(False)
# right: bends down
ax = axs[1]
h = lambda x: -0.35 * (x - 3.4)**2 + 3.2
hp = lambda x: -0.7 * (x - 3.4)
a = 1.4
ha_, hpa = h(a), hp(a)
Lh = lambda x: ha_ + hpa * (x - a)
xs = np.linspace(0.3, 3.4, 400)
ax.plot(xs, h(xs), color=BLUE, lw=2.2, zorder=3)
xs2 = np.linspace(0.3, 2.72, 400)
ax.plot(xs2, Lh(xs2), color=RED, lw=1.6, ls="--", zorder=4)
ax.plot([a], [ha_], "o", color="k", ms=5, zorder=5)
xb = 2.6
ax.plot([xb, xb], [h(xb), Lh(xb)], color=GREEN, lw=2.2, zorder=4)
ax.plot([xb], [h(xb)], "o", color=BLUE, ms=5, zorder=5)
ax.plot([xb], [Lh(xb)], "o", color=RED, ms=5, zorder=5)
ax.text(xb + 0.12, Lh(xb) + 0.05, r"estimate $L(x)$", fontsize=10, va="center", ha="left")
ax.text(xb + 0.12, h(xb) - 0.12, r"true value $f(x)$", fontsize=10, va="center", ha="left")
ax.text(a + 0.1, ha_ - 0.38, r"$(a, f(a))$", fontsize=10, ha="left")
ax.text(1.05, 0.45, "curve", color=BLUE, fontsize=10.5)
ax.text(0.3, 2.35, "tangent line", color=RED, fontsize=10.5)
ax.set_title("Bends down (concave down): $f'' < 0$\ntangent above curve, so overestimate", fontsize=10.5)
ax.set_xlim(0, 4.3); ax.set_ylim(0, 3.9)
ax.set_xticks([a, xb]); ax.set_xticklabels(["$a$", "$x$"], fontsize=11); ax.set_yticks([])
for s in ["top", "right"]: ax.spines[s].set_visible(False)
fig.tight_layout(w_pad=3.0)
save(fig, "k09_overunder")

# ---------- k10_ratio: f and g through (a, 0) with tangent lines ----------
fig, ax = plt.subplots(figsize=(4.6, 3.1))
a = 1.0
F = lambda x: 2 * (x - a) - 0.7 * (x - a)**2
G = lambda x: np.log(x / a)
xs = np.linspace(0.45, 2.05, 400)
ax.plot(xs, F(xs), color=BLUE, lw=2.2, zorder=3)
ax.plot(xs, G(xs), color=GREEN, lw=2.2, zorder=3)
xt = np.linspace(0.5, 1.75, 50)
ax.plot(xt, 2 * (xt - a), color=BLUE, lw=1.3, ls="--", zorder=2)
ax.plot(xt, 1 * (xt - a), color=GREEN, lw=1.3, ls="--", zorder=2)
ax.plot([a], [0], "o", color="k", ms=5, zorder=5)
ax.axhline(0, color="k", lw=0.9, zorder=1)
ax.text(2.1, F(2.05), r"$y = f(x)$", color=BLUE, fontsize=12, ha="left", va="center")
ax.text(2.1, G(2.05) - 0.05, r"$y = g(x)$", color=GREEN, fontsize=12, ha="left", va="center")
ax.text(1.55, 1.5, r"tangent, slope $f'(a)$", color=BLUE, fontsize=11, ha="right")
ax.text(1.72, 0.1, r"tangent, slope $g'(a)$", color=GREEN, fontsize=11, ha="left")
ax.text(a + 0.04, -0.22, r"$a$", fontsize=12, ha="left", va="top")
ax.set_xlim(0.4, 3.0); ax.set_ylim(-1.35, 1.9)
ax.set_xticks([]); ax.set_yticks([])
for s_ in ["top", "right", "bottom", "left"]: ax.spines[s_].set_visible(False)
save(fig, "k10_ratio")
print("ok")
