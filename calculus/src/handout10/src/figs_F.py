import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

# Figures for Lessons 11 and 12 (polar area). Names p11_*, p12_*.
PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)
DARK = "#5b8fd1"


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevF_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


def P(f, th):
    r = f(th)
    return r * np.cos(th), r * np.sin(th)


def lab(ax, x, y, s, c="k", fs=11, ha="center", va="center", bb=True):
    ax.text(x, y, s, fontsize=fs, color=c, ha=ha, va=va, zorder=8, bbox=WB if bb else None)


# ---------- Lesson 11: thin slices under r = 2 + cos(theta), pi/6 <= theta <= 2pi/3 ----------
def slices():
    f = lambda t: 2 + np.cos(t)
    a, b = np.pi / 6, 2 * np.pi / 3
    fig, ax = plt.subplots(figsize=(2.9, 2.7))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-1.4, 3.45); ax.set_ylim(-0.35, 3.4)
    ax.plot([-1.6, 3.15], [0, 0], color="#555555", lw=0.9, zorder=1)
    ax.plot(3.15, 0, ">", color="#555555", ms=5, zorder=1)
    n = 8
    edges = np.linspace(a, b, n + 1)
    for i in range(n):
        t0, t1 = edges[i], edges[i + 1]
        tm = (t0 + t1) / 2
        rr = f(tm)
        hl = (i == 5)
        ax.add_patch(Wedge((0, 0), rr, np.degrees(t0), np.degrees(t1),
                           fc=ORANGE if hl else LIGHTBLUE, ec="white" if not hl else "#a04000",
                           lw=0.8, alpha=0.85 if hl else 0.8, zorder=2 if not hl else 3))
    th = np.linspace(-0.05, np.pi * 0.86, 400)
    x, y = P(f, th)
    ax.plot(x, y, color=BLUE, lw=2.2, zorder=4)
    for t in (a, b):
        R = 3.1
        ax.plot([0, R * np.cos(t)], [0, R * np.sin(t)], color=GRAY, lw=1.1, ls="--", zorder=3)
    lab(ax, 3.1 * np.cos(a) + 0.02, 3.1 * np.sin(a) + 0.12, r"$\theta = \alpha$", fs=10.5, ha="left", va="bottom")
    lab(ax, 3.1 * np.cos(b) - 0.05, 3.1 * np.sin(b) + 0.08, r"$\theta = \beta$", fs=10.5, ha="right", va="bottom")
    lab(ax, 2.75, 0.62, r"$r = f(\theta)$", c=BLUE, fs=11, ha="left")
    # label the highlighted slice
    tm = (edges[5] + edges[6]) / 2
    rr = f(tm)
    ax.annotate("one slice: radius $f(\\theta)$, angle $\\Delta\\theta$", xy=(-0.02, 1.45), xytext=(1.05, 3.2),
                fontsize=10, color="#a04000", ha="center", va="center", zorder=8, bbox=WB,
                arrowprops=dict(arrowstyle="->", color="#a04000", lw=1.0))
    ax.plot([0], [0], "o", color="k", ms=4, zorder=6)
    lab(ax, 0.0, -0.18, "pole", fs=10, va="top", bb=False)
    done(fig, "p11_slices")


# ---------- Example 11.4: cardioid r = 1 + cos(theta) ----------
def cardioid():
    f = lambda t: 1 + np.cos(t)
    fig, ax = plt.subplots(figsize=(2.6, 2.3))
    polaraxes(ax, 2, rings=[1, 2], rays=12, ringlabels=False)
    ax.set_xlim(-1.05, 2.5); ax.set_ylim(-1.55, 1.7)
    ax.text(2.1, -0.07, "2", fontsize=10, ha="left", va="top", color="#444444", zorder=8)
    ax.text(-1.0, -0.07, "1", fontsize=10, ha="center", va="top", color="#444444", zorder=8)
    polarshade(ax, f, 0, np.pi, c=DARK, alpha=0.75)
    polarshade(ax, f, np.pi, 2 * np.pi, c=LIGHTBLUE, alpha=0.75)
    polarcurve(ax, f, 0, 2 * np.pi, arrows=[np.pi / 2, 3 * np.pi / 2])
    lab(ax, 0.75, 0.42, r"$0 \leq \theta \leq \pi$", fs=10)
    lab(ax, 1.2, 1.5, r"$r = 1 + \cos\theta$", c=BLUE, fs=11, ha="left")
    done(fig, "p11_cardioid")


# ---------- Example 11.5: rose r = cos(2 theta), one petal shaded ----------
def petal():
    f = lambda t: np.cos(2 * t)
    fig, ax = plt.subplots(figsize=(2.5, 2.4))
    polaraxes(ax, 1, rings=[1], rays=8, ringlabels=False)
    ax.set_xlim(-1.15, 1.15); ax.set_ylim(-1.15, 1.25)
    polarshade(ax, f, -np.pi / 4, np.pi / 4, c=DARK, alpha=0.75)
    polarcurve(ax, f, 0, 2 * np.pi, lw=2.0)
    for t in (np.pi / 4, -np.pi / 4):
        ax.plot([0, 1.08 * np.cos(t)], [0, 1.08 * np.sin(t)], color=ORANGE, lw=1.2, ls="--", zorder=4)
    lab(ax, 0.82, 0.95, r"$\theta = \dfrac{\pi}{4}$", c=ORANGE, fs=10.5)
    lab(ax, 0.82, -0.95, r"$\theta = -\dfrac{\pi}{4}$", c=ORANGE, fs=10.5)
    ax.text(-0.8, 0.8, "1", fontsize=10, ha="center", va="center", color="#444444", zorder=8,
            bbox=dict(fc="white", ec="none", pad=0.4, alpha=0.9))
    done(fig, "p11_petal")


# ---------- Example 11.7: inner loop of r = 1 + 2 cos(theta) ----------
def loop():
    f = lambda t: 1 + 2 * np.cos(t)
    fig, ax = plt.subplots(figsize=(2.7, 2.5))
    polaraxes(ax, 3, rings=[1, 2, 3], rays=12, ringlabels=False)
    ax.set_xlim(-1.2, 3.45); ax.set_ylim(-2.35, 2.5)
    for v in (-1, 2):
        ax.text(v, -0.08, f"{abs(v)}", fontsize=10, ha="center", va="top", color="#444444", zorder=8)
    polarshade(ax, f, 2 * np.pi / 3, 4 * np.pi / 3, c=ORANGE, alpha=0.6)
    polarcurve(ax, f, 0, 2 * np.pi, arrows=[np.pi / 3, np.pi, 5 * np.pi / 3])
    for t in (2 * np.pi / 3, 4 * np.pi / 3):
        ax.plot([0, 2.3 * np.cos(t)], [0, 2.3 * np.sin(t)], color=GRAY, lw=1.1, ls="--", zorder=4)
    lab(ax, -0.75, 2.12, r"$\theta = \dfrac{2\pi}{3}$", c=GRAY, fs=10.5)
    lab(ax, -0.75, -2.12, r"$\theta = \dfrac{4\pi}{3}$", c=GRAY, fs=10.5)
    lab(ax, 1.75, 2.3, r"$r = 1 + 2\cos\theta$", c=BLUE, fs=11, ha="left")
    ax.annotate("inner loop", xy=(0.45, 0.06), xytext=(1.6, -0.85), fontsize=10, color="#a04000",
                ha="center", va="center", zorder=8, bbox=WB,
                arrowprops=dict(arrowstyle="->", color="#a04000", lw=1.0))
    done(fig, "p11_loop")


# ---------- Example 12.2: inside r = 3 cos(theta), outside r = 1 + cos(theta) ----------
def cardcirc():
    R = lambda t: 3 * np.cos(t)
    r = lambda t: 1 + np.cos(t)
    fig, ax = plt.subplots(figsize=(2.8, 2.5))
    polaraxes(ax, 3, rings=[1, 2, 3], rays=12, ringlabels=False)
    ax.text(-1.0, -0.08, "1", fontsize=10, ha="center", va="top", color="#444444", zorder=8)
    ax.set_xlim(-1.5, 3.5); ax.set_ylim(-2.3, 2.3)
    polarshade(ax, R, -np.pi / 3, np.pi / 3, fin=r, c=DARK, alpha=0.75)
    polarcurve(ax, R, -np.pi / 2, np.pi / 2, c=RED, lw=2.0)
    polarcurve(ax, r, 0, 2 * np.pi, lw=2.0)
    for t in (np.pi / 3, -np.pi / 3):
        x0, y0 = 1.5 * np.cos(t), 1.5 * np.sin(t)
        closedpt(ax, x0, y0, "k")
    lab(ax, 0.55, 1.98, r"$(\dfrac{3}{2}, \dfrac{\pi}{3})$", fs=10.5)
    lab(ax, 0.55, -1.98, r"$(\dfrac{3}{2}, -\dfrac{\pi}{3})$", fs=10.5)
    lab(ax, 2.85, 1.72, r"$r = 3\cos\theta$", c=RED, fs=11)
    lab(ax, -0.35, 1.5, r"$r = 1 + \cos\theta$", c=BLUE, fs=11, ha="right")
    done(fig, "p12_cardcirc")


# ---------- Example 12.3: r = sin(theta) and r = cos(theta), inside both ----------
def twocircles():
    s = lambda t: np.sin(t)
    c = lambda t: np.cos(t)
    fig, ax = plt.subplots(figsize=(2.6, 2.5))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-0.62, 1.5); ax.set_ylim(-0.6, 1.25)
    ax.plot([-0.58, 1.22], [0, 0], color="#555555", lw=0.9, zorder=1)
    ax.plot([0, 0], [-0.56, 1.18], color="#555555", lw=0.9, zorder=1)
    polarshade(ax, s, 0, np.pi / 4, c=DARK, alpha=0.8)
    polarshade(ax, c, np.pi / 4, np.pi / 2, c=LIGHTBLUE, alpha=0.9)
    polarcurve(ax, s, 0, np.pi, lw=2.0)
    polarcurve(ax, c, -np.pi / 2, np.pi / 2, c=RED, lw=2.0)
    ax.plot([0, 0.95], [0, 0.95], color=ORANGE, lw=1.1, ls="--", zorder=4)
    closedpt(ax, 0.5, 0.5, "k")
    closedpt(ax, 0, 0, "k")
    lab(ax, 0.85, 0.6, r"$(\dfrac{\sqrt{2}}{2}, \dfrac{\pi}{4})$", fs=10, ha="left")
    lab(ax, -0.05, -0.12, "pole", fs=10, ha="right", va="top", bb=False)
    lab(ax, 0.98, 1.08, r"$\theta = \dfrac{\pi}{4}$", c=ORANGE, fs=10.5)
    lab(ax, -0.42, 1.12, r"$r = \sin\theta$", c=BLUE, fs=11, ha="center")
    lab(ax, 1.02, -0.42, r"$r = \cos\theta$", c=RED, fs=11, ha="left")
    done(fig, "p12_twocircles")


# ---------- Example 12.4: inside both r = 1 - cos(theta) and r = 1 ----------
def cardunit():
    k = lambda t: 1 - np.cos(t)
    one = lambda t: np.ones_like(t)
    fig, ax = plt.subplots(figsize=(2.7, 2.4))
    polaraxes(ax, 2, rings=[1, 2], rays=12, ringlabels=False)
    ax.set_xlim(-2.25, 1.35); ax.set_ylim(-1.6, 1.75)
    polarshade(ax, k, -np.pi / 2, np.pi / 2, c=DARK, alpha=0.8)
    polarshade(ax, one, np.pi / 2, 3 * np.pi / 2, c=LIGHTBLUE, alpha=0.85)
    polarcurve(ax, k, 0, 2 * np.pi, lw=2.0)
    th = np.linspace(0, 2 * np.pi, 300)
    ax.plot(np.cos(th), np.sin(th), color=RED, lw=2.0, zorder=3)
    closedpt(ax, 0, 1, "k"); closedpt(ax, 0, -1, "k")
    lab(ax, 0.28, 1.33, r"$(1, \dfrac{\pi}{2})$", fs=10.5, ha="left")
    lab(ax, 0.28, -1.33, r"$(1, \dfrac{3\pi}{2})$", fs=10.5, ha="left")
    lab(ax, -1.75, 1.5, r"$r = 1 - \cos\theta$", c=BLUE, fs=11)
    lab(ax, 1.05, 0.55, r"$r = 1$", c=RED, fs=11, ha="left")
    done(fig, "p12_cardunit")


# ---------- Example 12.5: inside r = 3 + 2 sin(theta), outside r = 4 ----------
def ap():
    f = lambda t: 3 + 2 * np.sin(t)
    four = lambda t: 4 * np.ones_like(t)
    fig, ax = plt.subplots(figsize=(2.9, 2.9))
    polaraxes(ax, 5, rings=[1, 2, 3, 4, 5], rays=12, ringlabels=False)
    ax.set_xlim(-5.3, 5.3); ax.set_ylim(-4.6, 5.8)
    polarshade(ax, f, np.pi / 6, 5 * np.pi / 6, fin=four, c=DARK, alpha=0.8)
    th = np.linspace(0, 2 * np.pi, 400)
    ax.plot(4 * np.cos(th), 4 * np.sin(th), color=RED, lw=2.0, zorder=3)
    polarcurve(ax, f, 0, 2 * np.pi, lw=2.2, arrows=[np.pi / 2 + 0.6, 3 * np.pi / 2])
    for t in (np.pi / 6, 5 * np.pi / 6):
        closedpt(ax, 4 * np.cos(t), 4 * np.sin(t), "k")
    lab(ax, 0, 4.45, "$S$", fs=12, bb=False)
    lab(ax, 2.6, 5.25, r"$r = 3 + 2\sin\theta$", c=BLUE, fs=11, ha="left")
    lab(ax, 3.55, -3.55, r"$r = 4$", c=RED, fs=11, ha="left")
    done(fig, "p12_ap")


if __name__ == "__main__":
    slices(); cardioid(); petal(); loop()
    cardcirc(); twocircles(); cardunit(); ap()
    print("ok")
