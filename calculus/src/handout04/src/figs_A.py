import sys; import os; ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__))); sys.path.insert(0, ROOT + '/src')
try:
    from figlib import *
except SyntaxError:
    # the shared figlib.py has an empty save() body; load a patched copy in memory
    _src = open(ROOT + '/src/figlib.py').read().replace(
        'def save(fig, name):\nfrom', 'def save(fig, name):\n    fig.savefig(OUT + name + ".svg", bbox_inches="tight", pad_inches=0.05)\n    plt.close(fig)\n\nfrom')
    exec(compile(_src, 'figlib_patched', 'exec'))

PREVIEW = len(sys.argv) > 1


def done(fig, name):
    if PREVIEW:
        fig.savefig(ROOT + '/preview/prev_' + name + ".png", dpi=110, bbox_inches="tight", pad_inches=0.05)
    save(fig, name)


# K01 coffee: secant (average) vs tangent (instantaneous); drawn small, shown at about 3.5 in
def k01_coffee():
    H = lambda t: 70 + 110 * np.exp(-0.07 * t)
    dH = lambda t: -7.7 * np.exp(-0.07 * t)
    fig, ax = plt.subplots(figsize=(4.0, 2.35))
    boxaxes(ax, (0, 31), (60, 192), xticks=[0, 10, 20, 30], yticks=[80, 120, 160],
            xlabel="$t$ (minutes)", ylabel="")
    ax.set_ylabel("temperature (°F)", fontsize=10, rotation=90, labelpad=3)
    curve(ax, H, 0, 30)
    ax.plot([0, 20], [H(0), H(20)], color=RED, lw=1.5, ls="--", zorder=4)
    closedpt(ax, 0, H(0), RED); closedpt(ax, 20, H(20), RED)
    x = np.linspace(3, 18, 10)
    ax.plot(x, H(10) + dH(10) * (x - 10), color=GREEN, lw=1.5, zorder=4)
    closedpt(ax, 10, H(10), GREEN)
    ax.text(13.0, 172, "secant line", color=RED, fontsize=10, ha="left", va="center")
    ax.annotate("", xy=(9.0, H(0) + (H(20) - H(0)) * 9 / 20 + 2), xytext=(12.8, 170),
                arrowprops=dict(arrowstyle="-", color=RED, lw=0.8))
    ax.text(0.8, 80, "tangent line\nat $t=10$", color=GREEN, fontsize=10, ha="left", va="center")
    ax.annotate("", xy=(14.0, H(10) + dH(10) * 4.0 - 1.5), xytext=(9.4, 85),
                arrowprops=dict(arrowstyle="-", color=GREEN, lw=0.8))
    ax.text(26.0, H(26.0) + 9, "$H(t)$", color=BLUE, fontsize=11, ha="center")
    done(fig, "k01_coffee")


# K02 tangent on a grid: f(x) = 0.5 + 3x - 0.375x^2, tangent at x = 2 through (0,2) and (4,8)
def k02_tangent():
    f = lambda x: 0.5 + 3 * x - 0.375 * x**2
    fig, ax = plt.subplots(figsize=(3.1, 2.7))
    axes(ax, (-0.3, 8.7), (-0.3, 9.4), xticks=range(1, 9), yticks=range(1, 10))
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_fontsize(9)
    curve(ax, f, 0, 8)
    x = np.linspace(-0.2, 4.8, 10)
    ax.plot(x, 5 + 1.5 * (x - 2), color=RED, lw=1.4, ls="--", zorder=4)
    closedpt(ax, 2, 5, "k")
    closedpt(ax, 0, 2, RED); closedpt(ax, 4, 8, RED)
    ax.text(4.3, 8.1, "(4, 8)", color=RED, fontsize=10, ha="left", va="center")
    ax.annotate("(0, 2)", xy=(0.08, 1.92), xytext=(1.2, 0.8), color=RED, fontsize=10, ha="left", va="center",
                arrowprops=dict(arrowstyle="-", color=RED, lw=0.8, shrinkA=1, shrinkB=3))
    ax.text(2.25, 4.45, "(2, 5)", fontsize=10, ha="left", va="center")
    ax.text(6.3, 6.2, "$y=f(x)$", color=BLUE, fontsize=11, ha="left")
    done(fig, "k02_tangent")


# K02 rumor S-curve N(t) = 10/(1+e^{-(t-5)}) with tangent at t = 5 through (3,0) and (7,10)
def k02_rumor():
    N = lambda t: 10 / (1 + np.exp(-(t - 5)))
    fig, ax = plt.subplots(figsize=(3.4, 2.2))
    boxaxes(ax, (0, 10.4), (0, 11.4), xticks=range(0, 11), yticks=range(0, 11, 2),
            xlabel="$t$ (days)", ylabel="")
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_fontsize(9)
    ax.set_ylabel("$N$ (hundreds)", fontsize=10, rotation=90, labelpad=3)
    curve(ax, N, 0, 10)
    ax.plot([3, 7], [0, 10], color=RED, lw=1.4, ls="--", zorder=4)
    closedpt(ax, 5, 5, "k")
    closedpt(ax, 3, 0, RED); closedpt(ax, 7, 10, RED)
    ax.text(6.7, 10.75, "(7, 10)", color=RED, fontsize=10, ha="right", va="center")
    ax.text(3.8, 0.5, "(3, 0)", color=RED, fontsize=10, ha="left", va="center")
    ax.text(8.3, 7.4, "$N(t)$", color=BLUE, fontsize=11, ha="left")
    done(fig, "k02_rumor")


# K02 practice graph g(x) = (x^3 - 12x^2 + 36x)/8, tangent at x = 4 through (2,5) and (6,-1)
def k02_pgraph():
    g = lambda x: (x**3 - 12 * x**2 + 36 * x) / 8
    fig, ax = plt.subplots(figsize=(3.4, 2.6))
    axes(ax, (-0.3, 8.7), (-1.8, 5.9), xticks=range(1, 9), yticks=[-1, 1, 2, 3, 4, 5])
    for lab in ax.get_xticklabels() + ax.get_yticklabels():
        lab.set_fontsize(9)
    curve(ax, g, 0, 8)
    ax.plot([1.6, 6.4], [5.6, -1.6], color=RED, lw=1.4, ls="--", zorder=4)
    closedpt(ax, 4, 2, "k")
    closedpt(ax, 2, 5, RED); closedpt(ax, 6, -1, RED)
    ax.text(2.3, 5.3, "(2, 5)", color=RED, fontsize=10, ha="left", va="center")
    ax.text(5.75, -1.3, "(6, $-1$)", color=RED, fontsize=10, ha="right", va="center")
    ax.text(4.3, 2.5, "(4, 2)", fontsize=10, ha="left", va="center")
    ax.text(5.3, 4.3, "$y=g(x)$", color=BLUE, fontsize=11, ha="left")
    done(fig, "k02_pgraph")


# K05 concentration C(t) = 5t/(t^2+4)
def k05_conc():
    C = lambda t: 5 * t / (t**2 + 4)
    fig, ax = plt.subplots(figsize=(5.2, 3.0))
    boxaxes(ax, (0, 10.4), (0, 1.75), xticks=range(0, 11), yticks=[0.5, 1.0, 1.5],
            xlabel="$t$ (hours)", ylabel="")
    ax.set_ylabel("$C$ (mg/L)", fontsize=11, rotation=90, labelpad=4)
    ax.axvspan(0, 2, color="#eaf7ef", zorder=0)
    ax.axvspan(2, 10.4, color="#fdf0ee", zorder=0)
    curve(ax, C, 0, 10)
    closedpt(ax, 2, 1.25, "k")
    ax.plot([2, 2], [0, 1.25], color=GRAY, lw=0.9, ls=":")
    ax.text(2.25, 1.42, "highest at $t=2$", fontsize=10, ha="left")
    ax.text(1.0, 0.18, "rising\n$C'>0$", color=GREEN, fontsize=10, ha="center")
    ax.text(7.0, 1.12, "falling: $C'<0$", color=RED, fontsize=10, ha="center")
    ax.text(8.4, 0.75, "$C(t)$", color=BLUE, fontsize=12, ha="left")
    done(fig, "k05_conc")


# K05 flow: R(t) = 20 + 8t - t^2 in, D(t) = 4t + 8 out
def k05_flow():
    R = lambda t: 20 + 8 * t - t**2
    D = lambda t: 4 * t + 8
    fig, ax = plt.subplots(figsize=(5.4, 3.3))
    boxaxes(ax, (0, 8.4), (0, 46), xticks=range(0, 9), yticks=range(0, 41, 10),
            xlabel="$t$ (hours)", ylabel="")
    ax.set_ylabel("gallons per hour", fontsize=11, rotation=90, labelpad=4)
    t = np.linspace(0, 8, 400)
    ax.fill_between(t, D(t), R(t), where=R(t) >= D(t), color="#cfeedd", zorder=1)
    ax.fill_between(t, D(t), R(t), where=R(t) <= D(t), color="#f8d7d2", zorder=1)
    curve(ax, R, 0, 8, c=BLUE)
    curve(ax, D, 0, 8, c=ORANGE)
    closedpt(ax, 6, 32, "k")
    ax.text(6.0, 27.0, "(6, 32)", fontsize=10, ha="center", va="top")
    ax.text(1.1, 31.5, "rate in $R(t)$", color=BLUE, fontsize=11, ha="center",
            bbox=dict(fc="white", ec="none", pad=1))
    ax.text(1.6, 6.0, "rate out $D(t)$", color=ORANGE, fontsize=11, ha="center",
            bbox=dict(fc="white", ec="none", pad=1))
    ax.text(2.7, 26.5, "in > out:\namount rising", color=GREEN, fontsize=10, ha="center", va="center")
    ax.annotate("in < out:\namount falling", xy=(7.45, 33.0), xytext=(7.0, 19.0), fontsize=10, color=RED, ha="center", va="top",
                arrowprops=dict(arrowstyle="-", color=RED, lw=0.8))
    done(fig, "k05_flow")


for g in [k01_coffee, k02_tangent, k02_rumor, k02_pgraph, k05_conc, k05_flow]:
    g()
print("done")
