import sys
import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
try:
    from figlib import *
except SyntaxError:
    # shared figlib.py was mid-edit; load it with a working save()
    src = open(ROOT + '/src/figlib.py').read()
    src = src.replace('def save(fig, name):\n',
                      'def save(fig, name):\n    fig.savefig(OUT + name + ".svg", bbox_inches="tight", pad_inches=0.05)\n    plt.close(fig)\n\n', 1)
    exec(compile(src, 'figlib_patched', 'exec'))

import numpy as np
import matplotlib.pyplot as plt

LB = dict(fc="white", ec="none", pad=1.0, alpha=0.9)
PREVIEW = '--png' in sys.argv


def out(fig, name):
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prev_' + name + '.png', dpi=110, bbox_inches='tight')
    save(fig, name)


# ---------- Lesson 3, figure 1: position graph with turning points ----------
fig, ax = plt.subplots(figsize=(4.4, 2.75))
s = lambda t: t**3 - 9 * t**2 + 24 * t
boxaxes(ax, (0, 6.3), (0, 42), xticks=range(0, 7), yticks=range(0, 41, 10), xlabel="$t$", ylabel="$s$")
curve(ax, s, 0, 6, c=BLUE)
closedpt(ax, 2, 20, c=RED)
closedpt(ax, 4, 16, c=RED)
ax.annotate("turns at $t = 2$\n$s = 20$", xy=(2, 20), xytext=(0.35, 31), fontsize=10, color=RED, bbox=LB,
            arrowprops=dict(arrowstyle="-", color=RED, lw=0.8))
ax.annotate("turns at $t = 4$\n$s = 16$", xy=(4, 16), xytext=(4.25, 3.5), fontsize=10, color=RED, bbox=LB,
            arrowprops=dict(arrowstyle="-", color=RED, lw=0.8))
ax.text(5.05, 37, "$s(t)$", fontsize=11, color=BLUE, ha="right")
ax.text(1.55, 3.0, "rising:\nmoving right", fontsize=10, color=GRAY, ha="center", bbox=LB)
ax.text(3.0, 26, "falling:\nmoving left", fontsize=10, color=GRAY, ha="center", bbox=LB)
out(fig, "k03_position")

# ---------- Lesson 3, figure 2: motion diagram ----------
fig, ax = plt.subplots(figsize=(5.0, 2.05))
ax.set_xlim(-3, 40)
ax.set_ylim(-1.2, 3.6)
ax.axis("off")
ax.annotate("", xy=(39.5, 0), xytext=(-2, 0), arrowprops=dict(arrowstyle="->", color="k", lw=1.0))
for p in (0, 16, 20, 36):
    ax.plot([p, p], [-0.12, 0.12], color="k", lw=1)
    ax.text(p, -0.55, f"${p}$", ha="center", va="top", fontsize=10)
ax.text(39.6, -0.55, "$s$", ha="center", va="top", fontsize=12, style="italic")
y1, y2, y3 = 0.8, 1.7, 2.6
kw = dict(arrowstyle="-|>", color=BLUE, lw=1.8, mutation_scale=14)
ax.annotate("", xy=(20, y1), xytext=(0, y1), arrowprops=kw)
ax.annotate("", xy=(16, y2), xytext=(20, y2), arrowprops=kw)
ax.annotate("", xy=(36, y3), xytext=(16, y3), arrowprops=kw)
ax.plot([20, 20], [y1, y2], color=BLUE, lw=1.2, ls=":")
ax.plot([16, 16], [y2, y3], color=BLUE, lw=1.2, ls=":")
for (xx, yy) in ((0, y1), (20, y1), (16, y2), (36, y3)):
    ax.plot([xx], [yy], "o", ms=5, color=RED, zorder=5)
ax.text(-0.8, y1, "$t = 0$", ha="right", va="center", fontsize=10)
ax.text(21.0, y1 + 0.42, "$t = 2$", ha="left", va="center", fontsize=10)
ax.text(15.0, y2 + 0.05, "$t = 4$", ha="right", va="center", fontsize=10)
ax.text(36.8, y3, "$t = 6$", ha="left", va="center", fontsize=10)
ax.text(10, y1 - 0.36, "right", ha="center", va="center", fontsize=10, color=GRAY)
ax.text(18.3, y2 + 0.36, "left", ha="center", va="center", fontsize=10, color=GRAY)
ax.text(26, y3 - 0.36, "right", ha="center", va="center", fontsize=10, color=GRAY)
out(fig, "k03_motion")

# ---------- Lesson 3, figure 3: position graph to read ----------
fig, ax = plt.subplots(figsize=(4.4, 2.4))
xg = lambda t: t**3 / 4 - 3 * t**2 + 9 * t
boxaxes(ax, (0, 8.3), (-0.5, 10), xticks=range(0, 9), yticks=range(0, 11, 2), xlabel="$t$", ylabel="$x$")
curve(ax, xg, 0, 8, c=BLUE)
for tt in (2, 6):
    closedpt(ax, tt, xg(tt), c=BLUE)
ax.text(7.55, 9.2, "$x(t)$", fontsize=11, color=BLUE, ha="right")
out(fig, "k03_graph")

# ---------- Lesson 4, figure 1: velocity graph with speeding up / slowing down bands ----------
fig, ax = plt.subplots(figsize=(4.7, 2.9))
v = lambda t: 4 * np.sin(np.pi * t / 3)
boxaxes(ax, (0, 6.2), (-5.2, 6.9), xticks=[0, 1.5, 3, 4.5, 6], yticks=range(-4, 5, 2), xlabel="$t$", ylabel="$v$")
ax.set_xticklabels(["0", "1.5", "3", "4.5", "6"])
bands = [(0, 1.5, "speeding\nup", GREEN), (1.5, 3, "slowing\ndown", ORANGE),
         (3, 4.5, "speeding\nup", GREEN), (4.5, 6, "slowing\ndown", ORANGE)]
for a, b, lab, c in bands:
    ax.axvspan(a, b, color=c, alpha=0.10, zorder=0, lw=0)
    ax.text((a + b) / 2, 5.0, lab, ha="center", va="bottom", fontsize=10, color=c, linespacing=1.0)
curve(ax, v, 0, 6, c=BLUE)
ax.text(1.15, 1.0, "$v(t)$", fontsize=11, color=BLUE)
out(fig, "k04_velocity")

# ---------- Lesson 4, figure 2: piecewise linear velocity graph ----------
fig, ax = plt.subplots(figsize=(4.4, 2.25))
boxaxes(ax, (0, 8.3), (-3, 5), xticks=range(0, 9), yticks=range(-2, 5, 1), xlabel="$t$", ylabel="$v$")
ax.plot([0, 2, 4, 6, 8], [0, 4, 4, -2, 0], color=BLUE, lw=2.2, zorder=3)
ax.text(6.9, 1.0, "$v(t)$", fontsize=11, color=BLUE)
out(fig, "k04_vgraph")

# ---------- Lesson 4, figure 3: height of a ball ----------
fig, ax = plt.subplots(figsize=(4.3, 2.75))
h = lambda t: -16 * t**2 + 32 * t + 48
boxaxes(ax, (0, 3.4), (0, 82), xticks=[0, 0.5, 1, 1.5, 2, 2.5, 3], yticks=range(0, 81, 16), xlabel="$t$", ylabel="$h$")
ax.set_xticklabels(["0", "0.5", "1", "1.5", "2", "2.5", "3"])
curve(ax, h, 0, 3, c=BLUE)
closedpt(ax, 1, 64, c=RED)
closedpt(ax, 0, 48, c=BLUE)
closedpt(ax, 3, 0, c=BLUE)
ax.annotate("maximum height\n64 ft at $t = 1$", xy=(1, 64), xytext=(1.35, 70), fontsize=10, color=RED, bbox=LB,
            arrowprops=dict(arrowstyle="-", color=RED, lw=0.8))
ax.text(0.08, 40, "starts at 48 ft", fontsize=10, color=GRAY, bbox=LB)
ax.annotate("hits the ground\nat $t = 3$", xy=(3, 0), xytext=(1.4, 4), fontsize=10, color=GRAY, bbox=LB,
            arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.8))
out(fig, "k04_height")
print("done")
