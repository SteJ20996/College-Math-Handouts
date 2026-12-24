import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

PREVIEW = len(sys.argv) > 1


def lift_ylabel(ax, dy=0.05):
    # move the axis-name label (placed by axes()) a little above the arrowhead
    for t in ax.texts:
        if t.get_text() in ("y",) and t.get_position()[1] > 1.0:
            t.set_y(1.02 + dy)


def done(fig, name):
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prev_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# N11 limits: u = x^2 + 1 sends x in [0, 2] to u in [1, 5] (Example 11.1)
def n11_limits():
    g = lambda x: x ** 2 + 1
    fig, ax = plt.subplots(figsize=(3.0, 2.0))
    ax.set_xlim(-0.6, 6.0)
    ax.set_ylim(-0.75, 1.75)
    ax.axis("off")
    yx, yu = 1.0, 0.0
    # number lines
    for y0, lab in ((yx, "x"), (yu, "u")):
        ax.annotate("", xy=(5.9, y0), xytext=(-0.5, y0),
                    arrowprops=dict(arrowstyle="-|>", color="k", lw=1.0, mutation_scale=9))
        ax.text(5.95, y0, "$" + lab + "$", fontsize=12, va="center", ha="left")
    # x ticks 0, 1, 2 on the top line (same scale as u line)
    for xv in (0, 1, 2):
        ax.plot([xv, xv], [yx - 0.07, yx + 0.07], color="k", lw=1)
        ax.text(xv, yx + 0.15, str(xv), fontsize=11, ha="center", va="bottom")
    for uv in (0, 1, 2, 5):
        ax.plot([uv, uv], [yu - 0.07, yu + 0.07], color="k", lw=1)
        ax.text(uv, yu - 0.17, str(uv), fontsize=11, ha="center", va="top")
    ax.plot([0, 2], [yx, yx], color=BLUE, lw=4, solid_capstyle="butt", zorder=3)
    ax.plot([1, 5], [yu, yu], color=GREEN, lw=4, solid_capstyle="butt", zorder=3)
    for xv in (0, 1, 2):
        ax.annotate("", xy=(g(xv), yu + 0.1), xytext=(xv, yx - 0.1),
                    arrowprops=dict(arrowstyle="-|>", color=GRAY, lw=1.1, mutation_scale=9,
                                    shrinkA=0, shrinkB=0), zorder=2)
    ax.text(4.75, 0.66, "$u=x^2+1$", fontsize=11, ha="center", va="center", color=GRAY)
    ax.text(1.0, 1.55, "$x$ from 0 to 2", fontsize=10, ha="center", color=BLUE)
    ax.text(3.0, -0.62, "$u$ from 1 to 5", fontsize=10, ha="center", color=GREEN)
    done(fig, "n11_limits")


# N11 areas: area under x sin(x^2) on [0, sqrt(pi)] equals area under (1/2) sin u on [0, pi] (= 1)
def n11_areas():
    f = lambda x: x * np.sin(x ** 2)
    h = lambda u: 0.5 * np.sin(u)
    sp = np.sqrt(np.pi)
    # check both areas numerically
    xs = np.linspace(0, sp, 200001); us = np.linspace(0, np.pi, 200001)
    assert abs(np.trapezoid(f(xs), xs) - 1) < 1e-6 and abs(np.trapezoid(h(us), us) - 1) < 1e-6
    w1, w2 = 2.35, 3.85
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(5.9, 2.15), gridspec_kw=dict(width_ratios=[w1, w2]))
    axes(a1, (-0.15, 2.2), (-0.15, 1.55), xticks=[1, sp], yticks=[0.5, 1], xlabel="x", ylabel="y")
    a1.set_xticklabels(["1", r"$\sqrt{\pi}$"], fontsize=10)
    a1.set_yticklabels(["0.5", "1"], fontsize=10)
    shade(a1, f, 0, sp)
    curve(a1, f, 0, sp)
    closedpt(a1, sp, 0)
    a1.text(1.27, 0.28, "area = 1", fontsize=10, ha="center", va="center")
    a1.text(0.15, 1.38, r"$y=x\,\sin(x^2)$", fontsize=10, color=BLUE, ha="left")
    axes(a2, (-0.15, 3.7), (-0.15, 1.55), xticks=[np.pi / 2, np.pi], yticks=[0.5, 1], xlabel="u", ylabel="y")
    a2.set_xticklabels([r"$\dfrac{\pi}{2}$", r"$\pi$"], fontsize=11)
    a2.set_yticklabels(["0.5", "1"], fontsize=10)
    shade(a2, h, 0, np.pi)
    curve(a2, h, 0, np.pi)
    closedpt(a2, np.pi, 0)
    a2.text(np.pi / 2, 0.2, "area = 1", fontsize=10, ha="center", va="center")
    a2.text(1.75, 0.78, r"$y=\dfrac{1}{2}\sin u$", fontsize=10, color=BLUE, ha="left")
    for a in (a1, a2):
        a.set_aspect("equal")
        lift_ylabel(a)
    fig.tight_layout(w_pad=2.5)
    done(fig, "n11_areas")


# N12 shift: 1/(x^2+4x+5) = 1/((x+2)^2+1) is 1/(x^2+1) moved 2 left
def n12_shift():
    f0 = lambda x: 1 / (x ** 2 + 1)
    f1 = lambda x: 1 / (x ** 2 + 4 * x + 5)
    fig, ax = plt.subplots(figsize=(3.0, 2.1))
    axes(ax, (-5.3, 3.3), (-0.15, 1.45), xticks=[-4, -2, 2], yticks=[], xlabel="x", ylabel="y", grid=True)
    for lab in ax.get_xticklabels():
        lab.set_fontsize(12)
    lift_ylabel(ax)
    curve(ax, f0, -5.2, 3.2, c=GRAY, lw=1.6, ls="--")
    curve(ax, f1, -5.2, 3.2, c=BLUE)
    closedpt(ax, -2, 1); closedpt(ax, 0, 1, c=GRAY)
    ax.annotate("", xy=(-1.85, 1.2), xytext=(-0.15, 1.2),
                arrowprops=dict(arrowstyle="-|>", color=GREEN, lw=1.3, mutation_scale=10))
    ax.text(-1.0, 1.28, "2 left", fontsize=11, color=GREEN, ha="center", va="bottom")
    ax.text(1.35, 0.62, r"$\dfrac{1}{x^2+1}$", fontsize=11, color=GRAY, ha="left")
    ax.text(0.3, 1.1, "$(0,1)$", fontsize=11, ha="left", va="bottom", color=GRAY)
    ax.text(-5.3, 1.17, r"$\dfrac{1}{x^2+4x+5}$", fontsize=11, color=BLUE, ha="left", va="center")
    done(fig, "n12_shift")


if __name__ == "__main__":
    n11_limits(); n11_areas(); n12_shift()
