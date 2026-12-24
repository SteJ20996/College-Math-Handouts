"""Data for Statistics Handout 5 (same digit table as Handout 4): the table of random digits and helpers that read it.
Every random-digit selection in the handout is computed here, so it can be checked by script."""
import numpy as np

_rng = np.random.default_rng(4041)
FIRST_LINE = 101
N_LINES = 20
GROUPS = 8          # groups of 5 digits per line
LINES = {}
for i in range(N_LINES):
    LINES[FIRST_LINE + i] = "".join(str(d) for d in _rng.integers(0, 10, GROUPS * 5))


def line_groups(n):
    s = LINES[n]
    return " ".join(s[i:i + 5] for i in range(0, len(s), 5))


def read(start_line, width, valid, k, distinct=True):
    """Read labels of `width` digits from start_line (continuing to the next lines if needed).
    valid(label_str) -> True if the label is in use. Returns (trace, chosen).
    trace: list of (label, status) where status is 'pick', 'skip' (not a label) or 'repeat'."""
    digits = "".join(LINES[n] for n in range(start_line, FIRST_LINE + N_LINES))
    trace, chosen = [], []
    pos = 0
    while len(chosen) < k:
        lab = digits[pos:pos + width]
        pos += width
        if not valid(lab):
            trace.append((lab, "skip"))
        elif distinct and lab in chosen:
            trace.append((lab, "repeat"))
        else:
            trace.append((lab, "pick"))
            chosen.append(lab)
    return trace, chosen


def rng_range(lo, hi, w):
    return lambda s: len(s) == w and lo <= int(s) <= hi


if __name__ == "__main__":
    for n in LINES:
        print(n, line_groups(n))



# ---------------------------------------------------------------- hand simulations with the digit table
def digits_from(line, n=None):
    d = "".join(LINES[k] for k in range(line, FIRST_LINE + N_LINES))
    return d if n is None else d[:n]


def ex21():
    """Free throws, 70%: digits 0-6 make, 7-9 miss; 4 digits per trial; line 101 = 10 trials."""
    d = digits_from(101, 40)
    trials = [d[i:i + 4] for i in range(0, 40, 4)]
    made = [sum(c in "0123456" for c in t) for t in trials]
    return trials, made, sum(m == 4 for m in made)


def ex22():
    """Blood type A, 42%: pairs 00-41 = type A; 5 pairs per trial; lines 102-106 = 20 trials."""
    d = digits_from(102, 200)
    trials = []
    for i in range(20):
        prs = [d[i * 10 + 2 * j: i * 10 + 2 * j + 2] for j in range(5)]
        trials.append(prs)
    counts = [sum(int(p) <= 41 for p in t) for t in trials]
    return trials, counts, sum(c >= 2 for c in counts)


def cp22():
    """Fair coin, even digit = heads; 4 digits per trial; line 107 = 10 trials. At least 3 heads."""
    d = digits_from(107, 40)
    trials = [d[i:i + 4] for i in range(0, 40, 4)]
    heads = [sum(int(c) % 2 == 0 for c in t) for t in trials]
    return trials, heads, sum(h >= 3 for h in heads)


def m8():
    """Children until a girl or 3 children. Digit 0-4 boy, 5-9 girl. Line 112, 15 families."""
    d = digits_from(112)
    pos, fams = 0, []
    for _ in range(15):
        f = ""
        while True:
            c = d[pos]; pos += 1
            f += c
            if c in "56789" or len(f) == 3:
                break
        fams.append(f)
    sizes = [len(f) for f in fams]
    return fams, sizes, sum(s == 3 for s in sizes), pos


# ---------------------------------------------------------------- computer simulations (seeded)
def comp_sim(p, n, reps, seed, cond):
    rng = np.random.default_rng(seed)
    x = rng.binomial(n, p, reps)
    return x, int(cond(x).sum())


def sim_ex21():  # 1000 trials of 4 shots, all made
    return comp_sim(0.7, 4, 1000, 21, lambda x: x == 4)


def sim_ex22():  # 1000 groups of 5 donors, at least 2 type A
    return comp_sim(0.42, 5, 1000, 22, lambda x: x >= 2)


def sim_cp23():  # 200 quizzes of 10 guesses (1 in 5), at least 5 right
    return comp_sim(0.2, 10, 200, 23, lambda x: x >= 5)


def sim_cp24():  # 100 trials of 8 boxes, prize 1 in 5, no prize
    return comp_sim(0.2, 8, 100, 24, lambda x: x == 0)


def lln_runs():
    out = []
    for seed in (4, 34):
        rng = np.random.default_rng(seed)
        t = rng.integers(0, 2, 2000)
        out.append(np.cumsum(t) / np.arange(1, 2001))
    return out


if __name__ == "__main__":
    print(ex21()); print(ex22()); print(cp22()); print(m8())
    for f in (sim_ex21, sim_ex22, sim_cp23, sim_cp24):
        print(f.__name__, f()[1])
