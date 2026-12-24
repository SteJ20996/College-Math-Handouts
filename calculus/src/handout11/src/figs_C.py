import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
from matplotlib.patches import FancyBboxPatch

PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevC_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# ---------- Lesson 5: terms of n/(2n + 1) level off at 1/2, partial sums grow ----------
def panels():
    N = 12
    ns = list(range(1, N + 1))
    a = [n / (2 * n + 1) for n in ns]
    S = psums(a)
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(5.6, 2.25), gridspec_kw=dict(wspace=0.38))
    boxaxes(ax1, (0, 13), (0, 0.62), xticks=[2, 4, 6, 8, 10, 12], yticks=[0.25, 0.5],
            xlabel="n", ylabel="")
    ax1.set_yticklabels([r"$\dfrac{1}{4}$", r"$\dfrac{1}{2}$"])
    limline(ax1, 0.5, 0, 13)
    seqdots(ax1, ns, a, c=BLUE, ms=5)
    ax1.set_title(r"terms $a_n = \dfrac{n}{2n + 1}$", fontsize=11, pad=6)
    boxaxes(ax2, (0, 13), (0, 6.4), xticks=[2, 4, 6, 8, 10, 12], yticks=[1, 2, 3, 4, 5, 6],
            xlabel="n", ylabel="")
    seqdots(ax2, ns, S, c=ORANGE, ms=5)
    ax2.set_title(r"partial sums $S_n$", fontsize=11, pad=4)
    done(fig, "q05_panels")


# ---------- Lesson 5: flowchart for the nth term test ----------
def flow():
    fig, ax = plt.subplots(figsize=(3.0, 2.35))
    ax.set_xlim(-0.6, 10.6); ax.set_ylim(0, 9); ax.axis("off")

    def box(x, y, w, h, txt, fc, ec, fs=10.5):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.12,rounding_size=0.3",
                                    fc=fc, ec=ec, lw=1.3, zorder=3))
        ax.text(x, y, txt, ha="center", va="center", fontsize=fs, zorder=4, linespacing=1.25)

    def arrow(p, q, txt=None, tx=0, ty=0, ha="left"):
        ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color="k", lw=1.2), zorder=2)
        if txt:
            ax.text((p[0] + q[0]) / 2 + tx, (p[1] + q[1]) / 2 + ty, txt, fontsize=10, ha=ha, va="center",
                    bbox=WB, zorder=5)

    box(5, 7.7, 7.6, 1.5, r"Find $\lim_{n\to\infty}\, a_n$", "#eef4fb", BLUE)
    box(2.0, 2.0, 4.6, 2.0, "The series\ndiverges", "#fdf0ee", RED)
    box(8.0, 2.0, 4.9, 2.0, "No answer:\ntry another test", "#fef6e4", "#b9770e")
    arrow((3.6, 6.85), (2.0, 3.15), r"not $0$ or" "\n" "does not" "\n" "exist", tx=-0.5, ty=0.35, ha="right")
    arrow((6.4, 6.85), (8.0, 3.15), r"equal to $0$", tx=0.55, ty=0.35, ha="left")
    done(fig, "q05_flow")


# ---------- Lesson 6: rectangles of the integral test for f(x) = 1/x ----------
def rects():
    f = lambda x: 1.0 / x
    fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(5.8, 2.45), gridspec_kw=dict(wspace=0.22))
    for ax in (ax1, ax2):
        axes(ax, (-0.15, 7.6), (-0.04, 1.22), xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[0.5, 1],
             xlabel="x", ylabel="y")
        ax.set_yticklabels([r"$\dfrac{1}{2}$", "1"])
    # left: rectangle on [n, n + 1] with height f(n) = a_n (above the curve)
    for n in range(1, 7):
        h = f(n)
        ax1.add_patch(Rectangle((n, 0), 1, h, fc=LIGHTGREEN, ec=GREEN, lw=1.1, alpha=0.75, zorder=2))
    curve(ax1, f, 0.83, 7.5, c=BLUE, lw=2.0)
    for n, lab in ((1, "$a_1$"), (2, "$a_2$"), (3, "$a_3$")):
        ax1.text(n + 0.5, f(n) + 0.03, lab, fontsize=10, ha="center", va="bottom", color=GREEN, bbox=WB, zorder=7)
    ax1.set_title("rectangles above the curve", fontsize=10.5, pad=16)
    # right: rectangle on [n - 1, n] with height f(n) = a_n (below the curve)
    for n in range(2, 8):
        h = f(n)
        ax2.add_patch(Rectangle((n - 1, 0), 1, h, fc=LIGHTGREEN, ec=GREEN, lw=1.1, alpha=0.75, zorder=2))
    curve(ax2, f, 0.83, 7.5, c=BLUE, lw=2.0)
    for n, lab in ((2, "$a_2$"), (3, "$a_3$"), (4, "$a_4$")):
        ax2.text(n - 0.5, f(n) * 0.5, lab, fontsize=10, ha="center", va="center", color=GREEN, bbox=WB, zorder=7)
    ax2.text(2.55, 0.62, r"$y = f(x)$", fontsize=10, color=BLUE, ha="left", va="bottom", bbox=WB, zorder=7)
    ax1.text(3.1, 0.62, r"$y = f(x)$", fontsize=10, color=BLUE, ha="left", va="bottom", bbox=WB, zorder=7)
    ax2.set_title("rectangles below the curve", fontsize=10.5, pad=16)
    done(fig, "q06_rects")


# ---------- Lesson 6: f(x) = x e^(-x) rises, then decreases for x >= 1 ----------
def eventual():
    f = lambda x: x * np.exp(-x)
    fig, ax = plt.subplots(figsize=(2.55, 1.9))
    axes(ax, (-0.2, 7.4), (-0.03, 0.47), xticks=[1, 2, 3, 4, 5, 6, 7], yticks=[0.2, 0.4],
         xlabel="x", ylabel="y")
    ax.set_yticklabels(["0.2", "0.4"])
    curve(ax, f, 0, 7.3, c=BLUE, lw=2.0)
    ns = list(range(1, 8))
    seqdots(ax, ns, [f(n) for n in ns], c=ORANGE, ms=5.5, zorder=6)
    ax.text(1.35, 0.405, r"peak at $x = 1$", fontsize=10, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(3.6, 0.235, r"$y = x e^{-x}$", fontsize=10, color=BLUE, ha="left", va="center", bbox=WB, zorder=7)
    done(fig, "q06_eventual")


if __name__ == "__main__":
    panels(); flow(); rects(); eventual()
    print("ok")
