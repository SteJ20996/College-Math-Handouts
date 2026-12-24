import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevB_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# ---------- Lesson 3: the unit square cut in halves again and again ----------
def square():
    fig, ax = plt.subplots(figsize=(2.0, 2.0))
    ax.set_xlim(-0.03, 1.03); ax.set_ylim(-0.03, 1.03)
    ax.set_aspect("equal"); ax.axis("off")
    # pieces: alternate vertical and horizontal cuts of what is left
    x0, y0, w, h = 0.0, 0.0, 1.0, 1.0
    cols = [LIGHTBLUE, LIGHTGREEN, "#f8d9a8", LIGHTRED, "#d7c8e6", LIGHTBLUE, LIGHTGREEN, "#f8d9a8", LIGHTRED]
    labs = [r"$\dfrac{1}{2}$", r"$\dfrac{1}{4}$", r"$\dfrac{1}{8}$", r"$\dfrac{1}{16}$"]
    for k in range(9):
        if k % 2 == 0:   # cut the remaining piece with a vertical line, keep the left half
            pw, ph = w / 2, h
            px, py = x0, y0
            x0 = x0 + w / 2; w = w / 2
        else:            # cut with a horizontal line, keep the bottom half
            pw, ph = w, h / 2
            px, py = x0, y0
            y0 = y0 + h / 2; h = h / 2
        ax.add_patch(Rectangle((px, py), pw, ph, fc=cols[k], ec="k", lw=0.9, zorder=2))
        if k < len(labs):
            ax.text(px + pw / 2, py + ph / 2, labs[k], ha="center", va="center", fontsize=11 if k < 2 else 9.5, zorder=4)
    ax.add_patch(Rectangle((x0, y0), w, h, fc="white", ec="k", lw=0.9, zorder=2))
    ax.add_patch(Rectangle((0, 0), 1, 1, fc="none", ec="k", lw=1.6, zorder=5))
    done(fig, "q03_square")


# ---------- Lesson 3: terms and partial sums of the series of 1/2^n ----------
def psums_half():
    fig, ax = plt.subplots(figsize=(3.1, 2.15))
    ns = np.arange(1, 11)
    a = 0.5 ** ns
    S = np.array(psums(a))
    axes(ax, (0, 11.2), (0, 1.22), xticks=range(1, 11), yticks=[0.5, 1], xlabel="n", ylabel="")
    ax.set_yticklabels([r"$\dfrac{1}{2}$", "1"])
    limline(ax, 1, 0, 11, label=None)
    seqdots(ax, ns, a, c=ORANGE, ms=5.5)
    seqdots(ax, ns, S, c=BLUE, ms=5.5)
    ax.text(4.3, 0.70, "partial sums $S_n$", fontsize=10, color=BLUE, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(3.3, 0.30, "terms $a_n$", fontsize=10, color=ORANGE, ha="left", va="center", bbox=WB, zorder=7)
    ax.text(10.8, 1.06, "$y = 1$", fontsize=10, ha="right", va="bottom", bbox=WB, zorder=7)
    done(fig, "q03_psums")


# ---------- Lesson 4: partial sums for r = 1/2 and r = -1/2 (first term 1) ----------
def geo_psums():
    fig, (a1, a2) = plt.subplots(1, 2, figsize=(5.8, 2.15))
    ns = np.arange(1, 11)
    for ax, r, L, lab, ylim, yt, ytl in (
            (a1, 0.5, 2.0, r"$r = \frac{1}{2}$, sum $2$", (0, 2.45), [1, 2], ["1", "2"]),
            (a2, -0.5, 2 / 3, r"$r = -\frac{1}{2}$, sum $\frac{2}{3}$", (0, 1.22), [2 / 3, 1],
             [r"$\frac{2}{3}$", "1"])):
        terms = [r ** (n - 1) for n in ns]
        S = psums(terms)
        axes(ax, (0, 11.2), ylim, xticks=range(1, 11), yticks=yt, xlabel="n", ylabel="$S_n$")
        ax.set_yticklabels(ytl)
        limline(ax, L, 0, 11)
        if r < 0:
            ax.plot(ns, S, color=BLUE, lw=0.8, alpha=0.55, zorder=4)
        seqdots(ax, ns, S, c=BLUE, ms=5.5)
        ax.text(10.9, ylim[1] * 0.97, lab, fontsize=10.5, ha="right", va="top", bbox=WB, zorder=7)
    done(fig, "q04_psums")


# ---------- Lesson 4: the bouncing ball, heights 10, 7.5, 5.625, ... ----------
def ball():
    fig, ax = plt.subplots(figsize=(3.6, 2.0))
    ax.set_xlim(-0.15, 13.4); ax.set_ylim(-0.2, 11.6)
    for s in ("top", "right"):
        ax.spines[s].set_visible(False)
    ax.set_xticks([])
    ax.set_yticks([0, 5, 7.5, 10])
    ax.set_yticklabels(["0", "5", "7.5", "10"])
    ax.set_ylabel("height (ft)", fontsize=10.5, labelpad=2)
    ax.grid(True, axis="y", color="#dddddd", linewidth=0.6, zorder=0)
    # first drop: half parabola from (0, 10) to (w0, 0)
    g = 1.0
    w0 = np.sqrt(10) * 0.55
    xs = np.linspace(0, w0, 100)
    ax.plot(xs, 10 * (1 - (xs / w0) ** 2), color=BLUE, lw=2.0, zorder=3)
    x = w0
    h = 10.0
    for k in range(5):
        h *= 0.75
        w = np.sqrt(h) * 0.55   # half width of the arc
        xs = np.linspace(x, x + 2 * w, 120)
        ax.plot(xs, h * (1 - ((xs - x - w) / w) ** 2), color=BLUE, lw=2.0, zorder=3)
        if k < 2:
            ax.plot([x + w, x + w], [0, h], ls=":", color=GRAY, lw=1.1, zorder=2)
        x += 2 * w
    closedpt(ax, 0, 10, ORANGE)
    ax.text(0.35, 10.25, "dropped from $10$", fontsize=10, ha="left", va="bottom", bbox=WB, zorder=7)
    h1 = 7.5; w1 = np.sqrt(h1) * 0.55
    ax.text(w0 + w1 + 0.12, 7.75, "$7.5$", fontsize=10, ha="left", va="bottom", bbox=WB, zorder=7)
    h2 = 5.625; w2 = np.sqrt(h2) * 0.55
    ax.text(w0 + 2 * w1 + w2 + 0.12, 5.85, "$5.625$", fontsize=10, ha="left", va="bottom", bbox=WB, zorder=7)
    ax.axhline(0, color="k", lw=1.0, zorder=1)
    done(fig, "q04_ball")


if __name__ == "__main__":
    square(); psums_half(); geo_psums(); ball()
    print("ok")
