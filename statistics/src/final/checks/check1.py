"""Self-check 1 (written before the midterm-overlap rewrite; superseded by check2.py, kept for the record).
option and the printed values. Run: python3 checks/check1.py PDF"""
import sys, re, subprocess, math
import numpy as np
from scipy import stats as st

pdf = sys.argv[1]
T = subprocess.run(["pdftotext", pdf, "-"], capture_output=True, text=True).stdout
TT = re.sub(r"\s+", " ", T)
ok = bad = 0


def chk(name, cond, info=""):
    global ok, bad
    if cond:
        ok += 1
    else:
        bad += 1
        print("FAIL", name, info)


def has(s):
    return s in TT


# key letters from the key table text
key_part = TT[TT.index("Answer Key: Section I", TT.index("Data Sources") - 30000 if False else 0):]
KEY = dict(re.findall(r"(\d+)\. \(([A-E])\)", TT[TT.index("Short explanations"):]))
print("keys found", len(KEY))


def opt(q, letter_value_pairs, value, tol=1e-3):
    """value must match the option with the keyed letter and no other option."""
    k = KEY[str(q)]
    hits = [L for L, v in letter_value_pairs if abs(v - value) <= tol]
    chk(f"Q{q}", hits == [k], f"key {k} hits {hits} value {value}")


opt(1, list(zip("ABCDE", [0, 1, 2, 3, 4])), 2)  # group size, minutes
chk("Q2", KEY["2"] == "E")
chk("Q3", KEY["3"] == "B")
opt(4, list(zip("ABCDE", [1.8, 2.0, 2.1, 2.2, 7.7])), round((49.7 - 42) / 3.5, 2))
opt(5, list(zip("ABCDE", [.46, .54, .37, .63, .28])), 1 - (.38 + .25 - .09))
chk("Q6", KEY["6"] == "C"); chk("Q7", KEY["7"] == "B")
import statsmodels.datasets as d
sc = d.statecrime.load_pandas().data
r = np.corrcoef(sc.hs_grad, sc.poverty)[0, 1]
chk("Q8 r printed", has(f"r = {r:.3f}".replace("-", "\u2212")) or has(f"{r:.3f}"), r)
chk("Q8", KEY["8"] == "E" and abs(r * r - 0.55) < 0.01, r * r)
chk("Q9", KEY["9"] == "D" and abs(1.8 * 18 + 32 - 64.4) < 1e-9 and abs(1.8 * 4 - 7.2) < 1e-9)
iqr = 30 - 14
chk("Q10", KEY["10"] == "A" and 61 > 30 + 1.5 * iqr and 6 > 14 - 1.5 * iqr)
opt(11, list(zip("ABCDE", [.10, .175, .40, .571, .25])), 40 / (54 + 66 + 40))
chk("Q11 table", has("126 84 30 240") and has("54 66 40 160") and has("180 150 70 400"))
chk("Q12", KEY["12"] == "B")
chk("Q13", KEY["13"] == "C" and abs(150 * .04 - 6) < 1e-9 and abs(math.sqrt(150 * .04 * .96) - 2.4) < 1e-9)
chk("Q14", KEY["14"] == "A")
chk("Q15", KEY["15"] == "D" and abs(3.6 / math.sqrt(36) - 0.6) < 1e-9)
z = round((16.3 - 17.2) / 0.6, 2)
opt(16, list(zip("ABCDE", [.1587, .0668, .9332, .1336, .0228])), round(st.norm.cdf(z), 4), 1e-4)
chk("Q17", KEY["17"] == "E" and abs(math.sqrt(4 ** 2 + 2 ** 2) - 4.47) < 0.005)
opt(18, list(zip("ABCDE", [.144, .096, .064, .216, .360])), .6 * .6 * .4)
chk("Q19", KEY["19"] == "C"); chk("Q20", KEY["20"] == "D")
opt(21, list(zip("ABCDE", [1.645, 1.761, 1.753, 2.145, 1.345])), round(st.t.ppf(.95, 14), 3))
chk("Q22", KEY["22"] == "A" and 120 * 90 / 360 == 30)
se = math.sqrt(.62 * .38 / 200)
opt(23, list(zip("ABCDE", [.4207, .0418, .2420, .9793, .0207])), round(st.norm.cdf(round((.55 - .62) / se, 2)), 4),
    1e-4)
chk("Q23 large counts", 200 * .62 >= 10 and 200 * .38 >= 10)
chk("Q24", KEY["24"] == "C" and abs(st.t.ppf(.975, 18) - 2.101) < 5e-4 and abs(-0.0052 / 0.0011 + 4.73) < 0.01)
tt = (-0.0052 / 0.0011) ** 2
chk("Q24 R-sq", abs(tt / (tt + 18) - 0.554) < 0.002, tt / (tt + 18))
chk("Q24 const t", abs(31.6 / 1.9 - 16.63) < 0.01)
opt(25, list(zip("ABCDE", [.950, .190, .222, .856, .144])), round(.2 * .95 / (.2 * .95 + .8 * .04), 3))
cnt = {L: list(KEY.values()).count(L) for L in "ABCDE"}
chk("key spread", all(v == 5 for v in cnt.values()), cnt)

# ---- FR1 (independent recomputation from statsmodels raw weekly data)
import pandas as pd
co = d.co2.load_pandas().data.dropna()
mon = co.co2.resample("MS").mean().dropna()
tm = mon.index.year + (mon.index.month - .5) / 12
res = mon.values - np.polyval(np.polyfit(tm, mon.values, 3), tm)
seas = pd.Series(res, index=mon.index).groupby(mon.index.month).mean()
seas -= seas.mean()
ann = (mon - seas.reindex(mon.index.month).values).groupby(mon.index.year).mean()
inc = ann.diff().round(2)
A = np.array([inc[y] for y in range(1961, 1981)]); B = np.array([inc[y] for y in range(1981, 2001)])


def q(v):
    v = np.sort(v); n = len(v)
    return v[0], np.median(v[:n // 2]), np.median(v), np.median(v[(n + 1) // 2:]), v[-1]


qa, qb = q(A), q(B)
chk("FR1 row A", has(f"1961–1980 20 {A.mean():.3f} {A.std(ddof=1):.3f} {qa[0]:g} {qa[1]:g} {qa[2]:g} {qa[3]:g} {qa[4]:g}"),
    (A.mean(), qa))
chk("FR1 row B", has(f"1981–2000 20 {B.mean():.3f} {B.std(ddof=1):.3f} {qb[0]:g} {qb[1]:g} {qb[2]:g} {qb[3]:g} {qb[4]:g}"),
    (B.mean(), qb))
chk("FR1 1998", inc[1998] == 2.91)
fence = qb[3] + 1.5 * (qb[3] - qb[1])
chk("FR1 b", has(f"= {fence:.2f} ppm") and 2.91 > fence and qa[3] + 1.5 * (qa[3] - qa[1]) > max(A))
zb = (2.91 - round(B.mean(), 3)) / round(B.std(ddof=1), 3)
chk("FR1 c", has(f"{zb:.2f} standard deviations"), zb)
chk("FR1 d skew", A.mean() > qa[2] and qa[3] - qa[2] > qa[2] - qa[1])
# ---- FR3
X = np.array([1, 2, 3, 4]); Pp = np.array([.35, .30, .20, .15])
mu = (X * Pp).sum(); sd = math.sqrt(((X - mu) ** 2 * Pp).sum())
chk("FR3 a", has(f"= {mu:.2f} tacos") and has(f"{sd:.3f} tacos"), (mu, sd))
chk("FR3 b", has(f"{3.5 * mu + 1:.3f}") and has(f"{3.5 * sd:.3f}"))
pb = 1 - st.binom.cdf(2, 12, .15)
chk("FR3 c", has(f"{pb:.4f}"), pb)
chk("FR3 d", has(f"{2 * (3.5 * mu + 1):.2f}") and has(f"{math.sqrt(2) * 3.5 * sd:.3f}"))
# ---- FR4 from raw data printed in the PDF
mP = re.search(r"Brand P ((?:\d\.\d ){9}\d\.\d)", TT); mQ = re.search(r"Brand Q ((?:\d\.\d ){9}\d\.\d)", TT)
P_ = np.array(list(map(float, mP.group(1).split()))); Q_ = np.array(list(map(float, mQ.group(1).split())))
chk("FR4 summary", has(f"P 10 {P_.mean():.2f} {P_.std(ddof=1):.3f}") and has(f"Q 10 {Q_.mean():.2f} {Q_.std(ddof=1):.3f}"))
r4 = st.ttest_ind(P_, Q_, equal_var=False)
chk("FR4 t", abs(r4.statistic - 3.23) < 0.01, r4)
chk("FR4 P", abs(r4.pvalue - 0.0047) < 0.0005 and has("P-value = 0.0047"), r4.pvalue)
chk("FR4 df9 range", st.t.ppf(.99, 9) < 3.23 < st.t.ppf(.995, 9))
# ---- FR5
G = np.array([[8, 6, 19, 15], [11, 9, 10, 8], [4, 16, 6, 10], [8, 13, 3, 14]])
chk("FR5 grid sum", G.sum() == 160)
quads = [G[:2, :2].sum(), G[:2, 2:].sum(), G[2:, :2].sum(), G[2:, 2:].sum()]
chk("FR5 quarters printed", has("Plants " + " ".join(map(str, quads)) + " 160"), quads)
gof = st.chisquare(quads)
chk("FR5 a", abs(gof.statistic - 5.75) < 1e-9 and abs(gof.pvalue - 0.1244) < 1e-4, gof)
chk("FR5 a table", st.chi2.isf(.15, 3) < 5.75 < st.chi2.isf(.10, 3))
v = G.flatten(); R = v.var(ddof=1) / v.mean()
chk("FR5 b", abs(R - 1.987) < 0.001 and has("19.87") and has("= 298/15 = 19.87") and has("19.87/10 = 1.99"))
g16 = st.chisquare(v)
chk("FR5 e", abs(g16.statistic - 15 * R) < 1e-9 and abs(g16.statistic - 29.8) < 1e-9 and
    st.chi2.isf(.02, 15) < 29.8 < st.chi2.isf(.01, 15) and has(f"{g16.pvalue:.4f}"), g16)
# simulation independently
rng = np.random.default_rng(2027)
sims = []
for _ in range(200):
    c = np.bincount(rng.integers(0, 16, 160), minlength=16)
    sims.append(round(c.var(ddof=1) / c.mean(), 2))
sims = np.array(sims)
chk("FR5 c sim count", (sims >= 1.99).sum() == 2 and not ((sims >= 1.875) & (sims < 1.975)).any(), sorted(sims)[-5:])
# CJK and placeholders
chk("no CJK", not re.search(r"[\u3000-\u9fff]", T))
chk("no ?? refs", "??" not in T and TT.count(" ? ") == 1)  # one is x-bar drawn as an image
print("ok", ok, "bad", bad)
