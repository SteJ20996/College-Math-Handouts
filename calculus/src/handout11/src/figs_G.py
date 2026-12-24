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
        fig.savefig(ROOT + '/preview/prevG_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# ---------- Lesson 13: flowchart for choosing a test ----------
def flow():
    W, H = 6.4, 4.95
    fig = plt.figure(figsize=(W, H))
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, W); ax.set_ylim(0, H); ax.axis("off")
    QF, QE = "#eef4fb", BLUE          # question boxes
    GF, GE = "#eaf7ef", GREEN         # an answer
    RF, RE = "#fdf0ee", RED           # diverges
    PF, PE = "#f7f1fa", "#6c3483"     # signs
    fs = 11.0

    def box(x, y, w, h, txt, fc, ec, bold=False):
        ax.add_patch(FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.02,rounding_size=0.08",
                                    fc=fc, ec=ec, lw=1.3, zorder=2))
        ax.text(x, y, txt, ha="center", va="center", fontsize=fs, zorder=3, linespacing=1.15,
                fontweight="bold" if bold else "normal")

    def arrow(p, q, lab=None, lpos=None, ha="left"):
        ax.annotate("", xy=q, xytext=p, arrowprops=dict(arrowstyle="-|>", color="#34495e", lw=1.3,
                                                        mutation_scale=13, shrinkA=0, shrinkB=0), zorder=1)
        if lab:
            ax.text(lpos[0], lpos[1], lab, fontsize=10.8, ha=ha, va="center", color="#34495e", style="italic", zorder=4)

    xl, wl = 1.55, 2.95      # left column (questions)
    xr, wr = 4.95, 2.75      # right column (answers)
    rows = [4.2, 3.52, 2.84, 2.16, 1.48, 0.8]
    hq = 0.5
    qs = [r"Is $\lim_{n\to\infty}\, a_n = 0$?",
          "Geometric, $p$-series,\nor telescoping?",
          "Some terms negative?\n(alternating or not)",
          "Factorials, or $n$\nin an exponent?",
          "Rational or algebraic\nexpression in $n$?",
          "$f(n)$ positive, decreasing,\nand easy to integrate?"]
    ans = [("Diverges by the\n$n$th term test", RF, RE, 0.5),
           ("Use its rule: $|r| < 1$,\n$p > 1$, or $\\lim\\, S_n$", GF, GE, 0.5),
           ("Test $\\Sigma\\, |a_n|$ with the steps\nbelow. Converges: absolutely.\nDiverges: alternating? Use AST.", PF, PE, 0.73),
           ("Ratio test", GF, GE, 0.38),
           ("Limit (or direct) comparison\nwith a $p$-series", GF, GE, 0.5),
           ("Integral test", GF, GE, 0.38)]
    for i, (y, q) in enumerate(zip(rows, qs)):
        box(xl, y, wl, hq, q, QF, QE)
        t, fc, ec, h = ans[i]
        box(xr, y, wr, h, t, fc, ec)
        arrow((xl + wl / 2, y), (xr - wr / 2, y), "no" if i == 0 else "yes", (xl + wl / 2 + 0.06, y + 0.13))
        if i < len(rows) - 1:
            arrow((xl, y - hq / 2), (xl, rows[i + 1] + hq / 2), "yes" if i == 0 else "no", (xl + 0.08, (y + rows[i + 1]) / 2))
    # last "no"
    yb = 0.16
    arrow((xl, rows[-1] - hq / 2), (xl, yb + 0.15), "no", (xl + 0.08, (rows[-1] - hq / 2 + yb + 0.15) / 2))
    box(xl, yb, wl, 0.3, "Compare with a simpler series", "#f2f3f4", GRAY)
    ax.text(xl, H - 0.08, "Start: a series $\\Sigma\\, a_n$", ha="center", va="top", fontsize=fs, fontweight="bold")
    arrow((xl, H - 0.3), (xl, rows[0] + hq / 2))
    done(fig, "q13_flow")


# ---------- Example 13.6: terms of a_n = n/(n^2 + 4) ----------
def terms():
    fig, ax = plt.subplots(figsize=(2.75, 1.7))
    ns = np.arange(1, 13)
    vals = ns / (ns**2 + 4.0)
    boxaxes(ax, (0, 12.8), (0, 0.29), xticks=[2, 4, 6, 8, 10, 12], yticks=[0.1, 0.2], xlabel="n", ylabel="")
    xs = np.linspace(0.8, 12.6, 300)
    ax.plot(xs, xs / (xs**2 + 4), color=GRAY, lw=1.0, ls=":", zorder=3)
    seqdots(ax, ns, vals, ms=5.5)
    ax.text(2.45, 0.262, "$a_2 = 0.25$", fontsize=10, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(1.45, 0.163, "$a_1 = 0.2$", fontsize=10, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(6.6, 0.215, r"$a_n = \dfrac{n}{n^2 + 4}$", fontsize=10.5, ha="left", va="center", bbox=WB, zorder=7)
    done(fig, "q13_terms")


if __name__ == "__main__":
    flow()
    terms()
