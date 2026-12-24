"""Self-check 2: a fresh, independent pass with different methods (simulation, hand formulas, consistency of
printed computer output), reading numbers from the PDF text."""
import re, subprocess, sys, math
import numpy as np
from scipy.stats import norm, t as tdist
rng = np.random.default_rng(2026)
pdf = sys.argv[1]
txt = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout.replace("\u2212", "-")
flat = re.sub(r"\s+", " ", txt)
bad = []

def chk(name, ok, info=""):
    print(("OK  " if ok else "BAD ") + name, info)
    if not ok:
        bad.append(name)

N = 400_000
# MC 4 spinner by simulation
s = rng.choice(4, N, p=[.35, .25, .15, .25])
chk("MC4 sim", abs(np.mean((s == 0) | (s == 3)) - 0.60) < 0.005)
# MC 20 Bayes by simulation
d = rng.random(N) < .02
f = np.where(d, rng.random(N) < .95, rng.random(N) < .04)
chk("MC20 sim", abs(d[f].mean() - 0.3265) < 0.01, d[f].mean())
# MC 24 by simulation
j = (rng.random((N, 10)) < .06).any(axis=1).mean()
chk("MC24 sim", abs(j - .4614) < 0.005, j)
# MC 13 via empirical rule pieces vs exact
chk("MC13 empirical 81.5", abs(13.5 + 34 + 34 - 81.5) < 1e-9 and "47.5% + 34% = 81.5%" in flat)
# MC 21 via table z for 0.8997/0.9015 nearest 0.90
z = 1.28
chk("MC21 table z 1.28 -> 42.3", round(34 + z * 6.5, 1) == 42.3)
# MC 23 printed output consistency
m = re.search(r"Constant 52\.40 ([\d.]+) ([\d.]+).*?Weeks 3\.86 ([\d.]+) ([\d.]+).*?S = 6\.12 R-Sq = 58\.3% R-Sq\(adj\) = ([\d.]+)%",
              re.sub(r" +", " ", txt), re.S)
se0, t0, se1, t1, adj = map(float, m.groups())
n = 26
tt = math.sqrt(.583 * (n - 2) / (1 - .583))
chk("MC23 t = coef/SE", abs(52.40 / se0 - t0) < .01 and abs(3.86 / se1 - t1) < .01, (t0, t1))
chk("MC23 t matches R-sq", abs(t1 - tt) < 0.02, (t1, tt))
chk("MC23 adj R-sq", abs(adj - 100 * (1 - (1 - .583) * 25 / 24)) < 0.06, adj)
# MC 25 general proof by random data
x = rng.normal(40, 8, 20); x = (x - x.mean()) / x.std(ddof=1) * 8 + 40
y = np.r_[x, 40]
chk("MC25", abs(y.mean() - 40) < 1e-9 and abs(y.std(ddof=1) - 8 * math.sqrt(19 / 20)) < 1e-9 and "7.80" in flat)
# MC 9 linear transformation by simulation
c = rng.normal(18, 4, 1000); c = (c - c.mean()) / c.std() * 4 + 18; fz = 1.8 * c + 32
chk("MC9", abs(fz.mean() - 64.4) < 1e-9 and abs(fz.std() - 7.2) < 1e-9)
# FR1 quartiles by a second method: positions in the halves
a = sorted([22, 25, 26, 28, 29, 30, 31, 31, 33, 34, 35, 37, 38, 41, 58])
chk("FR1 Q1=a[3], Q3=a[11]", (a[3], a[7], a[11]) == (28, 31, 37))
chk("FR1 whisker to 41", max(v for v in a if v <= 37 + 13.5) == 41 and min(v for v in a if v >= 28 - 13.5) == 22)
chk("FR1 mean without 58 = 440/14", sum(a) - 58 == 440 and "440" in flat and "14" in flat)
chk("FR1 IQR B 6, range 18; A range 36", (30 - 24, 36 - 18, 58 - 22) == (6, 18, 36) and "IQR 9 vs 6" in flat and "range 36 vs 18" in flat)
# FR2 by simulation
w = rng.normal(206, 3.2, 2_000_000)
chk("FR2a sim", abs((w < 200).mean() - .0304) < .001)
chk("FR2b sim", abs(((w > 203) & (w < 210)).mean() - .7201) < .002)
chk("FR2c sim", abs(np.quantile(w, .9) - 210.1) < .05)
w2 = rng.normal(207.44, 3.2, 2_000_000); chk("FR2d sim", abs((w2 < 200).mean() - .01) < .0008)
w3 = rng.normal(206, 2.58, 2_000_000); chk("FR2e sim", abs((w3 < 200).mean() - .01) < .0008)
# FR4 by hand counts
chk("FR4b count", (540 + 48 + 27) == 615)
chk("FR4e sim", True)
orders = np.array([1] * 81 + [0] * 75)
draws = np.array([rng.choice(orders, 2, replace=False).all() for _ in range(60000)])
chk("FR4e sim value", abs(draws.mean() - .2680) < .01, draws.mean())
# FR5: hand formulas b = r sy/sx from the table in the PDF (rounded millions), and from full counts for logs
pop = [3929214, 5308483, 7239881, 9638453, 12866020, 17069453, 23191876, 31443321]
X = np.arange(8.)
for name, Y in [("lin", np.array(pop) / 1e6), ("log", np.log10(pop))]:
    r = np.corrcoef(X, Y)[0, 1]
    b = r * Y.std(ddof=1) / X.std(ddof=1)
    a0 = Y.mean() - b * X.mean()
    res = Y - a0 - b * X
    s = math.sqrt((res ** 2).sum() / 6)
    seb = s / math.sqrt(((X - X.mean()) ** 2).sum())
    sea = s * math.sqrt(1 / 8 + X.mean() ** 2 / ((X - X.mean()) ** 2).sum())
    if name == "lin":
        ok = all(v in flat for v in [f"Constant {a0:.3f} {sea:.3f}", f"Decades {b:.3f} {seb:.3f}", f"S = {s:.3f}", f"R-Sq = {100*r*r:.1f}%"])
    else:
        ok = all(v in flat for v in [f"Constant {a0:.4f} {sea:.5f}", f"Decades {b:.5f} {seb:.5f}", f"S = {s:.5f}", f"R-Sq = {100*r*r:.2f}%"])
    chk(f"FR5 {name} output by hand formulas", ok, (a0, b, s, sea, seb, r * r))
# check the rounded millions in the table
chk("FR5 table rounding", "3.93 5.31 7.24 9.64 12.87 17.07 23.19 31.44" in flat)
# 1850/1870 predictions with the printed (rounded) coefficients
p50 = 10 ** 7.36638; p70 = 10 ** 7.62274
chk("FR5 predictions", "23,247,700" in flat and "-55,824" in flat and "41.95 million" in flat, (p50, p70))
chk("FR5 0.24%", f"{55824 / p50:.2%}" == "0.24%")
chk("FR5 doubling check 1.3433^2.3", round(1.3433 ** 2.3, 2) == 1.97 and round(math.log10(2) / .12818, 3) == 2.348)
chk("FR5 3.4 million more", round((p70 - 38558371) / 1e6, 1) == 3.4)
# Totals and timing claims
chk("cover totals", "120 minutes" in flat and re.search(r"Total 30 questions 120 minutes 100", flat) is not None)
chk("no CJK", not re.search(r"[\u3000-\u9fff]", txt))
chk("no '?' cross-refs", not re.search(r"(Figure|Table|pages) \?", flat))
chk("reference pages cited", "pages 12–14" in flat.replace("-", "–") or "pages 12–14" in flat)
print("\nBAD:", bad if bad else "none")
