import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
from figlib import *

PREVIEW = len(sys.argv) > 1
WB = dict(fc="white", ec="none", pad=0.8, alpha=0.9)


def done(fig, name):
    for a in fig.axes:
        for t in a.get_xticklabels() + a.get_yticklabels():
            t.set_fontsize(max(10.5, t.get_fontsize()))
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prevA_' + name + ".png", dpi=130, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# ---------- Lesson 1: rectangle of height f_avg has the same area (f = x^2 on [0, 3]) ----------
def avgrect():
    fig, ax = plt.subplots(figsize=(2.8, 2.5))
    axes(ax, (-0.3, 3.7), (-0.5, 10.2), xticks=[1, 2, 3], yticks=[3, 6, 9])
    f = lambda x: x**2
    shade(ax, f, 0, 3)
    ax.add_patch(Rectangle((0, 0), 3, 3, fc="none", ec=ORANGE, lw=2.0, ls="--", zorder=4))
    curve(ax, f, 0, 3.15)
    ax.text(2.35, 8.6, "$y = x^2$", fontsize=11, color=BLUE, ha="right", bbox=WB, zorder=7)
    ax.text(1.0, 3.35, r"$f_{\mathrm{avg}} = 3$", fontsize=11, color=ORANGE, ha="center", va="bottom", bbox=WB, zorder=7)
    done(fig, "p01_avgrect")


# ---------- Example 1.3: graph of f made of segments and a semicircle ----------
def geo():
    fig, ax = plt.subplots(figsize=(3.4, 2.3))
    axes(ax, (-0.3, 8.8), (-2.6, 3.0), xticks=range(1, 9), yticks=[-2, -1, 1, 2])
    xs = np.linspace(0, 8, 1601)
    def f(x):
        x = np.asarray(x, dtype=float)
        return np.where(x <= 2, 2.0, np.where(x <= 4, 4 - x, -np.sqrt(np.clip(4 - (x - 6)**2, 0, None))))
    shade(ax, f, 0, 8)
    ax.plot(xs, f(xs), color=BLUE, lw=2.2, zorder=3)
    closedpt(ax, 0, 2)
    ax.set_xticklabels(["1", "2", "3", "", "5", "6", "7", ""])
    ax.text(3.72, -0.12, "4", fontsize=10.5, ha="center", va="top")
    ax.text(8.28, -0.12, "8", fontsize=10.5, ha="center", va="top")
    ax.text(1.0, 1.0, "$4$", fontsize=11, ha="center", va="center", zorder=7)
    ax.text(2.65, 0.6, "$2$", fontsize=11, ha="center", va="center", zorder=7)
    ax.text(6.0, -1.15, r"$-2\pi$", fontsize=11, ha="center", va="center", zorder=7)
    ax.text(3.35, 1.35, "$y = f(x)$", fontsize=11, color=BLUE, ha="left", va="bottom")
    done(fig, "p01_geo")


# ---------- Check 1.2: graph of g ----------
def g2():
    fig, ax = plt.subplots(figsize=(3.4, 2.2))
    axes(ax, (-0.3, 6.8), (-2.4, 2.8), xticks=range(1, 7), yticks=[-2, -1, 1, 2])
    def g(x):
        x = np.asarray(x, dtype=float)
        return np.where(x <= 1, 2 * x - 2, np.where(x <= 5, np.sqrt(np.clip(4 - (x - 3)**2, 0, None)), 5 - x))
    xs = np.linspace(0, 6, 1201)
    shade(ax, g, 0, 6)
    ax.plot(xs, g(xs), color=BLUE, lw=2.2, zorder=3)
    closedpt(ax, 0, -2); closedpt(ax, 6, -1)
    ax.set_xticklabels(["", "2", "3", "4", "", "6"])
    ax.text(1.28, -0.12, "1", fontsize=10.5, ha="center", va="top")
    ax.text(4.72, -0.12, "5", fontsize=10.5, ha="center", va="top")
    ax.text(5.35, 1.0, "$y = g(x)$", fontsize=11, color=BLUE, ha="left", va="bottom")
    done(fig, "p01_g2")


# ---------- Example 1.5: f = 4 - x^2 on [-2, 2], f(c) = f_avg = 8/3 at two points ----------
def mvt():
    fig, ax = plt.subplots(figsize=(3.0, 2.4))
    axes(ax, (-2.6, 2.9), (-0.6, 4.7), xticks=[-2, 2], yticks=[1, 2, 3, 4])
    f = lambda x: 4 - x**2
    shade(ax, f, -2, 2)
    ax.plot([-2, 2], [8 / 3, 8 / 3], color=ORANGE, lw=1.8, ls="--", zorder=4)
    curve(ax, f, -2.0, 2.0)
    c = 2 / np.sqrt(3)
    for s in (-1, 1):
        ax.plot([s * c, s * c], [0, 8 / 3], color=GRAY, lw=1.0, ls=":", zorder=4)
        closedpt(ax, s * c, 8 / 3, RED)
    ax.text(-c, -0.1, "$c_1$", fontsize=11, color=RED, ha="center", va="top", bbox=WB, zorder=7)
    ax.text(c, -0.12, "$c_2$", fontsize=11, color=RED, ha="center", va="top", bbox=WB, zorder=7)
    ax.text(2.05, 2.95, r"$f_{\mathrm{avg}} = \frac{8}{3}$", fontsize=11.5, color=ORANGE, ha="left", va="bottom", zorder=7)
    ax.text(0.25, 4.1, "$y = 4 - x^2$", fontsize=11, color=BLUE, ha="left", va="bottom", bbox=WB, zorder=7)
    ax.set_yticks([1, 2, 3])
    for lab in ax.get_yticklabels():
        lab.set_bbox(dict(fc="white", ec="none", pad=0.6))
    done(fig, "p01_mvt")


# ---------- Example 2.2: v(t) = (t - 1)(t - 3) on [0, 4] ----------
def vsigned():
    fig, ax = plt.subplots(figsize=(2.9, 2.3))
    axes(ax, (-0.3, 4.6), (-1.6, 3.6), xticks=[1, 3, 4], yticks=[-1, 1, 2, 3], xlabel="t", ylabel="v")
    ax.set_xticklabels(["", "", "4"])
    ax.text(0.72, -0.12, "1", fontsize=10.5, ha="center", va="top")
    ax.text(3.28, -0.12, "3", fontsize=10.5, ha="center", va="top")
    v = lambda t: (t - 1) * (t - 3)
    shade(ax, v, 0, 4)
    curve(ax, v, 0, 4.1)
    ax.text(0.37, 0.42, "$4/3$", fontsize=11.5, ha="center", va="center", zorder=7)
    ax.text(2.0, -0.45, "$-4/3$", fontsize=11.5, ha="center", va="center", zorder=7)
    ax.text(3.74, 0.5, "$4/3$", fontsize=11.5, ha="center", va="center", zorder=7)
    ax.text(4.05, 3.1, "$v(t)$", fontsize=11, color=BLUE, ha="right", va="bottom")
    done(fig, "p02_vsigned")


def piecewise(pts):
    ts = np.array([p[0] for p in pts], float); vs = np.array([p[1] for p in pts], float)
    return lambda t: np.interp(t, ts, vs)


# ---------- Example 2.3: velocity graph made of segments ----------
def vgraph():
    pts = [(0, 0), (2, 4), (5, 4), (7, 0), (9, -3), (10, -3)]
    v = piecewise(pts)
    fig, ax = plt.subplots(figsize=(3.6, 2.5))
    axes(ax, (-0.3, 10.8), (-3.8, 5.2), xticks=range(1, 11), yticks=[-3, -2, -1, 1, 2, 3, 4], xlabel="t", ylabel="v")
    shade(ax, v, 0, 10)
    t = np.linspace(0, 10, 1001)
    ax.plot(t, v(t), color=BLUE, lw=2.2, zorder=3)
    for p in [(0, 0), (10, -3)]:
        closedpt(ax, *p)
    ax.set_xticklabels(["1", "2", "3", "4", "5", "6", "", "8", "9", "10"])
    ax.text(6.68, -0.15, "7", fontsize=10.5, ha="center", va="top")
    ax.text(1.45, 1.1, "$4$", fontsize=11, ha="center", va="center", zorder=7)
    ax.text(3.5, 2.0, "$12$", fontsize=11, ha="center", va="center", zorder=7)
    ax.text(5.6, 1.1, "$4$", fontsize=11, ha="center", va="center", zorder=7)
    ax.text(8.5, -1.5, "$-3$", fontsize=11, ha="center", va="center", zorder=7)
    ax.text(9.5, -2.25, "$-3$", fontsize=11, ha="center", va="center", zorder=7)
    done(fig, "p02_vgraph")


# ---------- Check 2.2: velocity graph ----------
def vg2():
    pts = [(0, 2), (2, -2), (4, -2), (6, 2)]
    v = piecewise(pts)
    fig, ax = plt.subplots(figsize=(3.0, 2.2))
    axes(ax, (-0.3, 6.8), (-2.8, 2.9), xticks=range(1, 7), yticks=[-2, -1, 1, 2], xlabel="t", ylabel="v")
    shade(ax, v, 0, 6)
    t = np.linspace(0, 6, 601)
    ax.plot(t, v(t), color=BLUE, lw=2.2, zorder=3)
    closedpt(ax, 0, 2); closedpt(ax, 6, 2)
    ax.set_xticklabels(["", "2", "3", "4", "", "6"])
    ax.text(0.7, -0.12, "1", fontsize=10.5, ha="center", va="top")
    ax.text(5.3, -0.12, "5", fontsize=10.5, ha="center", va="top")
    done(fig, "p02_vg2")


# ---------- Practice 2: velocity graph ----------
def vpr():
    pts = [(0, -2), (2, 2), (5, 2), (8, -1)]
    v = piecewise(pts)
    fig, ax = plt.subplots(figsize=(3.2, 2.2))
    axes(ax, (-0.3, 8.8), (-2.6, 2.9), xticks=range(1, 9), yticks=[-2, -1, 1, 2], xlabel="t", ylabel="v")
    shade(ax, v, 0, 8)
    t = np.linspace(0, 8, 801)
    ax.plot(t, v(t), color=BLUE, lw=2.2, zorder=3)
    closedpt(ax, 0, -2); closedpt(ax, 8, -1)
    ax.set_xticklabels(["", "2", "3", "4", "5", "6", "", ""])
    ax.text(1.3, -0.12, "1", fontsize=10.5, ha="center", va="top")
    ax.text(6.7, -0.12, "7", fontsize=10.5, ha="center", va="top")
    ax.text(8.32, -0.12, "8", fontsize=10.5, ha="center", va="top")
    done(fig, "p02_vpr")


# ---------- Example 2.6: v(t) = 6 e^(-t^2/9) - 1 on [0, 6] ----------
def vcalc():
    v = lambda t: 6 * np.exp(-t**2 / 9) - 1
    fig, ax = plt.subplots(figsize=(2.9, 2.5))
    axes(ax, (-0.3, 6.7), (-1.5, 5.7), xticks=range(1, 7), yticks=[-1, 1, 2, 3, 4, 5], xlabel="t", ylabel="v")
    shade(ax, v, 0, 6)
    curve(ax, v, 0, 6)
    ax.set_xticklabels(["1", "2", "3", "4", "", ""])   # 5 and 6 go above the axis, clear of the curve
    for k in (5, 6):
        ax.text(k, 0.18, str(k), fontsize=10.5, ha="center", va="bottom")
    z = 3 * np.sqrt(np.log(6))
    closedpt(ax, z, 0, RED)
    ax.annotate(r"$t \approx 4.016$", xy=(z, 0.08), xytext=(4.9, 1.9), fontsize=10.5, color=RED, ha="center", va="bottom",
                arrowprops=dict(arrowstyle="->", color=RED, lw=1.0), zorder=7)
    done(fig, "p02_vcalc")


avgrect(); geo(); g2(); mvt(); vsigned(); vgraph(); vg2(); vpr(); vcalc()
