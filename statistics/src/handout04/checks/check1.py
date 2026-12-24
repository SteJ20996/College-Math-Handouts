"""Self-check pass 1: recompute every random-digit selection, simulation count and stated number,
and look for each result in the PDF text."""
import sys, os, re, subprocess
from fractions import Fraction as Fr
from math import comb
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import numpy as np
from data4 import LINES, sim

pdf = sys.argv[1]
txt = subprocess.run(["pdftotext", pdf, "-"], capture_output=True, text=True).stdout
flat = re.sub(r"\s+", " ", txt)
ok = fail = 0
def check(name, cond, info=""):
    global ok, fail
    if cond: ok += 1
    else:
        fail += 1; print("FAIL", name, info)

# 0 CJK
cjk = re.findall(r"[\u2e80-\u9fff\uac00-\ud7af\uf900-\ufaff\uff00-\uffef]", txt)
check("no CJK", not cjk, cjk[:5])

def rd(line, w, lo, hi, k):
    s = "".join(LINES[n] for n in sorted(LINES) if n >= line)
    out = []
    for i in range(0, len(s), w):
        lab = s[i:i + w]
        if len(lab) == w and lo <= int(lab) <= hi and lab not in out:
            out.append(lab)
        if len(out) == k: break
    return out

cases = [("Ex 2.1", 112, 2, 1, 25, 4, "13, 12, 23, 15"),
         ("CP 2.2", 107, 1, 1, 9, 3, "5, 7, 2"),
         ("CP 2.3", 110, 2, 1, 40, 5, "27, 04, 37, 03, 13"),
         ("CP 2.4", 104, 3, 1, 450, 4, "308, 229, 057, 254"),
         ("Ex 3.2 seniors", 120, 1, 1, 8, 2, "8 and 2"),
         ("Ex 3.2 juniors", 117, 2, 1, 20, 3, "12, 14, 16"),
         ("Ex 7.2", 113, 1, 0, 9, 5, "3, 4, 8, 9, 6"),
         ("CP 7.3", 119, 2, 1, 16, 4, "03, 08, 06, 02"),
         ("M4", 115, 2, 1, 45, 3, "33, 23, 28")]
for name, line, w, lo, hi, k, shown in cases:
    got = rd(line, w, lo, hi, k)
    exp = [x.strip() for x in re.split(r",|and", shown)]
    check(name, [g.lstrip("0") or "0" for g in got] == [e.lstrip("0") or "0" for e in exp], (got, shown))
    check(name + " in PDF", shown in flat, shown)
# printed lines in appendix match the data
for n, s in LINES.items():
    g = " ".join(s[i:i+5] for i in range(0, 40, 5))
    check(f"line {n} printed", g in flat, g)
# Ex 8.2 parity table
d = LINES[114][:6]
check("Ex 8.2 digits", d == "974760" and "974760" in flat, d)
# simulations: counts printed and close to exact probabilities
def exact(t, n, x1):
    obs = Fr(x1, n) - Fr(t - x1, n)
    p = sum(comb(t, a) * comb(2*n - t, n - a) for a in range(max(0, t - n), min(t, n) + 1)
            if Fr(a, n) - Fr(t - a, n) >= obs) / comb(2*n, n)
    return float(p)
for key, (t, n, x1, seed), cnt in [("ex91", (11, 10, 8, 10), 3), ("cp92", (15, 15, 11, 6), 1),
                                    ("cp93", (16, 15, 9, 4), 35), ("m12", (12, 12, 9, 2), 2)]:
    _, obs, c = sim(key)
    check(f"sim {key} count", c == cnt, (c, cnt))
    print(f"  sim {key}: obs {obs:.3f}, count {c}/100, exact P = {exact(t, n, x1):.3f}")
# arithmetic stated in the handout
arith = [(Fr(384, 600), Fr(64, 100)), (Fr(1200, 80), 15), (Fr(600, 30), 20), (7 + 29 * 20, 587),
         (Fr(6, 60), Fr(1, 10)), (Fr(4, 40), Fr(1, 10)), (Fr(54, 300), Fr(18, 100)), (300 - 54, 246),
         (Fr(240, 12), 20), (Fr(870, 1500), Fr(58, 100)), (Fr(8, 10) - Fr(3, 10), Fr(1, 2)),
         (Fr(9, 12) - Fr(3, 12), Fr(1, 2)), (3 * 2, 6), (Fr(60, 6), 10), (3 * 2 * 2, 12), (4 * 20, 80),
         (3 * 30, 90), (10 * 12, 120)]
for i, (a, b) in enumerate(arith):
    check(f"arith {i}", a == b, (a, b))
check("7/15", round(7 / 15, 2) == 0.47); check("2/15", round(2 / 15, 2) == 0.13)
# systematic sample figure: k = 40/5 = 8, start 3
check("systematic", [3 + 8 * i for i in range(5)] == [3, 11, 19, 27, 35] and "3, 11, 19, 27 and 35" in flat)
# Ex 2.2 technology list
seq = [128, 47, 301, 47, 220, 9, 16]; out = []
for x in seq:
    if 1 <= x <= 350 and x not in out and len(out) < 5: out.append(x)
check("Ex 2.2", out == [128, 47, 301, 220, 9] and "128, 47, 301, 220 and 9" in flat)
# Problem 4.3 figure: centers and spreads of the four methods (same seed and draws as figures.py)
rng = np.random.default_rng(31)
for t, p, n in [("A", 0.30, 40), ("B", 0.22, 700), ("C", 0.30, 700), ("D", 0.38, 40)]:
    v = rng.binomial(n, p, 70) / n
    print(f"  4.3 Method {t}: mean {v.mean():.3f}, sd {v.std(ddof=1):.3f}")
print(f"pass 1: {ok} checks ok, {fail} failed")
