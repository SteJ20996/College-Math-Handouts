"""Pass 3: fresh check that reads only the PDF text (pdftotext), independent of data4.py."""
import re, subprocess, sys
from math import comb
pdf = sys.argv[1]
t = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
flat = " ".join(t.split())
ok = bad = 0
def chk(name, cond, info=""):
    global ok, bad
    if cond: ok += 1
    else: bad += 1; print("FAIL", name, info)
# random digit table from the appendix
lines = {}
for m in re.finditer(r"^\s*(1[01]\d|120)\s+((?:\d{5}\s+){7}\d{5})\s*$", t, re.M):
    lines[int(m.group(1))] = "".join(m.group(2).split())
chk("table has 20 lines", len(lines) == 20 and all(len(v) == 40 for v in lines.values()), len(lines))
def pick(line, width, lo, hi, n, allow_repeat=False):
    digits = "".join(lines[l] for l in range(line, 121))
    out, i = [], 0
    while len(out) < n:
        g = digits[i:i + width]; i += width
        v = int(g)
        if lo <= v <= hi and (allow_repeat or g not in out): out.append(g)
    return out
def has(name, s):
    chk(name, s in flat, s)
# (name, line, width, lo, hi, n, expected text in answers/examples)
cases = [
    ("Ex 2.1", 112, 2, 1, 25, 4, "13, 12, 23, 15"),
    ("2.2", 107, 1, 1, 9, 3, "Players 5, 7, 2"),
    ("2.3", 110, 2, 1, 40, 5, "27, 04, 37, 03, 13"),
    ("2.4", 104, 3, 1, 450, 4, "308, 229, 057, 254"),
    ("Ex 3.2 seniors", 120, 1, 1, 8, 2, "Seniors 8 and 2"),
    ("Ex 3.2 juniors", 117, 2, 1, 20, 3, "Juniors 12, 14, 16"),
    ("7.3", 119, 2, 1, 16, 4, "03, 08, 06, 02"),
    ("M4", 115, 2, 1, 45, 3, "Students 33, 23, 28"),
]
for name, line, w, lo, hi, n, exp in cases:
    got = pick(line, w, lo, hi, n)
    nums = re.findall(r"\d+", exp)
    if w == 1 or name.startswith("Ex 3.2"):
        nums = [x.zfill(w) for x in nums]
    chk(name + " selection", got == nums, (got, nums))
    has(name + " text", exp)
# Ex 7.2: labels 0-9, line 113, first five different digits
got = pick(113, 1, 0, 9, 5)
chk("Ex 7.2", got == list("34896"), got); has("Ex 7.2 text", "3, 4, 8, 9, 6")
rest = sorted(set("0123456789") - set(got)); has("Ex 7.2 rest", ", ".join(rest))
# Ex 8.2 first six digits of line 114 and even/odd rule
six = lines[114][:6]; has("Ex 8.2 digits", six)
for i, d in enumerate(six, 1):
    side = "left" if int(d) % 2 == 0 else "right"
    other = "right" if side == "left" else "left"
    has(f"Ex 8.2 person {i}", f"{i} {d} {'even' if int(d)%2==0 else 'odd'} {side} {other}")
# simulations: exact one-sided P from the hypergeometric, compare with the stated count out of 100
def exactP(n1, n2, k, x1):
    N = n1 + n2; tot = comb(N, k); obs = x1 / n1 - (k - x1) / n2
    return sum(comb(k, a) * comb(N - k, n1 - a) for a in range(0, min(k, n1) + 1)
               if a / n1 - (k - a) / n2 >= obs - 1e-9) / tot, obs
for name, n1, n2, x1, x2, count in [("Ex 9.1", 10, 10, 8, 3, 3), ("9.4", 15, 15, 11, 4, 1),
                                     ("9.5", 15, 15, 9, 7, 35), ("M12", 12, 12, 9, 3, 2)]:
    p, obs = exactP(n1, n2, x1 + x2, x1)
    sd = (p * (1 - p) / 100) ** 0.5
    chk(f"{name} count plausible", abs(count / 100 - p) <= 3 * sd + 0.01, (count, round(p, 3)))
    chk(f"{name} conclusion", (p < 0.05) == (count <= 5), (p, count))
    print(f"  {name}: observed {obs:.3f}, stated {count}/100, exact P {p:.3f}")
# arithmetic
for name, s in [("Ex 1.1 384/600", "0.64"), ("Ex 3.1 list", "7, 22, 37, 52"),
                ("Ex 3.1 cluster", "4 × 20 = 80"), ("3.2 list", "7, 27, 47, 67, 87"),
                ("3.3", "10 × 12 = 120"), ("6.5", "3 × 2 × 2 = 12"), ("Ex 6.1", "60 ÷ 6 = 10"),
                ("M3 strata", "each with 1,250 trees"), ("M3 cluster", "2 × 50 = 100"),
                ("4.5 pct", "18%"), ("M10 sizes", "10 beginners to each program")]:
    has(name, s)
src = open("content_a.py").read() + open("content_c.py").read()  # these two are drawn as math images
chk("Ex 3.1 k", 1200 / 80 == 15 and "dfrac{1200}{80} = 15" in src)
chk("3.2 last", 7 + 29 * 20 == 587 and "29 \\\\times 20 = 587" in src)
chk("6.5 per treatment", 240 / 12 == 20 and "20" in flat)
chk("no old homerooms", "40 homerooms" not in flat and "close to 80" not in flat)
chk("no old trees", "rows of 40 trees" not in flat)
cjk = re.findall(r"[\u2e80-\u9fff\uf900-\ufaff\uff00-\uffef]", t)
chk("0 CJK", not cjk, len(cjk))
print(f"pass 3: {ok} checks ok, {bad} failed")
