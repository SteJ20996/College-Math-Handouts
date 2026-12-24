"""Self-check 1: re-solve the exam from the PDF text (independent of the build code)."""
import re, subprocess, sys, math
import numpy as np
from scipy.stats import norm, linregress

pdf = sys.argv[1]
txt = subprocess.run(["pdftotext", "-raw", pdf, "-"], capture_output=True, text=True).stdout
txt = txt.replace("\u2212", "-")
key_start = txt.index("Answer Key and Scoring Guide")
exam, key = txt[:key_start], txt[key_start:]
bad = []

def chk(name, ok, info=""):
    print(("OK  " if ok else "BAD ") + name, info)
    if not ok:
        bad.append(name)

# --- CJK
cjk = re.findall(r"[\u3000-\u9fff\uff00-\uffef]", txt)
chk("0 CJK", not cjk, len(cjk))

# --- MC options from exam text
sec1 = exam[exam.index("Section I: Multiple Choice"):exam.index("Section II: Free Response")]
qs = {}
for m in re.finditer(r"\n(\d{1,2})\. (.*?)(?=\n\d{1,2}\. |\Z)", sec1, re.S):
    n = int(m.group(1))
    body = m.group(2)
    opts = dict(re.findall(r"\(([A-E])\) (.*?)(?=\n\([A-E]\) |\n|$)", body))
    qs[n] = (body, opts)
chk("25 MC questions found", sorted(qs) == list(range(1, 26)), sorted(qs))

# key letters from the key table / list
keyl = dict((int(a), b) for a, b in re.findall(r"\n(\d{1,2})\. \(([A-E])\)", key))
chk("25 key letters", len(keyl) == 25)

def num(s):
    m = re.search(r"-?\d[\d,]*\.?\d*", s)
    return float(m.group(0).replace(",", "")) if m else None

def which(n, val, tol):
    hits = [l for l, o in qs[n][1].items() if num(o) is not None and abs(num(o) - val) <= tol]
    return hits

computed = {
    4: (1 - (0.35 + 0.25 + 0.15)) + 0.35,
    5: (107 - 86) / 12,
    6: 0.82,
    7: 2 * 3,
    10: 24 / (24 + 96),
    13: 100 * (norm.cdf(50.4, 50, .4) - norm.cdf(49.2, 50, .4)),
    15: 109 - (31 + 4.2 * 20),
    18: 100 * 19 / 25,
    20: 0.02 * .95 / (0.02 * .95 + .98 * .04),
    21: norm.ppf(.9, 34, 6.5),
    23: math.sqrt(.583),
    24: 1 - .94 ** 10,
}
tols = {13: 0.6, 20: 0.0001, 21: 0.05, 23: 0.001, 24: 0.0001}
for n, v in computed.items():
    h = which(n, v, tols.get(n, 1e-6))
    if n == 13:  # 68-95-99.7 rule gives 81.5
        h = which(n, 81.5, 1e-6)
    chk(f"MC {n} value {v:.4f}", h == [keyl[n]], (h, keyl[n]))
# MC 9: 1.8*18+32, 1.8*4
o9 = qs[9][1][keyl[9]]
chk("MC 9", "64.4" in o9 and "7.2" in o9 and o9.index("64.4") < o9.index("7.2"), o9)
# MC 8: fences
q1, q3 = 24, 38; i = q3 - q1
chk("MC 8 fences", 15 >= q1 - 1.5 * i and 71 > q3 + 1.5 * i and "71" in qs[8][1][keyl[8]])
# MC 16 SD
best = None
for l, o in qs[16][1].items():
    v = [float(x) for x in o.split(",")]
    sd = np.std(v, ddof=1)
    if best is None or sd > best[0]:
        best = (sd, l)
    chk(f"MC 16 option {l} mean 6", abs(np.mean(v) - 6) < 1e-9)
chk("MC 16 largest SD", best[1] == keyl[16], best)
# MC 25 adding the mean
v = np.r_[np.full(10, 32.0), np.full(10, 48.0)]
v = (v - v.mean()) / v.std(ddof=1) * 8 + 40
w = np.r_[v, 40]
chk("MC 25 SD decreases", w.std(ddof=1) < 8 and abs(w.mean() - 40) < 1e-9 and "decreases" in qs[25][1][keyl[25]])
# MC 3: histogram counts -> mean > median
counts = [20, 24, 12, 8, 5, 4, 2, 1]
mids = np.arange(10, 170, 20)
data = np.repeat(mids, counts)
cum = np.cumsum(counts); k = np.searchsorted(cum, 38.5); before = cum[k - 1] if k else 0
med_interp = 20 * k + 20 * (38.5 - before) / counts[k]
chk("MC 3 76 students", sum(counts) == 76 and "76" in qs[3][0])
chk("MC 3 mean>median", data.mean() > np.median(data) and data.mean() > med_interp + 5 and "mean is greater" in qs[3][1][keyl[3]], (data.mean(), np.median(data), med_interp))
# MC 14 independence
chk("MC 14", abs(.4 * .5 - .2) < 1e-12 and qs[14][1][keyl[14]].startswith("A and B are independent, and they are not"))
# letter balance
from collections import Counter
print("letter counts", Counter(keyl.values()))

# --- FR 1
a = [22, 25, 26, 28, 29, 30, 31, 31, 33, 34, 35, 37, 38, 41, 58]
chk("FR1 data in exam", " ".join(map(str, a)) in exam.replace("\n", " "))
srt = sorted(a)
lo, hi = srt[:7], srt[8:]
f5 = (srt[0], np.median(lo), np.median(srt), np.median(hi), srt[-1])
chk("FR1 five-number", "min 22, Q1 28, median 31, Q3 37, max 58" in key, f5)
iqr = f5[3] - f5[1]
chk("FR1 fences", (f5[1] - 1.5 * iqr, f5[3] + 1.5 * iqr) == (14.5, 50.5))
chk("FR1 mean 33.2", abs(np.mean(a) - 33.2) < 1e-9 and "33.2" in exam)
b2 = [x for x in a if x != 58]
chk("FR1 without 58", f"{np.mean(b2):.1f}" in key and np.median(b2) == 31, (np.mean(b2), np.median(b2)))
b = [18, 21, 23, 24, 25, 26, 26, 27, 28, 29, 30, 30, 32, 34, 36]
sb = sorted(b)
chk("FR1 store B table", re.search(r"B 15 27\.3 4\.8 18 24 27 30 36", exam) is not None and
    (np.median(sb[:7]), np.median(sb), np.median(sb[8:])) == (24, 27, 30) and f"{np.std(b, ddof=1):.1f}" == "4.8")
# --- FR 2
vals = {"0.0304": norm.cdf(200, 206, 3.2), "0.7201": norm.cdf(210, 206, 3.2) - norm.cdf(203, 206, 3.2),
        "210.1": norm.ppf(.9, 206, 3.2), "207.4": 200 + norm.ppf(.99) * 3.2, "2.58": 6 / norm.ppf(.99)}
for s, v in vals.items():
    d = len(s.split(".")[1])
    chk(f"FR2 {s}", f"{v:.{d}f}" == s and s in key, v)
chk("FR2 table answers", f"{norm.cdf(-1.88):.4f}" == "0.0301" and round(round(norm.cdf(1.25), 4) - round(norm.cdf(-0.94), 4), 4) == 0.7208 and "0.7208" in key)
# --- FR 4
tab = {"Phone": (81, 459), "Computer": (48, 432), "Tablet": (27, 153)}
for k, (r, n) in tab.items():
    chk(f"FR4 row {k}", re.search(rf"{k} {r} {n} {r + n}", exam) is not None)
tot = sum(r + n for r, n in tab.values()); ret = sum(r for r, n in tab.values())
chk("FR4 totals", tot == 1200 and ret == 156 and re.search(r"Total 156 1,044 1,200", exam) is not None)
fr4 = {"0.13": ret / tot, "0.5125": (540 + ret - 81) / tot, "0.10": 48 / 480, "0.15": 81 / 540,
       "0.2680": 81 / 156 * 80 / 155, "0.3415": 1 - .87 ** 3}
for s, v in fr4.items():
    d = len(s.split(".")[1])
    chk(f"FR4 {s}", f"{v:.{d}f}" == s and s in key, v)
# --- FR 5
pop = [3929214, 5308483, 7239881, 9638453, 12866020, 17069453, 23191876, 31443321]
row = re.search(r"Population \(millions\) ([\d. ]+)", exam).group(1).split()
chk("FR5 table", [float(x) for x in row[:8]] == [round(p / 1e6, 2) for p in pop], row)
x = np.arange(8)
L = linregress(x, np.array(pop) / 1e6)
G = linregress(x, np.log10(pop))
chk("FR5 linear output", f"{L.intercept:.3f}" in exam and f"{L.slope:.3f}" in exam and f"{100 * L.rvalue ** 2:.1f}%" in exam)
chk("FR5 log output", "6.5973" in exam and "0.12818" in exam and f"{G.intercept:.4f}" == "6.5973" and
    f"{G.slope:.5f}" == "0.12818" and f"{100 * G.rvalue ** 2:.2f}%" in exam, (G.intercept, G.slope))
lres = np.array(pop) / 1e6 - (L.intercept + L.slope * x)
chk("FR5 linear residual pattern +,-,+", lres[0] > 0 and lres[3] < 0 and lres[-1] > 0)
p50 = 10 ** (6.5973 + .12818 * 6); p70 = 10 ** (6.5973 + .12818 * 8)
chk("FR5 1850", f"{p50:,.0f}" in key and f"{23191876 - p50:,.0f}" in key.replace("-", "-"), (p50, 23191876 - p50))
chk("FR5 1870", f"{p70 / 1e6:.2f}" in key, p70)
chk("FR5 growth factor", f"{10 ** .12818:.3f}" == "1.343" and "1.343" in key)
chk("FR5 doubling", abs(10 * math.log10(2) / .12818 - 23.5) < 0.05 and "23.5 years" in key)
chk("FR5 log example", f"{math.log10(3929214):.3f}" == "6.594" and "6.594" in exam)
# --- points (layout text: the rubric tables)
lay = subprocess.run(["pdftotext", "-layout", pdf, "-"], capture_output=True, text=True).stdout
lay = lay[lay.index("Answer Key and Scoring Guide"):]
chk("points add to 100", 25 * 2 + 4 * 9 + 14 == 100)
for qn, pts in [(1, 9), (2, 9), (3, 9), (4, 9), (5, 14)]:
    part = lay[lay.index(f"Section II, Question {qn} ({pts} points)"):]
    end = part.find("Section II, Question", 10)
    part = part[:end if end > 0 else part.find("Sources and Figure Credits")]
    part = part[part.index("Part") :]
    rows = re.findall(r"^\s*\(([a-f])\)\s+(\d+)\s{2,}", part, re.M)
    chk(f"FR{qn} rubric points {rows}", sum(int(b) for a, b in rows) == pts and len(set(a for a, b in rows)) == len(rows))
print("\nBAD:", bad if bad else "none")
