import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

PREVIEW = len(sys.argv) > 1


def ylab(ax, text):
    """y-axis label placed above the arrow head so they do not touch."""
    ax.text(0, 1.10, text, transform=ax.get_xaxis_transform(), va="bottom", ha="center", fontsize=12)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(11.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevA_' + name + ".png", dpi=120, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# ---------- Lesson 1: rate dA/dt = 5 - 0.2 A plotted against A ----------
def pond():
    fig, ax = plt.subplots(figsize=(2.6, 2.0))
    axes(ax, (0, 46), (-6.2, 6.5), xticks=[10, 25, 40], yticks=[-4, -2, 2, 4, 6], xlabel="A", ylabel="")
    ylab(ax, r"$\dfrac{dA}{dt}$")
    R = lambda A: 5 - 0.2 * A
    A = np.linspace(0, 42, 400)
    ax.fill_between(A, R(A), 0, where=R(A) >= 0, color=LIGHTGREEN, alpha=0.8, lw=0, zorder=1, interpolate=True)
    ax.fill_between(A, R(A), 0, where=R(A) < 0, color=LIGHTRED, alpha=0.8, lw=0, zorder=1, interpolate=True)
    curve(ax, R, 0, 42)
    closedpt(ax, 25, 0, RED)
    ax.text(0.9, 1.15, "$A$\nincreases", fontsize=10, color=GREEN, ha="left", va="center", linespacing=1.1)
    ax.text(44, -5.3, "$A$ decreases", fontsize=10, color=RED, ha="right", va="center")
    done(fig, "p01_pond")


# ---------- Lesson 1: rumor rate dy/dt = 0.1 y (10 - y) ----------
def rumor():
    fig, ax = plt.subplots(figsize=(2.6, 2.0))
    axes(ax, (0, 12.6), (0, 3.3), xticks=[2, 5, 8, 10], yticks=[1, 2.5], xlabel="y", ylabel="")
    ylab(ax, r"$\dfrac{dy}{dt}$")
    ax.set_yticklabels(["1", "2.5"])
    R = lambda y: 0.1 * y * (10 - y)
    curve(ax, R, 0, 10)
    ax.plot([5, 5], [0, 2.5], ls="--", color=GRAY, lw=1.0, zorder=2)
    closedpt(ax, 5, 2.5, RED)
    ax.text(5.35, 2.72, "fastest", fontsize=10, color=RED, ha="left")
    closedpt(ax, 0, 0, GREEN); closedpt(ax, 10, 0, GREEN)
    ax.text(10.25, 0.3, "rate 0", fontsize=10, color=GREEN, ha="left")
    done(fig, "p01_rumor")


# ---------- Lesson 2: the family y = C e^(2x), particular solution through (0, 5) ----------
def family_exp():
    fig, ax = plt.subplots(figsize=(2.5, 2.6))
    boxaxes(ax, (-2.5, 1.2), (-8, 8.5), xticks=[-2, -1, 0, 1], yticks=[-6, -3, 0, 3, 6])
    for C in [-3, -2, -1, -0.5, 0.5, 1, 2, 3]:
        xm = min(1.2, 0.5 * np.log(8.4 / abs(C)))
        curve(ax, lambda x, C=C: C * np.exp(2 * x), -2.5, xm, c=GRAY, lw=1.2)
    ax.plot([-2.5, 1.2], [0, 0], color=GRAY, lw=1.2, zorder=3)
    xm = 0.5 * np.log(8.4 / 5)
    curve(ax, lambda x: 5 * np.exp(2 * x), -2.5, xm, c=RED, lw=2.4)
    closedpt(ax, 0, 5, RED)
    ax.text(-0.25, 4.7, "$(0, 5)$", fontsize=11.5, color=RED, ha="right", va="top", zorder=7)
    ax.text(-1.3, 6.6, r"$y = 5e^{2x}$", fontsize=11.5, color=RED, ha="center", bbox=dict(fc="white", ec="none", pad=1.0), zorder=7)
    done(fig, "p02_family_exp")


# ---------- Lesson 2: the family y = x^2 + C, particular solution through (1, 3) ----------
def family_par():
    fig, ax = plt.subplots(figsize=(2.5, 2.6))
    boxaxes(ax, (-2.6, 2.6), (-3.5, 7.5), xticks=[-2, -1, 0, 1, 2], yticks=[-2, 0, 2, 4, 6])
    for C in [-3, -2, -1, 0, 4, 5]:
        xm = min(2.6, np.sqrt(max(7.4 - C, 0)))
        curve(ax, lambda x, C=C: x**2 + C, -xm, xm, c=GRAY, lw=1.2)
    xm = np.sqrt(7.4 - 2)
    curve(ax, lambda x: x**2 + 2, -xm, xm, c=RED, lw=2.4)
    closedpt(ax, 1, 3, RED)
    ax.text(0.86, 3.3, "$(1, 3)$", fontsize=11.5, color=RED, ha="right", va="center", zorder=7)
    done(fig, "p02_family_par")


pond(); rumor(); family_exp(); family_par()
