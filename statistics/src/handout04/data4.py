"""Data for Statistics Handout 4: the table of random digits and helpers that read it.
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


# Problem 4.4: 24 weekly estimates of p = 0.35. Weeks 1-8: 20 students met on campus at 9 p.m.; weeks 9-16: 80
# such students (among them the proportion is 0.56); weeks 17-24: an SRS of 80 students.
_w = np.random.default_rng(4192)
WEEKLY = np.concatenate([_w.binomial(20, 0.56, 8) / 20, _w.binomial(80, 0.56, 8) / 80, _w.binomial(80, 0.35, 8) / 80])


if __name__ == "__main__":
    for n in LINES:
        print(n, line_groups(n))


# ---------------------------------------------------------------- simulations for Part 9
def simulate(successes, n1, n2, reps, seed):
    """Re-randomize: put `successes` successes among n1 + n2 units at random, split into groups of n1 and n2,
    return the list of (p1_hat - p2_hat) as exact fractions in units of 1/n (n1 == n2)."""
    rng = np.random.default_rng(seed)
    pool = np.array([1] * successes + [0] * (n1 + n2 - successes))
    out = []
    for _ in range(reps):
        rng.shuffle(pool)
        x1 = int(pool[:n1].sum())
        x2 = successes - x1
        out.append(round(x1 / n1 - x2 / n2, 10))
    return out


# (successes total, n per group, observed group-1 successes, seed)
SIMS = {
    "ex91": (11, 10, 8, 10),     # drug 8 of 10 improved, placebo 3 of 10
    "cp92": (15, 15, 11, 6),    # new method 11 of 15 passed, old 4 of 15
    "cp93": (16, 15, 9, 4),     # 9 of 15 vs 7 of 15
    "m12": (12, 12, 9, 2),      # standing desks 9 of 12 vs regular 3 of 12
}


def sim(key):
    t, n, x1, seed = SIMS[key]
    diffs = simulate(t, n, n, 100, seed)
    obs = round(x1 / n - (t - x1) / n, 10)
    count = sum(d >= obs - 1e-9 for d in diffs)
    return diffs, obs, count
