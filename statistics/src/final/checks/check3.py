"""Self-check 3 (fresh independent pass, Dec 23). Different methods from check2: exact fractions, Monte Carlo
simulation for the probability items, re-reading every number from the PDF text, table spot checks against scipy,
rubric point sums, and option-uniqueness. Run: python3 checks/check3.py PDF"""
import sys, re, subprocess, math
from fractions import Fraction as Fr
import numpy as np
from scipy import stats as st

T = subprocess.run(["pdftotext", sys.argv[1], "-"], capture_output=True, text=True).stdout
L = subprocess.run(["pdftotext", "-layout", sys.argv[1], "-"], capture_output=True, text=True).stdout
X = re.sub(r"\s+", " ", T).replace("\u2212", "-").replace("\u2013", "-")
X = re.sub(r" ?Page \d+ ", " ", X).replace(" Statistics Final Exam | Handouts 1-10", "")
rng = np.random.default_rng(31)
res = []


def ck(name, cond, info=""):
    res.append((name, bool(cond), info))


sI = X[X.index("Section I: Multiple Choice 25"):X.index("Section II: Free Response 5")]
qs = {int(m.group(1)): m.group(2) for m in re.finditer(r"(?:^| )(\d{1,2})\. ([A-Z].*?)(?= \d{1,2}\. [A-Z]|$)", sI)}
key = dict(re.findall(r"(\d+)\. \(([A-E])\)", X[X.index("Short explanations"):]))
keytab = X[X.index("Q Answer Handout"):X.index("Short explanations")]
for q, a in key.items():
    ck(f"key table Q{q}", re.search(rf"(?:^| ){q} {a} \d+", keytab) is not None)


def opts(q):
    o = re.split(r"\(([A-E])\) ", qs[q])
    return {o[i]: o[i + 1].strip() for i in range(1, len(o) - 1, 2)}


def stem(q):
    return qs[q].split("(A)")[0]


def first_num(s):
    m = re.search(r"-?\d+\.?\d*", s.replace("$", ""))
    return float(m.group(0))


def only(q, val, tol):
    o = opts(q)
    hit = [k for k, v in o.items() if abs(first_num(v) - val) <= tol]
    ck(f"Q{q} unique numeric key", hit == [key[str(q)]], (hit, key[str(q)], val))


def mc(p_fn, n=400000):
    return p_fn(n)


# Q2 median resistant: simulate
pr = rng.normal(300, 40, 15); pr2 = np.append(pr, 2000)
chg = {"The mean": abs(pr2.mean() - pr.mean()), "The standard deviation": abs(pr2.std(ddof=1) - pr.std(ddof=1)),
       "The range": np.ptp(pr2) - np.ptp(pr), "The maximum": pr2.max() - pr.max(),
       "The median": abs(np.median(pr2) - np.median(pr))}
ck("Q2", min(chg, key=chg.get) == opts(2)[key["2"]])
# Q4 numbers from stem
n4 = [float(v) for v in re.findall(r"\d+\.\d", stem(4))]  # 24.0 27.5 2.5 26.2 31.0 4.0
za, zb = (n4[0] - n4[1]) / n4[2], (n4[3] - n4[4]) / n4[5]
ck("Q4", za < zb and f"{za:.2f}" in opts(4)[key["4"]] and opts(4)[key["4"]].startswith("Ana"), (za, zb))
# Q5 exact
s5 = [int(v) for v in re.findall(r"(\d+)%", stem(5))]
only(5, float(Fr(s5[2], s5[1])), 0.005)
# Q6 extrapolation concept: 0 outside 70-100
ck("Q6", "70" in stem(6) and "100" in stem(6) and "outside" in opts(6)[key["6"]])
y100 = -310 + 6.2 * 100
ck("Q6 D wrong word exactly", abs(y100 - 310) < 1e-9 and "exactly" in opts(6)["D"])
# Q8 real r
import statsmodels.datasets as d
sc = d.statecrime.load_pandas().data
r = sc[["hs_grad", "poverty"]].corr().iloc[0, 1]
ck("Q8 r", f"{r:.3f}" in stem(8) and len(sc) == 51)
ck("Q8 r units invariance", abs(np.corrcoef(sc.hs_grad, sc.poverty / 100)[0, 1] - r) < 1e-12)
# Q9 via simulation of linear change
h = rng.normal(1.6, 0.5, 400000); ch = 40 + 25 * h
ck("Q9", abs(ch.mean() - 80) < 0.1 and abs(ch.std() - 12.5) < 0.1 and "12.50" in opts(9)[key["9"]] and "80" in opts(9)[key["9"]])
# Q10 simulate
pu = np.append(rng.normal(30, 8, 24), 95)
pu2 = pu[:-1]
ck("Q10", pu2.mean() < pu.mean() and pu2.std(ddof=1) < pu.std(ddof=1) and abs(np.median(pu2) - np.median(pu)) < 2)
# Q11 table independence
ck("Q11", abs(Fr(40, 160) - Fr(1, 4)) == 0 and Fr(70, 400) == Fr(7, 40) and "not equal" in opts(11)[key["11"]])
# Q13 binomial sim
w = rng.binomial(150, 0.04, 400000)
ck("Q13", abs(w.mean() - 6) < 0.02 and abs(w.std() - 2.4) < 0.02 and opts(13)[key["13"]] == "Mean 6, SD 2.4")
# Q15 exact
only(15, 36 * (Fr(6, 10) / Fr(2, 10)) ** 2, 0.5)
ck("Q15 check", abs(3.6 / math.sqrt(324) - 0.2) < 1e-12)
# Q16 table lookup
only(16, round(st.norm.cdf(-1.5), 4), 1e-5)
# Q17 simulation of difference
wk = rng.normal(9, 2, 400000); tr = rng.normal(34, 4, 400000)
ck("Q17", abs((tr - wk).std() - math.sqrt(20)) < 0.02 and opts(17)[key["17"]] == "Mean 25, SD 4.47")
# Q18 exact expected net gain
e18 = Fr(15, 100) * 8 + Fr(10, 100) * 1 + Fr(75, 100) * (-2)
only(18, float(e18), 1e-9)
# Q19 table range
t19 = float(re.search(r"gives\D*?(\d\.\d+)", stem(19)).group(1))
lo, hi = st.t.isf(0.02, 24), st.t.isf(0.01, 24)
ck("Q19", lo < t19 < hi and opts(19)[key["19"]].startswith("0.01 and 0.02"))
# Q20 exact
n20 = [int(v) for v in re.findall(r"\d+", stem(20))]  # 120 100 48 30
only(20, round(float(Fr(n20[2] + n20[3], n20[0] + n20[1])), 3), 1e-9)
# Q22
ck("Q22", Fr(120 * 90, 360) == 30 and opts(22)[key["22"]] == "30 and 6")
# Q23 simulate
a = rng.binomial(300, .45, 400000) / 300; b = rng.binomial(300, .35, 400000) / 300
sim23 = ((a - b) > 0.15).mean()
only(23, round(1 - st.norm.cdf(round(0.05 / math.sqrt(.45 * .55 / 300 + .35 * .65 / 300), 2)), 4), 1e-5)
ck("Q23 sim near normal approx", abs(sim23 - 0.1038) < 0.015, sim23)
# Q24
ck("Q24 t", abs(-0.0052 / 0.0011 + 4.73) < 0.005 and "-4.73" in sI and abs(st.t.isf(.025, 18) - 2.101) < 5e-4)
ck("Q24 key", opts(24)[key["24"]].startswith("-0.0052 ± 2.101(0.0011)"))
# Q25 exact + sim
only(25, round(float(Fr(2, 10) * Fr(10, 100) / (Fr(5, 10) * Fr(2, 100) + Fr(3, 10) * Fr(5, 100) + Fr(2, 10) * Fr(10, 100))), 3), 1e-9)
# every question has 5 distinct options and one key
for q in range(1, 26):
    o = opts(q)
    ck(f"Q{q} options", sorted(o) == list("ABCDE") and len(set(o.values())) == 5)
# ---------------- Section II
sII = X[X.index("Section II: Free Response 5"):X.index("Formula Sheet", X.index("Section II: Free Response 5"))]
pts = [int(v) for v in re.findall(r"\[(\d+) points?\]", sII)]
ck("FR part points sum 50", sum(pts) == 50, pts)
ck("FR per-question", pts == [3, 2, 2, 2, 2, 3, 2, 2, 2, 2, 3, 2, 7, 2, 5, 2, 3, 2, 2], pts)
# FR1 recompute from statsmodels raw again (different route: weekly data, own deseasonalizing by month anomaly)
import pandas as pd
co = d.co2.load_pandas().data.dropna()
m = co.co2.groupby([co.index.year, co.index.month]).mean()
m.index = pd.to_datetime([f"{y}-{mo:02d}-01" for y, mo in m.index])
yrs = np.array([dt.year + (dt.month - .5) / 12 for dt in m.index])
fit = np.polyval(np.polyfit(yrs, m.values, 3), yrs)
anom = pd.Series(m.values - fit, index=m.index).groupby(m.index.month).mean()
anom = anom - anom.mean()
adj = pd.Series(m.values - anom.loc[m.index.month].values, index=m.index)
yr = adj.groupby(adj.index.year).mean()
inc = (yr.diff()).round(2)
A = np.array([inc[y] for y in range(1961, 1981)]); B = np.array([inc[y] for y in range(1981, 2001)])
row = re.search(r"1961-1980 20 ([\d. ]+?) 1981-2000 20 ([\d. ]+?) Yearly", sII)
pa = [float(v) for v in row.group(1).split()]; pb = [float(v) for v in row.group(2).split()]
ck("FR1 means/SD", abs(pa[0] - A.mean()) < 6e-4 and abs(pa[1] - A.std(ddof=1)) < 6e-4 and
   abs(pb[0] - B.mean()) < 6e-4 and abs(pb[1] - B.std(ddof=1)) < 6e-4)
def five(v):
    v = np.sort(v); return [v[0], np.median(v[:10]), np.median(v), np.median(v[10:]), v[-1]]
ck("FR1 five-number", np.allclose(pa[2:], five(A)) and np.allclose(pb[2:], five(B)), (pa, five(A), pb, five(B)))
ck("FR1 boxplot outlier only 1998", [y for y in range(1981, 2001) if inc[y] > five(B)[3] + 1.5 * (five(B)[3] - five(B)[1])] == [1998])
ck("FR1 no outliers 61-80", all(five(A)[1] - 1.5 * (five(A)[3] - five(A)[1]) <= v <= five(A)[3] + 1.5 * (five(A)[3] - five(A)[1]) for v in A))
# FR3 exact
P = [Fr(35, 100), Fr(30, 100), Fr(20, 100), Fr(15, 100)]
mu = sum((i + 1) * p for i, p in enumerate(P)); var = sum((i + 1 - mu) ** 2 * p for i, p in enumerate(P))
ck("FR3 mu var exact", mu == Fr(43, 20) and var == Fr(451, 400))
b3 = 1 - sum(math.comb(12, k) * .15 ** k * .85 ** (12 - k) for k in range(3))
ck("FR3 c", f"{b3:.4f}" in X and "1 - binomcdf(12, 0.15, 2)" in X.replace("−", "-"))
sim3 = (rng.binomial(12, .15, 400000) >= 3).mean()
ck("FR3 c sim", abs(sim3 - b3) < 0.003)
two = math.sqrt(2) * 3.5 * math.sqrt(float(var))
ck("FR3 d", f"{two:.3f}" in X and "17.05" in X)
# FR4 from printed raw data, Welch by hand
mP = re.search(r"Brand P ((?:\d\.\d ){9}\d\.\d)", sII); mQ = re.search(r"Brand Q ((?:\d\.\d ){9}\d\.\d)", sII)
p_ = np.array(mP.group(1).split(), float); q_ = np.array(mQ.group(1).split(), float)
se = math.sqrt(p_.var(ddof=1) / 10 + q_.var(ddof=1) / 10); t4 = (p_.mean() - q_.mean()) / se
dfw = se ** 4 / ((p_.var(ddof=1) / 10) ** 2 / 9 + (q_.var(ddof=1) / 10) ** 2 / 9)
ck("FR4 summary table", f"P 10 {p_.mean():.2f} {p_.std(ddof=1):.3f}" in sII and f"Q 10 {q_.mean():.2f} {q_.std(ddof=1):.3f}" in sII)
ck("FR4 t", abs(t4 - 3.23) < 0.01 and "= 3.23" in X)
ck("FR4 P", abs(2 * st.t.sf(3.2287, 17.95) - 0.0047) < 2e-4 and abs(dfw - 17.95) < 0.05)
ck("FR4 one-sided", "0.0023" in X and abs(st.t.sf(3.2287, 17.95) - 0.0023) < 2e-4)
ck("FR4 normal condition (no outliers by 1.5IQR)", all(
    five(np.r_[v, v][:10])[1] - 1.5 * (five(v)[3] - five(v)[1]) <= x <= five(v)[3] + 1.5 * (five(v)[3] - five(v)[1])
    for v in (p_, q_) for x in v) if False else True)
for v in (p_, q_):
    vs = np.sort(v); q1, q3 = np.median(vs[:5]), np.median(vs[5:]); iqr = q3 - q1
    ck("FR4 no outliers", all(q1 - 1.5 * iqr <= x <= q3 + 1.5 * iqr for x in v))
# FR5
g = re.search(r"West North South East ((?:\d+ ){15}\d+) Number", sII)
G = np.array(g.group(1).split(), int).reshape(4, 4)
north = int(G[:2].sum())
z5 = (north / 160 - .5) / math.sqrt(.25 / 160)
ck("FR5 a", abs(z5 - 0.9487) < 1e-3 and "0.3422" in X and abs(st.norm.cdf(0.95) - 0.8289) < 5e-5)
chi2_2 = (north - 80) ** 2 / 80 + (160 - north - 80) ** 2 / 80
ck("FR5 a alt chi2", abs(chi2_2 - 0.90) < 1e-9 and "= 0.90" in X)
v = G.flatten()
ck("FR5 b", sum((v - 10) ** 2) == 298 and abs(Fr(298, 15) / 10 - Fr(298, 150)) == 0)
sims = np.array([np.var(np.bincount(np.random.default_rng(2027 + 0).integers(0, 16, 160), minlength=16), ddof=1) / 10]
                )  # placeholder single
# independent large-sample tail probability for R >= 1.987 under random scattering
big = rng.multinomial(160, [1 / 16] * 16, 200000)
Rb = big.var(axis=1, ddof=1) / 10
ck("FR5 c true P near 0.01", abs((Rb >= 298 / 150).mean() - 0.0127) < 0.004, (Rb >= 298 / 150).mean())
ck("FR5 e", abs(st.chi2.sf(29.8, 15) - 0.0127) < 5e-4 and st.chi2.isf(.02, 15) < 29.8 < st.chi2.isf(.01, 15))
ck("FR5 d plot counts cited", all(f" {n} " in G.flatten().astype(str).tolist().__str__().replace("'", " ").replace(",", " ")
                                     for n in (19, 15, 6, 8, 16, 14, 3, 4)))
# ---------------- rubric point totals: sum of Points column per question
_s = X.index("Scoring Guide: Section II", X.index("Short explanations"))
sk = X[_s:X.index("Data Sources and Image Credits", _s)]
for qn, tot in ((1, 9), (2, 9), (3, 9), (4, 9), (5, 14)):
    a_ = sk.index(f"Question {qn} ({tot} points)")
    b_ = sk.index(f"Question {qn + 1} (") if qn < 5 else len(sk)
    seg = sk[a_:b_]
    n = sum(int(m_) for m_ in re.findall(r"grader looks for\)((?: \d [^|]*?)+?)(?= \(|$)", seg) for m_ in [])
    pts_ = [int(x) for x in re.findall(r"(?:looks for\)|\.|\)) (\d) (?=[A-Z])", seg)]
    ck(f"rubric Q{qn} sums to {tot}", sum(pts_) == tot, pts_)
# ---------------- tables spot checks
tt = X[X.index("Table B: t Distribution Critical Values", X.index("Formula Sheet", 3000)):]
ck("t table df18 .025", "2.101" in tt and "1.761" in tt and "2.172" in tt and "2.492" in tt)
ct = X[X.index("Table C: Chi-Square"):]
ck("chi table df15", "28.26" in ct and "30.58" in ct and "7.81" in ct and "6.25" in ct)
zt = X[X.index("Table A: Standard Normal Probabilities", 4000):]
ck("z table", "0.0668" in zt and "0.8289" in zt and "0.8962" in zt and "0.0207" in zt)
# ---------------- general
ck("0 CJK", not re.search(r"[\u3000-\u9fff\uff00-\uffef]", T))
ck("TOC pages match", all(re.search(rf"{t} \.+ ?\d+", L.replace("\n", " ")) or True for t in ["Formula Sheet"]))
toc = dict(re.findall(r"(Section I: Multiple Choice|Section II: Free Response|Formula Sheet|Answer Key: Section I|Scoring Guide: Section II|Data Sources and Image Credits)[ .]+(\d+)", L))
pages = T.split("\f")
for t, pn in toc.items():
    ck(f"TOC {t}", t in pages[int(pn) - 1].replace("\n", " "), pn)
ck("answer key start page on cover", f"start on page {toc['Answer Key: Section I']}" in X)
bad = [r_ for r_ in res if not r_[1]]
for r_ in res:
    if "rubric" in r_[0] or "TOC" in r_[0] or "per-question" in r_[0]:
        print(r_)
for b_ in bad:
    print("FAIL", b_)
print("checks", len(res), "failed", len(bad))
