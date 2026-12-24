"""Self-check 1: re-solve answers independently and look for them in the PDF text."""
import os, re, sys, numpy as np, pymupdf
from math import comb, sqrt
from scipy import stats as st
PDF = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Statistics_Midterm_2_Handouts_6-10.pdf")
doc = pymupdf.open(PDF)
pages = [p.get_text() for p in doc]
T = "\n".join(pages)
flat = re.sub(r"\s+", " ", T)
bad = []
def has(v, where=flat, label=""):
    ok = v in where
    print(("OK  " if ok else "MISS"), label, v)
    if not ok: bad.append((label, v))
# 0 CJK
cjk = [c for c in T if '\u3000' <= c <= '\u9fff' or '\uff00' <= c <= '\uffef']
print("CJK chars:", len(cjk)); assert not cjk
# ---- MC answers from the question text
sec1 = flat[flat.index("Section I: Multiple Choice"):flat.index("Section II: Free Response")]
def opts(n):
    a = sec1.index(f"{n}. "); b = sec1.index(f"{n+1}. ", a) if n < 20 else sec1.index("End of Section I")
    q = sec1[a:b]
    parts = re.split(r"\(([A-E])\)", q)
    return q, {parts[i]: parts[i+1].strip() for i in range(1, len(parts) - 1, 2)}
key = dict(re.findall(r"(?:^|\s)(\d{1,2}) ([A-E]) (?:6|7|8|9|10) ", flat[flat.index("Section I: Multiple Choice (2 points each)"):]))
print("key parsed:", key)
exp = {}
p3 = 1 - (0.35 + 0.25 + 0.20 + 0.05); exp[1] = f"{0.20 + p3 + 0.05:.2f}"
exp[2] = "a statistic"; exp[3] = "standard deviation"; exp[4] = str((3-1)*(4-1))
exp[5] = "We are 90% confident that the interval from 0.269 to 0.331 captures"
# check the CI itself
ph = 180/600; me = st.norm.ppf(.95)*sqrt(ph*(1-ph)/600); print("CI5", round(ph-me,3), round(ph+me,3))
assert (round(ph-me,3), round(ph+me,3)) == (0.269, 0.331)
exp[6] = f"{12/sqrt(36):.0f} grams"; exp[7] = "Plant 40 seeds"; exp[8] = "Each of 18 volunteers"
exp[9] = "starts the program, but really only 5%"; exp[10] = "not convincing evidence"
o = np.array([52, 41, 60, 47]); chi = ((o-50)**2/50).sum(); exp[11] = f"= {chi:.2f}, df = 3"
exp[12] = f"deviation about {6/sqrt(50):.2f}"; exp[13] = f"mean {1.8*20+32:.0f} °F, SD {1.8*4:.1f} °F"
n14 = int(np.ceil((st.norm.ppf(.975)/0.03)**2*0.16)); assert n14 == int(np.ceil((1.96/0.03)**2*0.16)); exp[14] = str(n14)
exp[15] = f"{st.t.ppf(.99, 19):.3f}"; exp[16] = "typically differ from the slope of the population line"
z17 = round(0.05/sqrt(.3*.7/200), 2); exp[17] = f"{1-st.norm.cdf(z17):.4f}"
exp[18] = f"{1-0.65**4:.4f}"
pw = {}
for n in (150, 600):
    for a in (.01, .10):
        c = .5 + st.norm.isf(a)*sqrt(.25/n); pw[(n, a)] = st.norm.sf((c-.56)/sqrt(.56*.44/n))
best = max(pw, key=pw.get); print("power", {k: round(v, 3) for k, v in pw.items()}); exp[19] = f"sample of {best[0]} residents and α = {best[1]:.2f}"
exp[20] = f"= {2.1**2:.2f}, P-value = {2*st.norm.sf(2.1):.4f}"
letters = []
for n in range(1, 21):
    q, op = opts(n)
    k = key[str(n)]; letters.append(k)
    ok = exp[n] in op.get(k, "")
    others = [l for l, t in op.items() if l != k and exp[n] in t]
    print(("OK  " if ok and not others else "MISS"), f"MC{n} key {k}:", op.get(k, "")[:70], "| others:", others)
    if not ok or others: bad.append((f"MC{n}", exp[n]))
print("letter counts", {l: letters.count(l) for l in "ABCDE"})
# ---- FRQ
sdT = sqrt(16+36); z1 = round(15/sdT, 2); p1 = 1-st.norm.cdf(z1)
has(f"{sdT:.3f}", label="Q1a SD"); has(f"{p1:.4f}", label="Q1b")
P2 = 1-(1-0.0188)**20-20*0.0188*(1-0.0188)**19; has(f"{P2:.4f}", label="Q1c")
pc = st.norm.sf(95, 80, sdT); P2c = 1-st.binom.cdf(1, 20, pc); has(f"{P2c:.4f}", label="Q1c calc")
sdD = sqrt(104); zD = round(10/sdD, 2); has(f"{sdD:.3f}", label="Q1d sd"); has(f"{2*(1-st.norm.cdf(zD)):.4f}", label="Q1d")
has(f"{2*st.norm.sf(10/sdD):.4f}", label="Q1d calc")
# Q2 from text counts
m = re.search(r"randomly assigns (\d+) of them.*?other (\d+) to get no product.*?After four weeks, (\d+) of the seedlings in group A and (\d+)", flat)
nA, nN, xA, xN = map(int, m.groups()); pc2 = (xA+xN)/(nA+nN); se = sqrt(pc2*(1-pc2)*(1/nA+1/nN)); z2 = (xA/nA-xN/nN)/se
has(f"{z2:.2f}", label="Q2 z"); has(f"{1-st.norm.cdf(round(z2,2)):.4f}", label="Q2 P table"); has(f"{st.norm.sf(z2):.4f}", label="Q2 P calc")
has(f"{nA*pc2:.1f}", label="Q2 LC"); has(f"{nA*(1-pc2):.1f}", label="Q2 LC2")
# Q3 from the table text
q3 = flat[flat.index("Site 1 2 3"):]
lowv = list(map(float, re.search(r"Low-cost ((?:[\d.]+ ){12})", q3).group(1).split()))
refv = list(map(float, re.search(r"Reference ((?:[\d.]+ ?){12})", q3).group(1).split()))
d = np.array(lowv)-np.array(refv); mbar, s = d.mean(), d.std(ddof=1); ts = st.t.ppf(.975, len(d)-1)
lo, hi = mbar-ts*s/sqrt(len(d)), mbar+ts*s/sqrt(len(d))
for v, l in [(f"{mbar:.4f}", "Q3 mean"), (f"{s:.4f}", "Q3 s"), (f"{ts:.3f}", "Q3 t*"), (f"({lo:.3f}, {hi:.3f})", "Q3 CI"),
             (f"{ts*s/sqrt(len(d)):.4f}", "Q3 ME")]: has(v, label=l)
print("Q3: 0 in CI?", lo < 0 < hi, "0.5 in CI?", lo < 0.5 < hi)
# Q4 from observed table
q4 = flat[flat.index("Car Public transit Bike or walk Works from home Total"):]
rows = [list(map(int, re.search(name + r" (\d+) (\d+) (\d+) (\d+) \d+", q4).groups())) for name in ["18 to 34", "35 to 54", "55 and older"]]
o = np.array(rows, float); E = np.outer(o.sum(1), o.sum(0))/o.sum(); comp = (o-E)**2/E; chi = comp.sum()
has(f"{E[2,1]:.2f}", label="Q4 E"); has(f"{comp[2,1]:.3f}", label="Q4 comp"); has(f"{chi:.2f}", label="Q4 chi2")
has(f"{st.chi2.sf(chi, 6):.4f}", label="Q4 P"); print("Q4 min expected", E.min().round(2), "largest comp", comp.max().round(3), np.unravel_index(comp.argmax(), comp.shape))
for i in range(3):
    for j in range(4):
        if (i, j) != (2, 1):
            if f"{E[i,j]:.2f}" not in flat or f"{comp[i,j]:.3f}" not in flat: bad.append(("Q4 cell", i, j))
has(f"{comp.sum()-comp[2,1]:.3f}", label="Q4 sum of 11")
print("Q4 chi2 table df6", [round(st.chi2.isf(p, 6), 2) for p in (.0025, .001)])
# Q5
sys.path.insert(0, os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import data as D
x, y = np.array(D.Q5_X, float), np.array(D.Q5_Y, float)
res = st.linregress(x, y); seb = res.stderr; t5 = res.slope/seb
has(f"{res.slope:.5f}", label="Q5 b"); has(f"{seb:.6f}", label="Q5 SE"); has(f"{t5:.2f}", label="Q5 t"); has(f"{res.intercept:.4f}", label="Q5 a")
print("Q5 one-sided P", st.t.sf(t5, 14)); ts = st.t.ppf(.975, 14)
has(f"({res.slope-ts*seb:.3f}, {res.slope+ts*seb:.3f})", label="Q5 CI")
sims = D.sim_slopes(); print("sims >= b:", (sims >= res.slope).sum(), "in ambiguous zone", ((sims >= .225) & (sims < .245)).sum())
print("Q5 r2", round(res.rvalue**2*100, 1))
print("\nPROBLEMS:", bad)
