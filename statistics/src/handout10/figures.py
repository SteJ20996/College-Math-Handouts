"""All figures for Statistics Handout 10 (Chi-Square Tests and Inference for Slope). Run: python3 figures.py"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from scipy.stats import norm, t as tdist, chi2
from lib import FIGDIR
import data10 as D
from stat10 import reg, twoway, gof

BLUE = "#2E6DA4"
NAVY = "#1F3A5F"
ORANGE = "#D9822B"
GREEN = "#4E9A6A"
GRAY = "#777777"
RED = "#B4572B"
SHADE = "#9CC3E6"
SHADE2 = "#F3C89F"
PALE = "#C9D9EA"
DPI = 220

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlesize": 9.5,
                     "mathtext.fontset": "dejavusans", "axes.unicode_minus": True})


def save(fig, name):
    p = os.path.join(FIGDIR, name + ".png")
    fig.savefig(p, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return p


def mstr(v):
    return str(v).replace("-", "\u2212")


def grid(ax):
    ax.grid(True, color="#E3E3E3", lw=0.6)
    ax.set_axisbelow(True)


# ------------------------------------------------------------------ bar charts
def obs_exp_bars(name, cats, obs, exp, title, size=(4.6, 2.2), ylabel="Count"):
    fig, ax = plt.subplots(figsize=size)
    x = np.arange(len(cats))
    w = 0.38
    ax.bar(x - w / 2, obs, w, color=BLUE, label="Observed")
    ax.bar(x + w / 2, exp, w, color=SHADE2, edgecolor=ORANGE, lw=0.8, label="Expected")
    for xi, o, e in zip(x, obs, exp):
        ax.text(xi - w / 2, o + max(obs) * 0.015, f"{o:g}", ha="center", va="bottom", fontsize=7.2)
        ax.text(xi + w / 2, e + max(obs) * 0.015, f"{e:g}", ha="center", va="bottom", fontsize=7.2, color=RED)
    ax.set_xticks(x)
    ax.set_xticklabels(cats, fontsize=8)
    ax.set_ylabel(ylabel, fontsize=8.5)
    ax.set_ylim(0, max(max(obs), max(exp)) * 1.38)
    ax.legend(fontsize=7.6, frameon=False, loc="upper right", ncol=2)
    ax.set_title(title, fontsize=8.8)
    grid(ax)
    fig.tight_layout()
    return save(fig, name)


def segbar(name, groups, table, cats, title, size=(5.2, 2.3), colors=(BLUE, SHADE, SHADE2, "#B9D7C4")):
    t = np.array(table, float)
    pct = t / t.sum(1, keepdims=True) * 100
    fig, ax = plt.subplots(figsize=size)
    y = np.arange(len(groups))[::-1]
    left = np.zeros(len(groups))
    for j, c in enumerate(cats):
        ax.barh(y, pct[:, j], left=left, color=colors[j], edgecolor="white", lw=0.8, height=0.62, label=c)
        for i in range(len(groups)):
            if pct[i, j] >= 7:
                ax.text(left[i] + pct[i, j] / 2, y[i], f"{pct[i, j]:.0f}%", ha="center", va="center",
                        fontsize=7.4, color="white" if j == 0 else "#222222")
        left += pct[:, j]
    ax.set_yticks(y)
    ax.set_yticklabels(groups, fontsize=8)
    ax.set_xlim(0, 100)
    ax.set_xticks([0, 20, 40, 60, 80, 100])
    ax.set_xticklabels([f"{v}%" for v in [0, 20, 40, 60, 80, 100]], fontsize=7.6)
    ax.spines["left"].set_visible(False)
    ax.tick_params(axis="y", length=0)
    ax.legend(fontsize=7.4, frameon=False, loc="upper center", bbox_to_anchor=(0.5, -0.16), ncol=len(cats))
    ax.set_title(title, fontsize=8.8)
    fig.tight_layout()
    return save(fig, name)


def sidebar(name, groups, table, cats, title, size=(5.0, 2.3)):
    """Side-by-side bars of conditional percents: one cluster per category, one bar per group."""
    t = np.array(table, float)
    pct = t / t.sum(1, keepdims=True) * 100
    fig, ax = plt.subplots(figsize=size)
    x = np.arange(len(cats))
    k = len(groups)
    w = 0.8 / k
    cols = [SHADE, BLUE, NAVY, ORANGE]
    for i, g in enumerate(groups):
        ax.bar(x - 0.4 + w / 2 + i * w, pct[i], w, color=cols[i], label=g)
        for xi, v in zip(x, pct[i]):
            ax.text(xi - 0.4 + w / 2 + i * w, v + 1, f"{v:.0f}", ha="center", va="bottom", fontsize=6.8)
    ax.set_xticks(x)
    ax.set_xticklabels(cats, fontsize=8)
    ax.set_ylabel("Percent of age group", fontsize=8.2)
    ax.set_ylim(0, pct.max() * 1.22)
    ax.legend(fontsize=7.4, frameon=False, loc="upper right", title="Age", title_fontsize=7.4)
    ax.set_title(title, fontsize=8.8)
    grid(ax)
    fig.tight_layout()
    return save(fig, name)


# ------------------------------------------------------------------ chi-square curves
def chidists():
    fig, ax = plt.subplots(figsize=(5.8, 2.3))
    x = np.linspace(0.02, 24, 800)
    for df, c in [(1, ORANGE), (3, BLUE), (5, GREEN), (10, NAVY)]:
        ax.plot(x, chi2.pdf(x, df), color=c, lw=1.4, label=f"df = {df}")
        if df > 2:
            m = df - 2
            ax.plot([m], [chi2.pdf(m, df)], "o", color=c, ms=3.2)
    ax.set_ylim(0, 0.42)
    ax.set_xlim(0, 24)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xticks([0, 2, 4, 6, 8, 10, 12, 14, 16, 18, 20, 22, 24])
    ax.tick_params(axis="x", labelsize=7.6)
    ax.set_xlabel("$\\chi^2$", fontsize=9)
    ax.legend(fontsize=7.6, frameon=False, loc="upper right")
    ax.annotate("peak at df \u2212 2", xy=(8, chi2.pdf(8, 10)), xytext=(12.5, 0.16), fontsize=7.4,
                arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
    fig.tight_layout()
    return save(fig, "chidists")


def chishade(name, df, val, label, title, size=(3.2, 1.9), xmax=None, ticks=None):
    xmax = xmax or max(val * 1.35, chi2.ppf(0.999, df))
    fig, ax = plt.subplots(figsize=size)
    x = np.linspace(0.01 if df > 1 else 0.05, xmax, 600)
    y = chi2.pdf(x, df)
    ax.plot(x, y, color=NAVY, lw=1.3)
    xs = np.linspace(val, xmax, 300)
    ax.fill_between(xs, 0, chi2.pdf(xs, df), color=SHADE2, lw=0)
    ax.axvline(val, color=RED, lw=0.9, ls="--")
    top = y.max() if df > 2 else chi2.pdf(max(0.5, df - 1.5), df)
    ax.set_ylim(0, top * 1.18)
    ax.set_xlim(0, xmax)
    ax.annotate(label, xy=(val + (xmax - val) * 0.18, chi2.pdf(val + (xmax - val) * 0.18, df) * 0.5),
                xytext=(val + (xmax - val) * 0.08, top * 0.55), fontsize=7.6,
                arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7))
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    if ticks is None:
        ticks = [0, val]
    ax.set_xticks(ticks)
    ax.set_xticklabels([f"{v:g}" for v in ticks], fontsize=7.6)
    ax.set_xlabel("$\\chi^2$", fontsize=8.5)
    ax.set_title(title, fontsize=8.4)
    fig.tight_layout()
    return save(fig, name)


def chistar():
    df, cs = 3, chi2.ppf(0.95, 3)
    return chishade("chistar", 3, cs, "area 0.05", "Critical value, df = 3, \u03b1 = 0.05",
                    xmax=14, ticks=[0, round(cs, 3)])


# ------------------------------------------------------------------ regression model
def popline():
    fig, ax = plt.subplots(figsize=(4.6, 2.6))
    a, b, sig = 10, 2.0, 2.2
    xs = np.array([2, 4, 6, 8])
    x = np.linspace(0.8, 9.4, 50)
    ax.plot(x, a + b * x, color=NAVY, lw=1.6)
    for xi in xs:
        mu = a + b * xi
        yy = np.linspace(mu - 3.2 * sig, mu + 3.2 * sig, 200)
        dens = norm.pdf(yy, mu, sig)
        ax.plot(xi + dens / dens.max() * 0.9, yy, color=BLUE, lw=1.0)
        ax.plot([xi, xi], [mu - 3.2 * sig, mu + 3.2 * sig], color=GRAY, lw=0.6, ls=":")
        ax.plot([xi], [mu], "o", color=ORANGE, ms=3.6)
    rng = np.random.default_rng(4)
    px = rng.uniform(1.2, 9.2, 30)
    py = a + b * px + rng.normal(0, sig, 30)
    ax.plot(px, py, "o", color=GRAY, ms=3, alpha=0.55)
    ax.annotate("population line\n$\\mu_y = \\alpha + \\beta x$", xy=(1.25, a + b * 1.25), xytext=(0.7, 34),
                fontsize=8.4, color=NAVY, ha="left", va="top",
                arrowprops=dict(arrowstyle="-", color=NAVY, lw=0.6))
    ax.set_xlabel("$x$", fontsize=9)
    ax.set_ylabel("$y$", fontsize=9)
    ax.set_xticks([2, 4, 6, 8])
    ax.set_yticks([])
    ax.set_xlim(0.5, 10)
    ax.text(5.6, 7.6, "same spread $\\sigma$\nat every $x$", fontsize=7.4, color=BLUE, ha="left")
    fig.tight_layout()
    return save(fig, "popline")


def sim_slopes():
    rng = np.random.default_rng(11)
    a, b, sig, n = 10, 2.0, 2.2, 12
    xg = np.linspace(1, 9, n)
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.35), gridspec_kw={"width_ratios": [1, 1.15]})
    ax = axs[0]
    xx = np.linspace(0.5, 9.5, 20)
    for k in range(25):
        y = a + b * xg + rng.normal(0, sig, n)
        bb, aa = np.polyfit(xg, y, 1)
        ax.plot(xx, aa + bb * xx, color=SHADE, lw=0.8)
    ax.plot(xx, a + b * xx, color=NAVY, lw=1.8, label="population line")
    ax.set_title("(a) 25 sample lines, $n$ = 12", fontsize=8.4)
    ax.set_xlabel("$x$", fontsize=8.5)
    ax.set_ylabel("$y$", fontsize=8.5)
    ax.set_yticks([])
    ax.legend(fontsize=7.2, frameon=False, loc="upper left")
    slopes = []
    for k in range(2000):
        y = a + b * xg + rng.normal(0, sig, n)
        slopes.append(np.polyfit(xg, y, 1)[0])
    slopes = np.array(slopes)
    sdb = sig / (xg.std(ddof=0) * np.sqrt(n))
    ax = axs[1]
    ax.hist(slopes, bins=np.arange(0.9, 3.15, 0.075), color=BLUE, edgecolor="white", lw=0.4, density=True)
    xx = np.linspace(0.9, 3.1, 300)
    ax.plot(xx, norm.pdf(xx, b, sdb), color=ORANGE, lw=1.3)
    ax.axvline(b, color=NAVY, lw=1.1, ls="--")
    ax.text(b + 0.42, ax.get_ylim()[1] * 0.80, "mean of $b$ = $\\beta$ = 2", fontsize=7.6, color=NAVY)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("sample slope $b$", fontsize=8.5)
    ax.set_title("(b) 2,000 sample slopes", fontsize=8.4)
    ax.set_xticks([1.0, 1.5, 2.0, 2.5, 3.0])
    ax.tick_params(axis="x", labelsize=7.6)
    fig.tight_layout(w_pad=1.5)
    return save(fig, "sim_slopes"), slopes.mean(), slopes.std(), sdb


def _resid_kind(kind, rng, n=40):
    x = np.sort(rng.uniform(0, 10, n))
    if kind == "ok":
        r = rng.normal(0, 1, n)
    elif kind == "curve":
        r = 0.32 * (x - 5) ** 2 - 2.6 + rng.normal(0, 0.55, n)
    elif kind == "fan":
        r = rng.normal(0, 1, n) * (0.15 + 0.3 * x)
    elif kind == "outlier":
        r = rng.normal(0, 0.8, n)
        r[n // 3] = 4.6
    elif kind == "fan_in":
        r = rng.normal(0, 1, n) * (0.2 + 0.3 * (10 - x))
    elif kind == "skew":
        r = rng.exponential(1.0, n) - 1.0
    return x, r


def resid_panels(name, kinds, titles, seed, size=(6.6, 1.75)):
    rng = np.random.default_rng(seed)
    fig, axs = plt.subplots(1, len(kinds), figsize=size)
    for ax, k, t in zip(axs, kinds, titles):
        x, r = _resid_kind(k, rng)
        lim = max(abs(r).max() * 1.15, 2.5)
        ax.axhline(0, color=GRAY, lw=0.8)
        ax.plot(x, r, "o", color=BLUE, ms=2.8)
        ax.set_ylim(-lim, lim)
        ax.set_xticks([])
        ax.set_yticks([0])
        ax.tick_params(axis="y", labelsize=7)
        ax.set_title(t, fontsize=8)
        ax.set_xlabel("$x$", fontsize=8)
    axs[0].set_ylabel("Residual", fontsize=7.8)
    fig.tight_layout(w_pad=0.8)
    return save(fig, name)


def three_panel(name, x, y, xlabel, ylabel, rstep, size=(6.6, 1.95), titles=("(a) Scatterplot",
                "(b) Residual plot", "(c) Dotplot of residuals"), xticks=None):
    r = reg(x, y)
    x = np.array(x, float)
    fig, axs = plt.subplots(1, 3, figsize=size, gridspec_kw={"width_ratios": [1.05, 1.05, 1]})
    ax = axs[0]
    ax.plot(x, y, "o", color=BLUE, ms=3.6)
    xx = np.linspace(x.min() - 0.03 * np.ptp(x), x.max() + 0.03 * np.ptp(x), 10)
    ax.plot(xx, r["a"] + r["b"] * xx, color=ORANGE, lw=1.3)
    ax.set_xlabel(xlabel, fontsize=7.8)
    ax.set_ylabel(ylabel, fontsize=7.8)
    ax.tick_params(labelsize=7)
    if xticks is not None:
        ax.set_xticks(xticks)
    ax.set_title(titles[0], fontsize=8)
    grid(ax)
    ax = axs[1]
    ax.axhline(0, color=GRAY, lw=0.8)
    ax.plot(x, r["res"], "o", color=BLUE, ms=3.6)
    lim = abs(r["res"]).max() * 1.35
    ax.set_ylim(-lim, lim)
    ax.set_xlabel(xlabel, fontsize=7.8)
    ax.set_ylabel("Residual", fontsize=7.8)
    ax.tick_params(labelsize=7)
    if xticks is not None:
        ax.set_xticks(xticks)
    ax.set_title(titles[1], fontsize=8)
    grid(ax)
    ax = axs[2]
    keys = np.round(r["res"] / rstep) * rstep
    from collections import Counter
    c = Counter()
    for v in keys:
        v = round(float(v), 6)
        c[v] += 1
        ax.plot(v, c[v] - 0.5, "o", color=BLUE, ms=4.4, mec="white", mew=0.4)
    ax.set_ylim(0, max(c.values()) + 1.2)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlim(-lim, lim)
    ax.tick_params(labelsize=7)
    ax.set_xlabel("Residual", fontsize=7.8)
    ax.set_title(titles[2], fontsize=8)
    fig.tight_layout(w_pad=1.0)
    return save(fig, name)


def scatter_line(name, x, y, xlabel, ylabel, size=(3.0, 2.1), title=None, line=True):
    r = reg(x, y)
    x = np.array(x, float)
    fig, ax = plt.subplots(figsize=size)
    ax.plot(x, y, "o", color=BLUE, ms=3.8)
    if line:
        xx = np.linspace(x.min(), x.max(), 10)
        ax.plot(xx, r["a"] + r["b"] * xx, color=ORANGE, lw=1.3)
    ax.set_xlabel(xlabel, fontsize=8)
    ax.set_ylabel(ylabel, fontsize=8)
    ax.tick_params(labelsize=7.2)
    if title:
        ax.set_title(title, fontsize=8.4)
    grid(ax)
    fig.tight_layout()
    return save(fig, name)


def tshade(name, df, tval, side, label, title, size=(3.2, 1.9)):
    fig, ax = plt.subplots(figsize=size)
    x = np.linspace(-4.3, 4.3, 600)
    ax.plot(x, tdist.pdf(x, df), color=NAVY, lw=1.3)
    if side in ("right", "two"):
        xs = np.linspace(abs(tval), 4.3, 200)
        ax.fill_between(xs, 0, tdist.pdf(xs, df), color=SHADE2, lw=0)
    if side in ("left", "two"):
        xs = np.linspace(-4.3, -abs(tval), 200)
        ax.fill_between(xs, 0, tdist.pdf(xs, df), color=SHADE2, lw=0)
    top = tdist.pdf(0, df)
    ax.set_ylim(0, top * 1.15)
    ax.set_xlim(-4.3, 4.3)
    xa = abs(tval) + 0.45
    ax.annotate(label, xy=(xa, tdist.pdf(xa, df) * 0.5), xytext=(3.0, top * 0.7), fontsize=7.6,
                arrowprops=dict(arrowstyle="-", color=GRAY, lw=0.7), ha="center")
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ticks = [0, tval] if side != "two" else [-abs(tval), 0, abs(tval)]
    ax.set_xticks(ticks)
    ax.set_xticklabels([mstr(f"{v:g}") for v in ticks], fontsize=7.6)
    ax.set_xlabel("$t$", fontsize=8.5)
    ax.set_title(title, fontsize=8.4)
    fig.tight_layout()
    return save(fig, name)


def resid_only(name, x, y, xlabel, size=(3.0, 1.9), title="Residual plot"):
    r = reg(x, y)
    fig, ax = plt.subplots(figsize=size)
    ax.axhline(0, color=GRAY, lw=0.8)
    ax.plot(x, r["res"], "o", color=BLUE, ms=3.8)
    lim = abs(r["res"]).max() * 1.35
    ax.set_ylim(-lim, lim)
    ax.set_xlabel(xlabel, fontsize=8)
    ax.set_ylabel("Residual", fontsize=8)
    ax.tick_params(labelsize=7.2)
    ax.set_title(title, fontsize=8.4)
    grid(ax)
    fig.tight_layout()
    return save(fig, name)


def main():
    g = gof(D.CHEW_O, D.CHEW_P)
    obs_exp_bars("chew", D.CHEW_CATS, D.CHEW_O, list(g["exp"]), "Fruit chews: observed and expected counts")
    chidists()
    chishade("chew_p", 4, 5.86, "P-value \u2248 0.21", "$\\chi^2$ distribution, df = 4", xmax=16,
             ticks=[0, 5.86])
    chistar()
    g = gof(D.FLOWER_O, D.FLOWER_P)
    obs_exp_bars("flower", D.FLOWER_CATS, D.FLOWER_O, list(g["exp"]), "Seedlings: observed and expected",
                 size=(3.0, 2.0))
    segbar("seat", D.SEAT_ROWS, D.SEAT, D.SEAT_COLS, "Where students choose to sit", size=(3.5, 1.75))
    segbar("quit", D.QUIT_ROWS, D.QUIT, D.QUIT_COLS, "Smoking status after 6 months", size=(5.2, 2.0))
    chishade("quit_p", 4, 11.60, "P-value \u2248 0.021", "$\\chi^2$ distribution, df = 4", xmax=17,
             ticks=[0, 11.6])
    sidebar("news", D.NEWS_ROWS, D.NEWS, D.NEWS_COLS, "Main news source by age group", size=(5.0, 2.25))
    popline()
    sim_slopes()
    resid_panels("resid4", ["ok", "curve", "fan", "outlier"],
                 ["(a)", "(b)", "(c)", "(d)"], seed=3)
    three_panel("car3", D.CAR_W, D.CAR_MPG, "Weight (1,000 lb)", "Highway mpg", 0.25)
    three_panel("app3", D.APP_MIN, D.APP_SCORE, "Practice (minutes)", "Quiz score", 2.0)
    tshade("app_t", 11, 2.67, "right", "P-value \u2248 0.011", "$t$ distribution, df = 11")
    scatter_line("water", D.SHOE_X, D.SHOE_Y, "Cups of water per day", "Concentration score",
                 size=(3.0, 2.0))
    resid_panels("cp72", ["fan_in", "ok", "curve", "outlier"], ["Plot A", "Plot B", "Plot C", "Plot D"], seed=8)
    three_panel("cricket3", D.CRICKET_T, D.CRICKET_C, "Temperature (\u00b0F)", "Chirps per 15 s", 0.25)
    three_panel("tv3", D.TV_X, D.TV_Y, "TV (hours per week)", "GPA", 0.05)
    three_panel("m10", D.M10_X, D.M10_Y, "Distance (km)", "Commute (minutes)", 0.5)
    three_panel("m11_ans", D.M11_X, D.M11_Y, "Fertilizer (g)", "Height (cm)", 0.25, size=(5.6, 1.7))


if __name__ == "__main__":
    main()
    print("figures done")
