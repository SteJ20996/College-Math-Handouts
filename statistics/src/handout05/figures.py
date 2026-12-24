"""All figures for Statistics Handout 5 (Probability). Run: python3 figures.py"""
import os
import numpy as np
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib.patches import FancyBboxPatch, Circle, Rectangle
from lib import FIGDIR
from data5 import lln_runs, sim_ex22

BLUE = "#2E6DA4"
NAVY = "#1F3A5F"
ORANGE = "#D9822B"
GREEN = "#4E9A6A"
LIGHT = "#E8F0F8"
PEACH = "#FBEFE7"
LGREEN = "#E9F5EE"
GRAY = "#777777"
LGRAY = "#D5D5D5"
RED = "#B4572B"
SHADE = "#9CC3E6"
SHADE2 = "#F3C89F"
DPI = 220

plt.rcParams.update({"font.family": "DejaVu Sans", "font.size": 9, "axes.spines.top": False,
                     "axes.spines.right": False, "axes.titleweight": "bold", "axes.titlesize": 9.5,
                     "mathtext.fontset": "dejavusans", "axes.unicode_minus": True})


def save(fig, name):
    p = os.path.join(FIGDIR, name + ".png")
    fig.savefig(p, dpi=DPI, bbox_inches="tight", facecolor="white")
    plt.close(fig)
    return p


def blank(w, h, xlim=(0, 1), ylim=(0, 1)):
    fig, ax = plt.subplots(figsize=(w, h))
    ax.set_xlim(*xlim)
    ax.set_ylim(*ylim)
    ax.set_aspect("auto")
    ax.axis("off")
    return fig, ax


def bx(ax, x, y, text, w=0.2, h=0.2, fc=LIGHT, ec=NAVY, fs=8.5, bold=False):
    p = FancyBboxPatch((x - w / 2, y - h / 2), w, h, boxstyle="round,pad=0.01,rounding_size=0.025",
                       fc=fc, ec=ec, lw=1.0)
    ax.add_patch(p)
    ax.text(x, y, text, ha="center", va="center", fontsize=fs, color="#1a1a1a",
            fontweight="bold" if bold else "normal", linespacing=1.2)
    return (x, y, w, h)


# ------------------------------------------------------------------ Part 1
def lln():
    runs = lln_runs()
    fig, ax = plt.subplots(figsize=(6.6, 2.9))
    n = np.arange(1, 2001)
    ax.plot(n, runs[0], color=BLUE, lw=1.2, label="First person (2,000 tosses)")
    ax.plot(n, runs[1], color=ORANGE, lw=1.2, label="Second person (2,000 tosses)")
    ax.axhline(0.5, color=GRAY, ls="--", lw=0.9)
    ax.text(2300, 0.5, "0.5", va="center", fontsize=8, color=GRAY)
    ax.set_xscale("log")
    ax.set_xlim(1, 2000)
    ax.set_ylim(0, 1)
    ax.set_xticks([1, 5, 10, 50, 100, 500, 1000, 2000])
    ax.set_xticklabels(["1", "5", "10", "50", "100", "500", "1,000", "2,000"])
    ax.set_xlabel("Number of tosses (log scale)")
    ax.set_ylabel("Proportion of heads so far")
    ax.legend(frameon=False, fontsize=8, loc="upper right")
    fig.tight_layout()
    return save(fig, "lln")


# ------------------------------------------------------------------ Part 2
def sim_steps():
    fig, ax = blank(7.0, 1.3, xlim=(-0.01, 1.01))
    items = [("1. State", "Ask a question\nabout a chance\nprocess"),
             ("2. Plan", "Use a chance\ndevice to imitate\none trial; say\nwhat to record"),
             ("3. Do", "Carry out many\ntrials and record\nthe results"),
             ("4. Conclude", "Answer the\nquestion in context,\nusing the results")]
    xs = [0.105, 0.368, 0.632, 0.895]
    for (t, d), x in zip(items, xs):
        bx(ax, x, 0.5, "", w=0.2, h=0.92)
        ax.text(x, 0.83, t, ha="center", va="center", fontsize=9.5, fontweight="bold", color=NAVY)
        ax.text(x, 0.40, d, ha="center", va="center", fontsize=7.8, linespacing=1.25)
    for a, b in zip(xs[:-1], xs[1:]):
        ax.annotate("", xy=(b - 0.105, 0.5), xytext=(a + 0.105, 0.5),
                    arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.1, mutation_scale=10))
    return save(fig, "sim_steps")


def sim_bar():
    x, cnt = sim_ex22()
    fig, ax = plt.subplots(figsize=(5.4, 2.5))
    vals = np.arange(0, 6)
    c = [int((x == v).sum()) for v in vals]
    cols = [BLUE if v < 2 else ORANGE for v in vals]
    ax.bar(vals, c, color=cols, width=0.65, edgecolor="white")
    for v, k in zip(vals, c):
        ax.text(v, k + 6, str(k), ha="center", fontsize=8)
    ax.set_xticks(vals)
    ax.set_xlabel("Number of type A donors in a simulated group of 5")
    ax.set_ylabel("Number of groups")
    ax.set_ylim(0, max(c) * 1.18)
    ax.text(3.3, max(c) * 1.05, f"orange: 2 or more ({cnt} of 1,000)", color=RED, fontsize=8)
    fig.tight_layout()
    return save(fig, "sim_bar")


# ------------------------------------------------------------------ trees
def tree(name, levels, leaf_text, w=6.4, h=3.0, leaf_fs=8.2, branch_fs=8.6, hl=(), node_labels=True,
         leaf_head=None, col_x=None, leaf_x=None):
    """levels[k](path) -> list of (label, prob_text) for the branches leaving the node at `path`.
    leaf_text(path) -> text at the end of the branch. hl: set of leaf paths to color."""
    fig, ax = blank(w, h, xlim=(0, 1), ylim=(0, 1))
    paths = [()]
    for k in range(len(levels)):
        paths = [p + (lab,) for p in paths for lab, _ in levels[k](p)]
    nleaf = len(paths)
    ys = {p: 1 - (i + 0.5) / nleaf for i, p in enumerate(paths)}
    depth = len(levels)
    xs = col_x or [0.04 + 0.62 * k / depth for k in range(depth + 1)]

    def ypos(p):
        return np.mean([ys[q] for q in paths if q[:len(p)] == p])

    def on(q):
        return any(r[:len(q)] == q for r in hl)

    nodes = sorted({q[:k] for q in paths for k in range(1, depth + 1)}, key=len)
    ext = {(): (xs[0] - 0.008, xs[0] + 0.008)}
    fig.canvas.draw()
    rend = fig.canvas.get_renderer()
    inv = ax.transData.inverted()
    for q in nodes:
        x1, y1 = xs[len(q)], ypos(q)
        t = ax.text(x1, y1, q[-1], ha="center", va="center", fontsize=8.6, fontweight="bold",
                    color=ORANGE if on(q) else "#1a1a1a",
                    bbox=dict(fc=PEACH if on(q) else LIGHT, ec="none", pad=1.6))
        bb = t.get_window_extent(rend).transformed(inv)
        ext[q] = (bb.x0 - 0.012, bb.x1 + 0.012)
    for q in nodes:
        p = q[:-1]
        pr = dict(levels[len(p)](p))[q[-1]]
        x0, y0 = ext[p][1], ypos(p)
        x1, y1 = ext[q][0], ypos(q)
        ax.plot([x0, x1], [y0, y1], color=ORANGE if on(q) else NAVY, lw=1.6 if on(q) else 1.0, zorder=1)
        xm, ym = (x0 + x1) / 2, (y0 + y1) / 2
        # put the label beside the branch (perpendicular offset in points), on the outer side
        (dx0, dy0), (dx1, dy1) = ax.transData.transform([(x0, y0), (x1, y1)])
        vx, vy = dx1 - dx0, dy1 - dy0
        nx, ny = -vy, vx
        if (ny < 0) != (y1 < y0):
            nx, ny = -nx, -ny
        nn = (nx ** 2 + ny ** 2) ** 0.5
        offp = 10 if nleaf <= 4 else 9
        ax.annotate(pr, (xm, ym), xytext=(offp * nx / nn, offp * ny / nn), textcoords="offset points",
                    ha="center", va="center", fontsize=branch_fs, color=BLUE, zorder=2)
    ax.plot([xs[0]], [ypos(())], "o", color=NAVY, ms=4)
    lx = leaf_x or (xs[-1] + 0.12)
    for p in paths:
        hit = p in hl
        ax.text(lx, ys[p], leaf_text(p), ha="left", va="center", fontsize=leaf_fs,
                color=RED if hit else "#222222", fontweight="bold" if hit else "normal")
    if leaf_head:
        ax.text(lx, 1.0, leaf_head, ha="left", va="bottom", fontsize=8.2, color=GRAY, style="italic")
    return save(fig, name)


def two_stage(name, first, second, leaf, hl=(), w=6.4, h=2.6, **kw):
    """first: [(label, prob)], second: {label: [(label2, prob)]}, leaf(path)->text"""
    return tree(name, [lambda p: first, lambda p: second[p[0]]], leaf, w=w, h=h, hl=hl, **kw)


def tree_coins():
    half = lambda p: [("H", r"$\frac{1}{2}$"), ("T", r"$\frac{1}{2}$")]
    hl = {p for p in [("H", "H", "T"), ("H", "T", "H"), ("T", "H", "H")]}
    return tree("tree_coins", [half, half, half], lambda p: "".join(p), w=5.6, h=3.9, hl=hl,
                col_x=[0.04, 0.24, 0.46, 0.68], leaf_x=0.82, leaf_head="Outcome", branch_fs=11)


def F(a, b):
    return r"$\frac{%s}{%s}$" % (a, b)


def tree_marbles():
    first = [("R", F(5, 8)), ("B", F(3, 8))]
    second = {"R": [("R", F(4, 7)), ("B", F(3, 7))], "B": [("R", F(5, 7)), ("B", F(2, 7))]}
    vals = {("R", "R"): (5, 4), ("R", "B"): (5, 3), ("B", "R"): (3, 5), ("B", "B"): (3, 2)}

    def leaf(p):
        a, b = vals[p]
        return (f"{p[0]} then {p[1]}:   " + r"$\frac{%d}{8}\times\frac{%d}{7}=\frac{%d}{56}$" % (a, b, a * b))
    return two_stage("tree_marbles", first, second, leaf, hl={("R", "R")}, w=6.4, h=2.7,
                     leaf_head="Path probability", col_x=[0.04, 0.22, 0.44], leaf_x=0.53, branch_fs=11, leaf_fs=9.5)


def tree_store():
    first = [("Cash", "0.40"), ("Card", "0.60")]
    second = {"Cash": [("Over \\$50", "0.25"), ("\\$50 or less", "0.75")],
              "Card": [("Over \\$50", "0.50"), ("\\$50 or less", "0.50")]}
    prod = {("Cash", "Over \\$50"): "0.40 \u00d7 0.25 = 0.10", ("Cash", "\\$50 or less"): "0.40 \u00d7 0.75 = 0.30",
            ("Card", "Over \\$50"): "0.60 \u00d7 0.50 = 0.30", ("Card", "\\$50 or less"): "0.60 \u00d7 0.50 = 0.30"}
    return two_stage("tree_store", first, second, lambda p: prod[p],
                     hl={("Cash", "Over \\$50"), ("Card", "Over \\$50")}, w=6.4, h=2.7,
                     leaf_head="Path probability", col_x=[0.04, 0.22, 0.46], leaf_x=0.66)


def tree_rain():
    first = [("Rain", "0.3"), ("No rain", "0.7")]
    second = {"Rain": [("Late", "0.4"), ("On time", "0.6")], "No rain": [("Late", "0.1"), ("On time", "0.9")]}
    return two_stage("tree_rain", first, second, lambda p: "", w=4.6, h=2.4, col_x=[0.04, 0.33, 0.72],
                     leaf_x=0.95)


def tree_medical():
    first = [("Disease", "0.01"), ("No disease", "0.99")]
    second = {"Disease": [("Test +", "0.95"), ("Test \u2212", "0.05")],
              "No disease": [("Test +", "0.04"), ("Test \u2212", "0.96")]}
    prod = {("Disease", "Test +"): "0.01 \u00d7 0.95 = 0.0095", ("Disease", "Test \u2212"): "0.01 \u00d7 0.05 = 0.0005",
            ("No disease", "Test +"): "0.99 \u00d7 0.04 = 0.0396",
            ("No disease", "Test \u2212"): "0.99 \u00d7 0.96 = 0.9504"}
    return two_stage("tree_medical", first, second, lambda p: prod[p],
                     hl={("Disease", "Test +"), ("No disease", "Test +")}, w=6.6, h=2.7,
                     leaf_head="Path probability", col_x=[0.04, 0.22, 0.50], leaf_x=0.67)


def freq_tree():
    fig, ax = blank(6.6, 2.5)
    b0 = bx(ax, 0.08, 0.5, "10,000\npeople", w=0.13, h=0.26, bold=True)
    b1 = bx(ax, 0.36, 0.78, "100 have\nthe disease", w=0.17, h=0.26)
    b2 = bx(ax, 0.36, 0.22, "9,900 do not\nhave the disease", w=0.19, h=0.26)
    leaves = [(0.69, 0.92, "95 test +", True, b1, "95%"), (0.69, 0.64, "5 test \u2212", False, b1, "5%"),
              (0.69, 0.36, "396 test +", True, b2, "4%"), (0.69, 0.08, "9,504 test \u2212", False, b2, "96%")]
    for b, lab in ((b1, "1%"), (b2, "99%")):
        ax.annotate("", xy=(b[0] - b[2] / 2, b[1]), xytext=(b0[0] + b0[2] / 2, b0[1]),
                    arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=1.0, mutation_scale=9))
        ax.text((b0[0] + b[0]) / 2 - 0.02, (b0[1] + b[1]) / 2 + (0.06 if b[1] > 0.5 else -0.06), lab,
                ha="center", fontsize=8.2, color=BLUE)
    for x, y, t, pos, par, lab in leaves:
        bb = bx(ax, x, y, t, w=0.17, h=0.14, fc=PEACH if pos else "white", ec=ORANGE if pos else GRAY)
        ax.annotate("", xy=(x - 0.085, y), xytext=(par[0] + par[2] / 2, par[1]),
                    arrowprops=dict(arrowstyle="-|>", color=NAVY, lw=0.9, mutation_scale=8))
        ax.text((par[0] + par[2] / 2 + x - 0.085) / 2, (par[1] + y) / 2 + (0.045 if y > par[1] else -0.05), lab,
                ha="center", fontsize=8, color=BLUE)
    ax.text(0.80, 0.5, "Test +:\n95 + 396 = 491 people\nOnly 95 of them\nhave the disease.",
            fontsize=8.2, va="center", ha="left", color=RED)
    return save(fig, "freq_tree")


# ------------------------------------------------------------------ dice grid
def dice_grid(name="dice_grid", target=7):
    fig, ax = plt.subplots(figsize=(3.6, 3.5))
    for i in range(1, 7):
        for j in range(1, 7):
            s = i + j
            fc = PEACH if s == target else "white"
            ec = ORANGE if s == target else LGRAY
            ax.add_patch(Rectangle((j - 0.5, 6.5 - i), 1, 1, fc=fc, ec=GRAY, lw=0.6))
            ax.text(j, 7 - i, f"({i},{j})", ha="center", va="center", fontsize=6.8, color="#333333")
    ax.set_xlim(0.5, 6.5)
    ax.set_ylim(0.5, 6.5)
    ax.set_aspect("equal")
    ax.set_xticks(range(1, 7))
    ax.set_yticks(range(1, 7))
    ax.set_yticklabels([str(7 - k) for k in range(1, 7)])
    ax.xaxis.tick_top()
    ax.xaxis.set_label_position("top")
    ax.set_xlabel("Second die")
    ax.set_ylabel("First die")
    for s in ax.spines.values():
        s.set_visible(False)
    ax.tick_params(length=0)
    fig.tight_layout()
    return save(fig, name)


# ------------------------------------------------------------------ Venn diagrams
def venn_base(ax, la="A", lb="B", sep=0.62, r=0.5, a_fc="none", b_fc="none", box=True, alpha=1.0):
    if box:
        ax.add_patch(Rectangle((-1.15, -0.78), 2.3 + sep - 0.62, 1.56, fc="none", ec=NAVY, lw=1.0))
    ca = Circle((-sep / 2, 0), r, fc=a_fc, ec=NAVY, lw=1.1, alpha=alpha)
    cb = Circle((sep / 2, 0), r, fc=b_fc, ec=NAVY, lw=1.1, alpha=alpha)
    ax.add_patch(ca)
    ax.add_patch(cb)
    return ca, cb


def vax(ax, title=None, sep=0.62):
    ax.set_xlim(-1.2, 1.2 + sep - 0.62)
    ax.set_ylim(-0.84, 0.9)
    ax.set_aspect("equal")
    ax.axis("off")
    if title:
        ax.set_title(title, fontsize=9, pad=3)


def shade_region(ax, region, sep=0.62, r=0.5, color=SHADE):
    """region in {'A', 'B', 'AB', 'AorB', 'Aonly', 'notA', 'none'}"""
    xs = np.linspace(-1.15, 1.15 + sep - 0.62, 700)
    ys = np.linspace(-0.78, 0.78, 500)
    X, Y = np.meshgrid(xs, ys)
    inA = (X + sep / 2) ** 2 + Y ** 2 <= r ** 2
    inB = (X - sep / 2) ** 2 + Y ** 2 <= r ** 2
    m = {"A": inA, "B": inB, "AB": inA & inB, "AorB": inA | inB, "Aonly": inA & ~inB, "notA": ~inA,
         "none": ~(inA | inB)}[region]
    from matplotlib.colors import ListedColormap
    ax.contourf(X, Y, m.astype(float), levels=[0.5, 1.5], colors=[color], zorder=0)


def venn_complement_disjoint():
    fig, axs = plt.subplots(1, 2, figsize=(6.4, 2.2))
    ax = axs[0]
    vax(ax, "A and its complement $A^C$")
    ax.add_patch(Rectangle((-1.15, -0.78), 2.3, 1.56, fc=SHADE2, ec=NAVY, lw=1.0, zorder=0))
    ax.add_patch(Circle((0, 0), 0.55, fc=SHADE, ec=NAVY, lw=1.1, zorder=1))
    ax.text(0, 0, "A", ha="center", va="center", fontsize=12, fontweight="bold")
    ax.text(0.78, -0.55, "$A^C$", ha="center", va="center", fontsize=11)
    ax.text(-1.05, 0.62, "S", fontsize=9, color=NAVY, fontweight="bold")
    ax = axs[1]
    vax(ax, "Mutually exclusive: no overlap")
    ax.add_patch(Rectangle((-1.15, -0.78), 2.3, 1.56, fc="white", ec=NAVY, lw=1.0, zorder=0))
    ax.add_patch(Circle((-0.5, 0), 0.42, fc=SHADE, ec=NAVY, lw=1.1))
    ax.add_patch(Circle((0.5, 0), 0.42, fc=SHADE2, ec=NAVY, lw=1.1))
    ax.text(-0.5, 0, "A", ha="center", va="center", fontsize=12, fontweight="bold")
    ax.text(0.5, 0, "B", ha="center", va="center", fontsize=12, fontweight="bold")
    ax.text(-1.05, 0.62, "S", fontsize=9, color=NAVY, fontweight="bold")
    fig.tight_layout(w_pad=2.5)
    return save(fig, "venn_comp_disj")


def venn_union_inter():
    fig, axs = plt.subplots(1, 3, figsize=(7.0, 2.15))
    titles = [r"$A \cap B$  (A and B)", r"$A \cup B$  (A or B)", "P(A) + P(B) counts\nthe overlap twice"]
    for k, ax in enumerate(axs):
        vax(ax, titles[k])
        if k == 0:
            shade_region(ax, "AB")
        elif k == 1:
            shade_region(ax, "AorB")
        else:
            shade_region(ax, "Aonly", color=SHADE)
            shade_region(ax, "AB", color="#7FA9CF")
            xs = np.linspace(-1.15, 1.15, 700)
            ys = np.linspace(-0.78, 0.78, 500)
            X, Y = np.meshgrid(xs, ys)
            onlyB = ((X - 0.31) ** 2 + Y ** 2 <= 0.25) & ~((X + 0.31) ** 2 + Y ** 2 <= 0.25)
            ax.contourf(X, Y, onlyB.astype(float), levels=[0.5, 1.5], colors=[SHADE2], zorder=0)
            ax.annotate("counted twice", xy=(0, 0.05), xytext=(0, -0.65), ha="center", va="center", fontsize=7.5, color=RED,
                        arrowprops=dict(arrowstyle="-|>", color=RED, lw=0.8, mutation_scale=7))
        venn_base(ax)
        ax.text(-0.6, -0.05, "A", ha="center", va="center", fontsize=11, fontweight="bold")
        ax.text(0.6, -0.05, "B", ha="center", va="center", fontsize=11, fontweight="bold")
    fig.tight_layout(w_pad=1.0)
    return save(fig, "venn_union_inter")


def venn_values(name, la, lb, a_only, both, b_only, none, w=3.4, h=2.3, title=None):
    fig, ax = plt.subplots(figsize=(w, h))
    vax(ax, title)
    shade_region(ax, "Aonly", color="#DCE9F6")
    shade_region(ax, "AB", color="#B9D3EC")
    xs = np.linspace(-1.15, 1.15, 700)
    ys = np.linspace(-0.78, 0.78, 500)
    X, Y = np.meshgrid(xs, ys)
    onlyB = ((X - 0.31) ** 2 + Y ** 2 <= 0.25) & ~((X + 0.31) ** 2 + Y ** 2 <= 0.25)
    ax.contourf(X, Y, onlyB.astype(float), levels=[0.5, 1.5], colors=["#FBE3CF"], zorder=0)
    venn_base(ax)
    ax.text(-0.55, 0.57, la, ha="center", fontsize=8.6, fontweight="bold", color=NAVY)
    ax.text(0.55, 0.57, lb, ha="center", fontsize=8.6, fontweight="bold", color=NAVY)
    ax.text(-0.5, 0, a_only, ha="center", va="center", fontsize=9.5)
    ax.text(0, 0, both, ha="center", va="center", fontsize=9.5, fontweight="bold")
    ax.text(0.5, 0, b_only, ha="center", va="center", fontsize=9.5)
    ax.text(0.86, -0.62, none, ha="center", va="center", fontsize=9.5)
    fig.tight_layout()
    return save(fig, name)


def venn_numbered():
    fig, ax = plt.subplots(figsize=(3.2, 2.1))
    vax(ax)
    venn_base(ax)
    ax.text(-0.6, 0.57, "A", ha="center", fontsize=10, fontweight="bold", color=NAVY)
    ax.text(0.6, 0.57, "B", ha="center", fontsize=10, fontweight="bold", color=NAVY)
    for x, y, t in [(-0.5, 0, "1"), (0, 0, "2"), (0.5, 0, "3"), (0.86, -0.6, "4")]:
        ax.add_patch(Circle((x, y), 0.1, fc="white", ec=ORANGE, lw=1.0))
        ax.text(x, y, t, ha="center", va="center", fontsize=9, fontweight="bold", color=ORANGE)
    fig.tight_layout()
    return save(fig, "venn_numbered")


def cond_restrict():
    """Show a two-way table with the 'plays a sport' row highlighted: P(job | sport)."""
    fig, ax = blank(6.0, 1.85)
    cols = [0.18, 0.44, 0.64, 0.84]
    rows = [0.86, 0.6, 0.36, 0.12]
    data = [["", "Job", "No job", "Total"], ["Sport", "18", "62", "80"], ["No sport", "32", "88", "120"],
            ["Total", "50", "150", "200"]]
    ax.add_patch(Rectangle((0.06, rows[1] - 0.11), 0.88, 0.22, fc=PEACH, ec=ORANGE, lw=1.4))
    for i, r in enumerate(data):
        for j, t in enumerate(r):
            ax.text(cols[j], rows[i], t, ha="center", va="center", fontsize=9.5,
                    fontweight="bold" if (i == 0 or j == 0) else "normal",
                    color=RED if (i == 1 and j in (1, 3)) else "#1a1a1a")
    ax.plot([0.06, 0.94], [0.735, 0.735], color=GRAY, lw=0.6)
    ax.plot([0.06, 0.94], [0.245, 0.245], color=GRAY, lw=0.6)
    ax.text(0.97, 0.6, "Given \u201cplays a sport\u201d:\nlook only at this row.\n"
            r"$P(\mathrm{job}\mid\mathrm{sport})=\frac{18}{80}=0.225$", fontsize=8.4, va="center", color=RED)
    return save(fig, "cond_restrict")


def indep_vs_me():
    fig, axs = plt.subplots(1, 2, figsize=(5.0, 1.85))
    ax = axs[0]
    vax(ax, None); ax.set_title("Mutually exclusive", fontsize=10.5, pad=3)
    ax.add_patch(Rectangle((-1.15, -0.78), 2.3, 1.56, fc="white", ec=NAVY, lw=1.0))
    ax.add_patch(Circle((-0.5, 0.12), 0.36, fc=SHADE, ec=NAVY))
    ax.add_patch(Circle((0.5, 0.12), 0.36, fc=SHADE2, ec=NAVY))
    ax.text(-0.5, 0.12, "Heart", ha="center", va="center", fontsize=10)
    ax.text(0.5, 0.12, "Spade", ha="center", va="center", fontsize=10)
    ax.text(0, -0.5, "No overlap: a card cannot\nbe both a heart and a spade.", ha="center", va="center",
            fontsize=8.2, color=RED, linespacing=1.15)
    ax = axs[1]
    vax(ax, None); ax.set_title("Independent (they overlap)", fontsize=10.5, pad=3)
    shade_region(ax, "Aonly", color="#DCE9F6")
    shade_region(ax, "AB", color="#B9D3EC")
    shade_region(ax, "B", color="#FBE3CF")
    shade_region(ax, "AB", color="#B9D3EC")
    venn_base(ax, sep=0.62)
    ax.text(-0.52, 0, "Heart\nonly\n12", ha="center", va="center", fontsize=9, linespacing=1.1)
    ax.text(0, 0, "1", ha="center", va="center", fontsize=10.5, fontweight="bold")
    ax.text(0.52, 0, "King\nonly\n3", ha="center", va="center", fontsize=9, linespacing=1.1)
    ax.text(0.72, -0.62, "neither: 36", ha="center", fontsize=8.4)
    ax.text(0, 0.62, "overlap: the king of hearts", ha="center", fontsize=8.6, color=GRAY)
    fig.tight_layout(w_pad=1.0)
    return save(fig, "indep_vs_me")


def main():
    lln()
    sim_steps()
    sim_bar()
    tree_coins()
    dice_grid()
    venn_complement_disjoint()
    venn_union_inter()
    venn_values("venn_pets", "Dog", "Cat", "0.28", "0.10", "0.15", "0.47")
    venn_numbered()
    cond_restrict()
    tree_marbles()
    tree_store()
    tree_rain()
    tree_medical()
    freq_tree()
    indep_vs_me()
    # answer figures
    venn_values("ans_53", "A", "B", "0.4", "0.1", "0.2", "0.3")
    venn_values("ans_55", "Service S", "Service M", "120", "40", "180", "60")
    venn_values("ans_m6", "Spanish", "French", "13", "5", "7", "5")
    two_stage("ans_72", [("G", F(4, 10)), ("Y", F(6, 10))],
              {"G": [("G", F(3, 9)), ("Y", F(6, 9))], "Y": [("G", F(4, 9)), ("Y", F(5, 9))]},
              lambda p: {("G", "G"): r"$\frac{12}{90}$", ("G", "Y"): r"$\frac{24}{90}$",
                         ("Y", "G"): r"$\frac{24}{90}$", ("Y", "Y"): r"$\frac{30}{90}$"}[p],
              hl={("G", "G"), ("Y", "Y")}, w=4.8, h=2.5, col_x=[0.04, 0.3, 0.62], leaf_x=0.8, branch_fs=11, leaf_fs=10.5)
    two_stage("ans_74", [("Junior", "0.55"), ("Senior", "0.45")],
              {"Junior": [("Car", "0.20"), ("No car", "0.80")], "Senior": [("Car", "0.40"), ("No car", "0.60")]},
              lambda p: {("Junior", "Car"): "0.11", ("Junior", "No car"): "0.44", ("Senior", "Car"): "0.18",
                         ("Senior", "No car"): "0.27"}[p],
              hl={("Junior", "Car"), ("Senior", "Car")}, w=4.8, h=2.5, col_x=[0.04, 0.3, 0.62], leaf_x=0.84)
    two_stage("ans_95", [("Spam", "0.20"), ("Not spam", "0.80")],
              {"Spam": [("Flagged", "0.90"), ("Not flagged", "0.10")],
               "Not spam": [("Flagged", "0.05"), ("Not flagged", "0.95")]},
              lambda p: {("Spam", "Flagged"): "0.18", ("Spam", "Not flagged"): "0.02",
                         ("Not spam", "Flagged"): "0.04", ("Not spam", "Not flagged"): "0.76"}[p],
              hl={("Spam", "Flagged"), ("Not spam", "Flagged")}, w=5.2, h=2.5, col_x=[0.04, 0.28, 0.6],
              leaf_x=0.86)
    two_stage("ans_m11", [("Machine A", "0.60"), ("Machine B", "0.40")],
              {"Machine A": [("Defective", "0.03"), ("Good", "0.97")],
               "Machine B": [("Defective", "0.05"), ("Good", "0.95")]},
              lambda p: {("Machine A", "Defective"): "0.60 \u00d7 0.03 = 0.018",
                         ("Machine A", "Good"): "0.60 \u00d7 0.97 = 0.582",
                         ("Machine B", "Defective"): "0.40 \u00d7 0.05 = 0.020",
                         ("Machine B", "Good"): "0.40 \u00d7 0.95 = 0.380"}[p],
              hl={("Machine A", "Defective"), ("Machine B", "Defective")}, w=6.4, h=2.6,
              col_x=[0.04, 0.22, 0.48], leaf_x=0.66, leaf_head="Path probability")


if __name__ == "__main__":
    main()
    print("figures done")
