import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

PREVIEW = len(sys.argv) > 1


def done(fig, name):
    for a in fig.axes:
        for tl in a.get_xticklabels() + a.get_yticklabels():
            tl.set_fontsize(max(10.5, tl.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevE_' + name + ".png", dpi=120, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# the same right sides are used by the check scripts
def F_frq(x, y):
    return (1 - x) * y ** 2


k_cof = np.log(1.5) / 10


# ---------- 1. cooling and warming toward room temperature ----------
fig, ax = plt.subplots(figsize=(3.4, 2.9))
boxaxes(ax, (0, 80), (0, 205), xticks=range(0, 81, 20), yticks=range(0, 201, 40), xlabel="t", ylabel="T")
ax.axhline(70, color=GRAY, lw=1.3, ls="--", zorder=2)
curve(ax, lambda t: 70 + 120 * np.exp(-k_cof * t), 0, 80, c=RED)
curve(ax, lambda t: 70 - 30 * np.exp(-k_cof * t), 0, 80, c=BLUE)
closedpt(ax, 0, 190, RED); closedpt(ax, 10, 150, RED); closedpt(ax, 0, 40, BLUE)
FS = 12.5   # printed at about 2.7 in wide, so 12.5 pt here is about 10 pt on the page
ax.tick_params(labelsize=FS)
ax.text(13, 160, "(10, 150)", fontsize=FS, color=RED, ha="left", va="bottom")
ax.text(42, 114, "coffee", fontsize=FS, color=RED, ha="left")
ax.text(36, 26, "cold drink", fontsize=FS, color=BLUE, ha="left")
ax.text(3, 74, "room, 70°F", fontsize=FS - 0.5, color=GRAY, ha="left", va="bottom", bbox=dict(facecolor="white", edgecolor="none", pad=1.0), zorder=5)
ax.set_xlabel("t (minutes)", fontsize=FS, labelpad=1)
ax.set_ylabel("T", fontsize=FS + 1, style="italic", rotation=0, labelpad=10)
done(fig, "p09_cool")


# ---------- 2. FRQ part (a): nine-point slope field ----------
fig, ax = plt.subplots(figsize=(3.0, 3.0))
boxaxes(ax, (-1.6, 1.6), (-1.6, 1.6), xticks=[-1, 0, 1], yticks=[-1, 0, 1])
for ln in list(ax.lines):
    ln.remove()   # no axis lines here, so the zero slopes on y = 0 stay visible
ax.set_aspect("equal")
ax.plot([a for a in (-1, 0, 1) for b in (-1, 0, 1)], [b for a in (-1, 0, 1) for b in (-1, 0, 1)], "o", ms=3, color="#34495e", zorder=4)
slopefield(ax, F_frq, [-1, 0, 1], [-1, 0, 1], L=0.6, lw=1.8)
done(fig, "p09_frq9")


# ---------- 3. FRQ: field, solution through (0, 2), tangent line ----------
fig, ax = plt.subplots(figsize=(2.8, 3.6))
boxaxes(ax, (-1.3, 1.45), (-0.5, 4.5), xticks=[-1, 0, 1], yticks=[0, 1, 2, 3, 4])
ax.set_aspect("equal")
ax.axvline(1, color=GRAY, lw=1.2, ls="--", zorder=2)
xs = [-1, -0.5, 0, 0.5, 1]
ys = [0, 0.5, 1, 1.5, 2, 2.5, 3, 3.5, 4]
slopefield(ax, F_frq, xs, ys, L=0.6, lw=1.0, c="#7f8c8d")
curve(ax, lambda x: 2 + 4 * x, -0.45, 0.55, c=RED, lw=1.6)
solcurve(ax, F_frq, 0, 2.0, -1.25, 0.99, ylim=(-0.5, 4.5))
ax.text(1, 4.58, "x = 1", fontsize=10.5, color=GRAY, ha="center", va="bottom", style="italic", clip_on=False)
done(fig, "p09_frqsol")
print("figures done")
