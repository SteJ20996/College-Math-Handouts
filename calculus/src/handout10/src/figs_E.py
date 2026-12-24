import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

# Figures for Lessons 9 and 10 (polar coordinates, polar graphs, derivatives of polar curves).
PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.92)
PI = np.pi


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevE_' + name + ".png", dpi=220, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


ANG = [r"$0$", r"$\dfrac{\pi}{6}$", r"$\dfrac{\pi}{3}$", r"$\dfrac{\pi}{2}$", r"$\dfrac{2\pi}{3}$", r"$\dfrac{5\pi}{6}$",
       r"$\pi$", r"$\dfrac{7\pi}{6}$", r"$\dfrac{4\pi}{3}$", r"$\dfrac{3\pi}{2}$", r"$\dfrac{5\pi}{3}$", r"$\dfrac{11\pi}{6}$"]


def anglabels(ax, R, fs=10, which=range(12)):
    for i in which:
        a = i * PI / 6
        ax.text(R * np.cos(a), R * np.sin(a), ANG[i], fontsize=fs, ha="center", va="center", color="#444444", zorder=2)


def ringlab(ax, rings, ang, fs=10, off=(0.0, 0.0), ha="left", va="center"):
    for r0 in rings:
        ax.text(r0 * np.cos(ang) + off[0], r0 * np.sin(ang) + off[1], f"{r0:g}", fontsize=fs, ha=ha, va=va,
                color="#444444", zorder=2, bbox=dict(fc="white", ec="none", pad=0.3, alpha=0.85))


def P(r, th):
    return (r * np.cos(th), r * np.sin(th))


def mark(ax, r, th, c=BLUE, s="o", ms=6.5):
    x, y = P(r, th)
    ax.plot([x], [y], s, ms=ms, mfc=c, mec=c, zorder=6)


def lab(ax, x, y, text, c="k", fs=10.5, ha="center", va="center"):
    ax.text(x, y, text, fontsize=fs, color=c, ha=ha, va=va, bbox=WB, zorder=8)


# ---------- Example 9.1: points on a polar grid ----------
def points():
    fig, ax = plt.subplots(figsize=(2.75, 2.75))
    polaraxes(ax, 3, rings=[1, 2, 3], rays=12, pad=1.26)
    anglabels(ax, 3.5)
    # negative r: dashed ray at pi/3 and the opposite ray
    ax.plot([0, 2.9 * np.cos(PI / 3)], [0, 2.9 * np.sin(PI / 3)], color=ORANGE, lw=1.0, ls="--", zorder=2)
    ax.plot([0, -2.0 * np.cos(PI / 3)], [0, -2.0 * np.sin(PI / 3)], color=RED, lw=1.6, zorder=3)
    mark(ax, 2, PI / 6, BLUE); lab(ax, *np.add(P(2, PI / 6), (0.12, -0.42)), "$A$", BLUE, 11)
    mark(ax, 3, 5 * PI / 6, BLUE); lab(ax, *np.add(P(3, 5 * PI / 6), (0.45, 0.02)), "$B$", BLUE, 11)
    mark(ax, 1, 3 * PI / 2, BLUE); lab(ax, 0.38, -1.1, "$C$", BLUE, 11)
    mark(ax, -2, PI / 3, RED); lab(ax, *np.add(P(-2, PI / 3), (-0.45, 0.05)), "$D$", RED, 11)
    done(fig, "p09_points")


# ---------- polar and x-y coordinates of one point ----------
def tri():
    fig, ax = plt.subplots(figsize=(2.2, 1.8))
    ax.set_aspect("equal"); ax.axis("off")
    ax.set_xlim(-0.45, 3.35); ax.set_ylim(-0.45, 2.55)
    ax.annotate("", xy=(3.3, 0), xytext=(-0.3, 0), arrowprops=dict(arrowstyle="-|>", color="k", lw=0.9))
    ax.annotate("", xy=(0, 2.5), xytext=(0, -0.3), arrowprops=dict(arrowstyle="-|>", color="k", lw=0.9))
    ax.text(3.32, -0.12, "$x$", fontsize=12, ha="left", va="top")
    ax.text(0.1, 2.48, "$y$", fontsize=12, ha="left", va="top")
    x0, y0 = 2.4, 1.6
    ax.plot([0, x0], [0, y0], color=BLUE, lw=2.0, zorder=3)
    ax.plot([x0, x0], [0, y0], color=GREEN, lw=1.5, ls="--", zorder=3)
    closedpt(ax, x0, y0)
    a = np.linspace(0, np.arctan2(y0, x0), 40)
    ax.plot(0.6 * np.cos(a), 0.6 * np.sin(a), color=ORANGE, lw=1.3)
    ax.text(0.74, 0.2, r"$\theta$", fontsize=12, color=ORANGE, ha="left", va="center")
    ax.text(1.05, 0.95, "$r$", fontsize=12, color=BLUE, ha="right", va="bottom")
    ax.text(1.2, -0.08, "$x$", fontsize=11, color=GREEN, ha="center", va="top")
    ax.text(x0 + 0.1, 0.8, "$y$", fontsize=11, color=GREEN, ha="left", va="center")
    ax.text(x0 - 0.05, y0 + 0.12, r"$P$", fontsize=11, ha="right", va="bottom")
    ax.text(-0.08, -0.08, "$O$", fontsize=11, ha="right", va="top")
    done(fig, "p09_tri")


# ---------- Example 9.4: r = 2 sin(theta) from a table ----------
def circ():
    fig, ax = plt.subplots(figsize=(2.3, 2.3))
    polaraxes(ax, 2.0, rings=[1, 2], rays=8, pad=1.12)
    f = lambda t: 2 * np.sin(t)
    polarcurve(ax, f, 0, PI, arrows=[PI / 8, 3 * PI / 8, 5 * PI / 8, 7 * PI / 8])
    for th in [0, PI / 4, PI / 2, 3 * PI / 4]:
        mark(ax, f(th), th, ORANGE)
    lab(ax, 1.22, 1.2, r"$\dfrac{\pi}{4}$", ORANGE, 11, ha="left")
    lab(ax, 0.3, 2.22, r"$\dfrac{\pi}{2}$", ORANGE, 11, ha="left")
    lab(ax, -1.22, 1.2, r"$\dfrac{3\pi}{4}$", ORANGE, 11, ha="right")
    lab(ax, -0.6, -0.3, r"$0, \pi$", ORANGE, 11)
    done(fig, "p09_circle")


# ---------- Example 9.5: cardioid r = 1 + cos(theta) ----------
def cardioid():
    fig, ax = plt.subplots(figsize=(2.45, 2.2))
    polaraxes(ax, 2.0, rings=[1, 2], rays=12, pad=1.1, ringlabels=False)
    ax.set_xlim(-1.15, 2.4); ax.set_ylim(-1.6, 1.6)
    ringlab(ax, [1, 2], 0, off=(0.05, -0.2), ha="left", va="top")
    f = lambda t: 1 + np.cos(t)
    polarcurve(ax, f, 0, 2 * PI, arrows=[PI / 6, 5 * PI / 6, 7 * PI / 6, 11 * PI / 6])
    for th in [0, PI / 3, PI / 2, 2 * PI / 3]:
        mark(ax, f(th), th, ORANGE)
    lab(ax, 2.05, 0.28, r"$0$", ORANGE, 11, ha="left")
    lab(ax, 0.95, 1.38, r"$\dfrac{\pi}{3}$", ORANGE, 11, ha="left")
    lab(ax, -0.12, 1.22, r"$\dfrac{\pi}{2}$", ORANGE, 11, ha="right")
    lab(ax, -0.42, 0.62, r"$\dfrac{2\pi}{3}$", ORANGE, 11, ha="right")
    lab(ax, -0.42, 0.0, r"$\pi$", ORANGE, 11, ha="right")
    done(fig, "p09_cardioid")


# ---------- Example 9.6: limacon r = 1 + 2 cos(theta) with inner loop ----------
def limacon():
    fig, ax = plt.subplots(figsize=(2.6, 2.4))
    polaraxes(ax, 3.0, rings=[1, 2, 3], rays=12, pad=1.1, ringlabels=False)
    ringlab(ax, [2, 3], 0, off=(0.06, -0.25), ha="left", va="top")
    ax.set_xlim(-1.05, 3.45); ax.set_ylim(-2.25, 2.25)
    f = lambda t: 1 + 2 * np.cos(t)
    polarcurve(ax, f, 0, 2 * PI / 3, arrows=[PI / 4])
    polarcurve(ax, f, 4 * PI / 3, 2 * PI, arrows=[7 * PI / 4])
    polarcurve(ax, f, 2 * PI / 3, 4 * PI / 3, c=RED, arrows=[0.9 * PI, 1.1 * PI])
    mark(ax, 3, 0, ORANGE); mark(ax, 1, PI / 2, ORANGE); mark(ax, -1, PI, RED)
    closedpt(ax, 0, 0, GRAY)
    lab(ax, 3.12, 0.3, r"$0$", ORANGE, 11, ha="left")
    lab(ax, -0.12, 1.18, r"$\dfrac{\pi}{2}$", ORANGE, 11, ha="right")
    lab(ax, 1.22, 0.32, r"$\theta = \pi$", RED, 10.5, ha="left")
    done(fig, "p09_limacon")


# ---------- roses and the spiral ----------
def roses():
    fig, axs = plt.subplots(1, 3, figsize=(6.3, 2.25), gridspec_kw=dict(wspace=0.12))
    ax = axs[0]
    polaraxes(ax, 1.0, rings=[1], rays=8, pad=1.25, ringlabels=False)
    ringlab(ax, [1], -PI / 2, off=(0.05, -0.08), ha="left", va="top")
    polarcurve(ax, lambda t: np.cos(2 * t), 0, 2 * PI, arrows=[PI / 8, 3 * PI / 8 + PI / 4])
    ax.set_title(r"$r = \cos 2\theta$: 4 petals", fontsize=11, pad=2)
    ax = axs[1]
    polaraxes(ax, 1.0, rings=[1], rays=12, pad=1.25, ringlabels=False)
    ringlab(ax, [1], 0, off=(0.02, -0.06), ha="left", va="top")
    polarcurve(ax, lambda t: np.sin(3 * t), 0, PI, arrows=[PI / 12, PI / 3 + PI / 12, 2 * PI / 3 + PI / 12])
    ax.set_title(r"$r = \sin 3\theta$: 3 petals", fontsize=11, pad=2)
    ax = axs[2]
    polaraxes(ax, 12.6, rings=[4, 8, 12], rays=8, pad=1.08, ringlabels=False)
    polarcurve(ax, lambda t: t, 0, 4 * PI, arrows=[PI, 2.5 * PI, 3.5 * PI])
    ax.set_title(r"$r = \theta$, $0 \leq \theta \leq 4\pi$", fontsize=11, pad=2)
    done(fig, "p09_roses")


# ---------- Example 10.2: spiral r = theta with the tangent line at theta = pi/2 ----------
def spiral_tan():
    fig, ax = plt.subplots(figsize=(2.5, 2.5))
    polaraxes(ax, 6.0, rings=[2, 4, 6], rays=8, pad=1.12, ringlabels=False)
    ax.set_ylim(-5.3, 5.1)
    ringlab(ax, [2, 4, 6], -PI / 2, off=(0.2, 0.0), ha="left", va="center")
    polarcurve(ax, lambda t: t, 0, 2 * PI, arrows=[PI / 4, 1.25 * PI, 1.75 * PI])
    xs = np.linspace(-4.2, 4.2, 10)
    ax.plot(xs, PI / 2 - 2 / PI * xs, color=RED, lw=1.5, zorder=4)
    closedpt(ax, 0, PI / 2, RED)
    lab(ax, 2.5, 2.75, r"$\left(0, \dfrac{\pi}{2}\right)$", RED, 10.5)
    lab(ax, -3.6, 4.5, "tangent", RED, 10.5, ha="left")
    done(fig, "p10_spiral")


def tick(ax, x, y, horizontal, c, L=0.45):
    if horizontal:
        ax.plot([x - L, x + L], [y, y], color=c, lw=2.0, zorder=5)
    else:
        ax.plot([x, x], [y - L, y + L], color=c, lw=2.0, zorder=5)


# ---------- Example 10.3: r = 2 sin(theta), horizontal and vertical tangents ----------
def circ_hv():
    fig, ax = plt.subplots(figsize=(2.2, 2.2))
    polaraxes(ax, 2.0, rings=[1, 2], rays=8, pad=1.15, ringlabels=False)
    ax.set_ylim(-0.7, 2.45)
    polarcurve(ax, lambda t: 2 * np.sin(t), 0, PI, arrows=[PI / 8, 5 * PI / 8])
    for (x, y) in [(0, 0), (0, 2)]:
        tick(ax, x, y, True, GREEN); ax.plot([x], [y], "s", ms=6, color=GREEN, zorder=6)
    for (x, y) in [(1, 1), (-1, 1)]:
        tick(ax, x, y, False, ORANGE); ax.plot([x], [y], "D", ms=5.5, color=ORANGE, zorder=6)
    lab(ax, 0.0, -0.3, "$(0, 0)$", GREEN, 10.5)
    lab(ax, 0.7, 2.25, "$(0, 2)$", GREEN, 10.5)
    lab(ax, 1.62, 0.42, "$(1, 1)$", ORANGE, 10.5)
    lab(ax, -1.62, 0.42, "$(-1, 1)$", ORANGE, 10.5)
    done(fig, "p10_circle")


# ---------- Example 10.4: cardioid r = 1 + cos(theta), horizontal and vertical tangents ----------
def card_hv():
    fig, ax = plt.subplots(figsize=(3.0, 2.85))
    polaraxes(ax, 2.0, rings=[1, 2], rays=12, pad=1.1, ringlabels=False)
    ax.set_xlim(-2.12, 2.6); ax.set_ylim(-2.12, 2.12)
    polarcurve(ax, lambda t: 1 + np.cos(t), 0, 2 * PI, arrows=[PI / 6, 5 * PI / 6, 7 * PI / 6, 11 * PI / 6])
    s3 = np.sqrt(3)
    for (x, y) in [(0.75, 0.75 * s3), (0.75, -0.75 * s3)]:
        tick(ax, x, y, True, GREEN, 0.4); ax.plot([x], [y], "s", ms=6, color=GREEN, zorder=6)
    for (x, y) in [(2, 0), (-0.25, s3 / 4), (-0.25, -s3 / 4)]:
        tick(ax, x, y, False, ORANGE, 0.35); ax.plot([x], [y], "D", ms=5.5, color=ORANGE, zorder=6)
    closedpt(ax, 0, 0, GRAY)
    lab(ax, 0.75, 1.75, r"$\theta = \dfrac{\pi}{3}$", GREEN, 10.5)
    lab(ax, 0.75, -1.77, r"$\theta = \dfrac{5\pi}{3}$", GREEN, 10.5)
    lab(ax, 2.12, 0.5, r"$0$", ORANGE, 10.5, ha="left")
    lab(ax, -0.66, 0.43, r"$\dfrac{2\pi}{3}$", ORANGE, 10.5, ha="center")
    lab(ax, -0.66, -0.43, r"$\dfrac{4\pi}{3}$", ORANGE, 10.5, ha="center")
    lab(ax, 0.32, 0.24, "cusp", GRAY, 10, ha="left")
    done(fig, "p10_cardioid")


# ---------- Example 10.5: rose r = cos(2 theta) and its tangent lines at the pole ----------
def rose_pole():
    fig, ax = plt.subplots(figsize=(2.3, 2.3))
    polaraxes(ax, 1.0, rings=[1], rays=8, pad=1.2, ringlabels=False)
    xs = np.linspace(-1.05, 1.05, 10)
    ax.plot(xs, xs, color=RED, lw=1.3, ls="--", zorder=4)
    ax.plot(xs, -xs, color=RED, lw=1.3, ls="--", zorder=4)
    polarcurve(ax, lambda t: np.cos(2 * t), 0, 2 * PI, arrows=[PI / 8, 5 * PI / 8, 9 * PI / 8, 13 * PI / 8])
    lab(ax, 0.92, 1.12, "$y = x$", RED, 12)
    lab(ax, -0.92, 1.12, "$y = -x$", RED, 12)
    done(fig, "p10_pole")


if __name__ == "__main__":
    points(); tri(); circ(); cardioid(); limacon(); roses()
    spiral_tan(); circ_hv(); card_hv(); rose_pole()
    print("ok")
