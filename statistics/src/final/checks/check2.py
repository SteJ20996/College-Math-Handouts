"""Self-check 2: fresh independent pass. Re-solves every question from numbers parsed out of the PDF text where
possible, checks the keyed letter is the only matching option, and re-checks the scoring guide values.
Run: python3 checks/check2.py PDF"""
import sys, re, subprocess, math
import numpy as np
from scipy import stats as st

T = subprocess.run(["pdftotext", sys.argv[1], "-"], capture_output=True, text=True).stdout
TT = re.sub(r"\s+", " ", T).replace("\u2212", "-").replace("\u2013", "-")
TT = re.sub(r" ?Page \d+ ", " ", TT).replace(" Statistics Final Exam | Handouts 1-10", "")
ok = bad = 0


def chk(n, c, info=""):
    global ok, bad
    ok += bool(c); bad += (not c)
    if not c:
        print("FAIL", n, info)


KEY = dict(re.findall(r"(\d+)\. \(([A-E])\)", TT[TT.index("Short explanations"):]))
sec1 = TT[TT.index("Section I: Multiple Choice 25"):TT.index("Section II: Free Response 5")]
parts = re.split(r" (?=(?:[1-9]|1\d|2[0-5])\. [A-Z])", sec1)
Q = {}
for p in parts:
    m = re.match(r"(\d+)\. (.*)", p)
    if m:
        Q[int(m.group(1))] = m.group(2)
chk("25 questions", sorted(Q) == list(range(1, 26)), sorted(Q))


def options(q):
    t = Q[q]
    o = re.split(r"\(([A-E])\)\s", t)
    return {o[i]: o[i + 1].strip() for i in range(1, len(o) - 1, 2)}


def num(x):
    m = re.search(r"-?\$?-?\d+\.?\d*", x.replace("$", ""))
    return float(m.group(0)) if m else None


def numeric_key(q, val, tol=6e-4):
    o = options(q)
    hits = [L for L, v in o.items() if num(v) is not None and abs(num(v) - val) <= tol]
    chk(f"Q{q} key", hits == [KEY[str(q)]], (q, KEY[str(q)], hits, val, o))


def nums(s):
    return [float(x) for x in re.findall(r"\d+\.?\d*", s)]


# Q4 z-scores from stem
z_a = (24.0 - 27.5) / 2.5; z_b = (26.2 - 31.0) / 4.0
chk("Q4", "24.0 minutes" in Q[4] and abs(z_a + 1.4) < 1e-9 and abs(z_b + 1.2) < 1e-9 and z_a < z_b and KEY["4"] == "D"
    and "-1.40" in options(4)["D"])
numeric_key(5, round(0.09 / 0.25, 2))
numeric_key(13, 6) if False else chk("Q13", "Mean 6, SD 2.4" == options(13)[KEY["13"]] and
                                     abs(math.sqrt(150 * .04 * .96) - 2.4) < 1e-9)
chk("Q9", options(9)[KEY["9"]] in ("Mean $80, SD $12.50", "Mean 80, SD 12.50")
    or ("80" in options(9)[KEY["9"]] and "12.50" in options(9)[KEY["9"]]), options(9))
numeric_key(15, 36 * (0.6 / 0.2) ** 2)
numeric_key(16, round(st.norm.cdf(round((16.3 - 17.2) / .6, 2)), 4), 5e-5)
chk("Q17", options(17)[KEY["17"]] == "Mean 25, SD 4.47" and abs(math.sqrt(20) - 4.472) < 1e-3)
numeric_key(18, 10 * .15 + 3 * .10 - 2, 1e-6)
p19 = st.t.sf(2.30, 24)
chk("Q19", options(19)[KEY["19"]].startswith("0.01 and 0.02") and 0.01 < p19 < 0.02, p19)
chk("Q19 table", st.t.isf(.02, 24) < 2.30 < st.t.isf(.01, 24))
numeric_key(20, round(78 / 220, 3))
chk("Q22", options(22)[KEY["22"]] == "30 and 6")
sd = math.sqrt(.45 * .55 / 300 + .35 * .65 / 300)
numeric_key(23, round(1 - st.norm.cdf(round(.05 / sd, 2)), 4), 5e-5)
chk("Q24", options(24)[KEY["24"]].startswith("-0.0052 ± 2.101(0.0011)") and abs(st.t.isf(.025, 18) - 2.101) < 5e-4)
numeric_key(25, round(.02 / (.01 + .015 + .02), 3))
# conceptual items: keyed option text
concept = {1: "Weight", 2: "median", 3: "cluster", 6: "no practical meaning", 7: "may not be the cause",
           8: "moderately strong", 10: "both get smaller", 11: "not equal", 12: "expectations", 14: "chance of getting",
           21: "outlier"}
for q, w in concept.items():
    chk(f"Q{q} concept", w in options(q)[KEY[str(q)]], options(q)[KEY[str(q)]])
import statsmodels.datasets as d
sc = d.statecrime.load_pandas().data
r = np.corrcoef(sc.hs_grad, sc.poverty)[0, 1]
chk("Q8 r", f"{r:.3f}" in Q[8], r)
chk("Q11 table", "126 84 30 240" in TT and "54 66 40 160" in TT and abs(40 / 160 - .25) < 1e-9 and abs(70 / 400 - .175) < 1e-9)
cnt = {L: list(KEY.values()).count(L) for L in "ABCDE"}
chk("key spread", all(v == 5 for v in cnt.values()), cnt)
# every option list has 5 distinct options
for q in range(1, 26):
    o = options(q)
    chk(f"Q{q} 5 options", sorted(o) == list("ABCDE") and len(set(o.values())) == 5, o)

# ---- Section II re-solve from printed data
_a = TT.index("Section II: Free Response 5")
fr = TT[_a:TT.index("Formula Sheet", _a)]
m = re.search(r"1961-1980 20 ([\d. ]+?) 1981-2000 20 ([\d. ]+?) Yearly", fr)
A = list(map(float, m.group(1).split())); B = list(map(float, m.group(2).split()))
# A, B = mean sd min q1 med q3 max
fence = B[5] + 1.5 * (B[5] - B[3])
chk("FR1 fence", abs(fence - 2.70) < 1e-9 and 2.91 > fence and "= 2.70 ppm" in TT)
chk("FR1 z", abs((2.91 - B[0]) / B[1] - 2.57) < 0.005 and "2.57 standard deviations" in TT)
chk("FR1 skew A", A[0] > A[4] and A[5] - A[4] > A[4] - A[3])
chk("FR1 A no outlier", A[6] < A[5] + 1.5 * (A[5] - A[3]) and A[2] > A[3] - 1.5 * (A[5] - A[3]))
mP = re.search(r"Brand P ((?:\d\.\d ){9}\d\.\d)", fr); mQ = re.search(r"Brand Q ((?:\d\.\d ){9}\d\.\d)", fr)
P_ = np.array(mP.group(1).split(), float); Q_ = np.array(mQ.group(1).split(), float)
tr = st.ttest_ind(P_, Q_, equal_var=False)
chk("FR4 two-sided", abs(tr.pvalue - 0.0047) < 5e-4 and "P-value = 0.0047" in TT, tr)
one = st.ttest_ind(P_, Q_, equal_var=False, alternative="greater").pvalue
chk("FR4 one-sided", f"{one:.4f}" in TT or f"{tr.pvalue / 2:.4f}" in TT, one)
chk("FR4 df9 one-sided range", st.t.isf(.01, 9) < tr.statistic < st.t.isf(.005, 9))
# FR3
x = np.array([1, 2, 3, 4]); p = np.array(nums(re.search(r"Probability ([\d. ]+?) Each taco", fr).group(1)))
chk("FR3 dist sums to 1", abs(p.sum() - 1) < 1e-9, p)
mu = (x * p).sum(); sdx = math.sqrt(((x - mu) ** 2 * p).sum())
chk("FR3 values", f"{mu:.2f} tacos" in TT and f"{sdx:.3f} tacos" in TT and f"{1 - st.binom.cdf(2, 12, .15):.4f}" in TT
    and f"{math.sqrt(2) * 3.5 * sdx:.3f}" in TT)
# FR5 grid from printed text
g = re.search(r"West North South East ((?:\d+ ){15}\d+) Number of milkweed", fr)
G = np.array(g.group(1).split(), int).reshape(4, 4)
chk("FR5 total", G.sum() == 160)
north = G[:2].sum()
chk("FR5 halves table", f"Plants {north} {160 - north} 160" in fr)
z = (north / 160 - .5) / math.sqrt(.25 / 160)
chk("FR5 a", abs(z - 0.95) < 0.005 and "= 0.95" in TT and "0.3422" in TT, z)
v = G.flatten(); R = v.var(ddof=1) / v.mean()
chk("FR5 b", abs(R - 1.987) < 1e-3 and "19.87" in TT and "1.99" in TT)
c16 = ((v - 10) ** 2 / 10).sum()
chk("FR5 e", abs(c16 - 15 * R) < 1e-9 and st.chi2.isf(.02, 15) < c16 < st.chi2.isf(.01, 15))
rng = np.random.default_rng(2027)
sims = np.array([round(np.var(np.bincount(rng.integers(0, 16, 160), minlength=16), ddof=1) / 10, 2)
                 for _ in range(200)])
chk("FR5 c", (sims >= round(R, 2)).sum() == 2)
# scoring guide arithmetic statements
chk("points total", "Q1 (9) + Q2 (9) + Q3 (9) + Q4 (9) + Q5 (14) = 50" in TT)
for qn, tot in ((1, 9), (2, 9), (3, 9), (4, 9), (5, 14)):
    a = TT.index(f"Question {qn} ({tot} points):")
    b = TT.index(f"Question {qn + 1} (") if qn < 5 else TT.index("Data Sources and Image Credits", a)
    pts = sum(int(x) for x in re.findall(r"(?<=[ .)]) (\d) (?=[A-Z])", TT[a:b]) if int(x) <= 3)
    chk(f"rubric points Q{qn}", pts == tot, pts)
chk("0 CJK", not re.search(r"[\u3000-\u9fff\uff00-\uffef]", T))
print("ok", ok, "bad", bad)
