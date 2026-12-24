import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *
import numpy as np

# MC slope field: dy/dx = x - y on a 5 x 5 grid
fig, ax = plt.subplots(figsize=(3.0, 3.0))
axes(ax, (-2.6, 2.6), (-2.6, 2.6), xticks=[-2, -1, 1, 2], yticks=[-2, -1, 1, 2], ticklabels=False)
slopefield(ax, lambda x, y: x - y, [-2, -1, 0, 1, 2], [-2, -1, 0, 1, 2], L=0.5)
save(fig, "mc_slopefield")

# FRQ 2 region R: f = 6 - x^2, g = e^{x/2}
from scipy.optimize import brentq
f = lambda x: 6 - x * x; g = lambda x: np.exp(x / 2)
a = brentq(lambda x: f(x) - g(x), 0, 3)
fig, ax = plt.subplots(figsize=(3.4, 3.4))
axes(ax, (-0.6, 2.9), (-0.4, 6.9), xticks=[1, 2], yticks=[1, 2, 3, 4, 5])
between(ax, f, g, 0, a)
curve(ax, f, -0.3, 2.62, c=BLUE)
curve(ax, g, -0.5, 2.8, c=RED)
ax.text(0.55, 3.4, "$R$", fontsize=14, ha="center", va="center")
ax.text(1.3, 5.0, r"$y=6-x^2$", fontsize=11, color=BLUE, ha="left")
ax.text(2.3, 2.45, r"$y=e^{x/2}$", fontsize=11, color=RED, ha="left")
save(fig, "frq2_region")

# FRQ 3 graph of f on [-4, 6]
fig, ax = plt.subplots(figsize=(5.6, 3.0))
axes(ax, (-4.6, 6.6), (-2.6, 2.8), xticks=[-4, -3, -2, -1, 1, 2, 3, 4, 5, 6], yticks=[-2, -1, 1, 2])
ax.plot([-4, -2], [2, 0], color=BLUE, lw=2.4, zorder=3)
t = np.linspace(-2, 2, 400); ax.plot(t, -np.sqrt(np.maximum(4 - t * t, 0)), color=BLUE, lw=2.4, zorder=3)
ax.plot([2, 4, 6], [0, 2, 2], color=BLUE, lw=2.4, zorder=3)
for p in [(-4, 2), (6, 2)]:
    closedpt(ax, *p)
ax.text(5.0, 2.25, "$y=f(x)$", fontsize=11, color=BLUE, ha="center", va="bottom")
ax.set_aspect("equal")
ax.set_xticklabels(["$-4$", "$-3$", "", "$-1$", "$1$", "", "$3$", "$4$", "$5$", "$6$"])
ax.set_yticklabels(["", "$-1$", "$1$", "$2$"])
for x0, s0 in ((-1.72, "$-2$"), (1.78, "$2$")):
    ax.text(x0, 0.12, s0, fontsize=10, ha="center", va="bottom")
save(fig, "frq3_graph")

# FRQ 4 blank dot grid for the slope field (x = -1, 0, 1; y = 1, 2, 3)
fig, ax = plt.subplots(figsize=(3.0, 3.0))
axes(ax, (-1.7, 1.7), (-0.3, 3.7), xticks=[-1, 1], yticks=[1, 2, 3])
ax.set_yticklabels([])
for y0 in (1, 2, 3):
    ax.text(-0.42, y0, f"${y0}$", fontsize=10, ha="right", va="center")
for x0 in (-1, 0, 1):
    for y0 in (1, 2, 3):
        ax.plot([x0], [y0], "o", ms=4, color="k", zorder=5)
save(fig, "frq4_grid")

# Answer key: FRQ 4 filled slope field
fig, ax = plt.subplots(figsize=(3.0, 3.0))
axes(ax, (-1.7, 1.7), (-0.3, 3.7), xticks=[-1, 1], yticks=[1, 2, 3])
ax.set_yticklabels([])
for y0 in (1, 2, 3):
    ax.text(-0.42, y0, f"${y0}$", fontsize=10, ha="right", va="center")
slopefield(ax, lambda x, y: (1 + x) * (3 - y), [-1, 0, 1], [1, 2, 3], L=0.6, dot=True)
save(fig, "frq4_key")
print("ok")
