"""Self-check pass 3 (Dec 18): re-solve every numeric answer from inputs typed
from the PDF problem text, then look for each printed value in the PDF text."""
import os, re, subprocess, sys
import numpy as np
from scipy import stats

PDF = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Statistics_Handout_10_Chi_Square_and_Inference_for_Slope.pdf")
txt = subprocess.run(["pdftotext", "-layout", PDF, "-"], capture_output=True, text=True).stdout
flat = re.sub(r"\s+", " ", txt).replace("\u2212", "-")
miss = []

def has(label, s):
    ok = s.replace("\u2212", "-") in flat
    print(("ok  " if ok else "MISS"), label, s)
    if not ok:
        miss.append((label, s))

def f(x, d):
    return f"{x:.{d}f}"

def gof(obs, p):
    obs = np.array(obs, float); e = obs.sum() * np.array(p, float)
    c = (obs - e) ** 2 / e
    return e, c, c.sum(), stats.chi2.sf(c.sum(), len(obs) - 1)

def twoway(t):
    t = np.array(t, float); e = np.outer(t.sum(1), t.sum(0)) / t.sum()
    c = (t - e) ** 2 / e
    df = (t.shape[0] - 1) * (t.shape[1] - 1)
    return e, c, c.sum(), df, stats.chi2.sf(c.sum(), df)

# Part 1-3 goodness of fit
e, c, x, p = gof([42, 48, 35, 38, 37], [.25, .2, .2, .15, .2])
has("Ex1.2 chi2", f(x, 2)); has("Ex2.1 unrounded", f(x, 4)); has("Ex2.1 P rounded", f(stats.chi2.sf(5.86, 4), 4)); has("Ex2.1 P", f(p, 4))
has("Ex2.2 P", f(stats.chi2.sf(14.2, 5), 4)); has("Ex2.2 crit", f(stats.chi2.ppf(.95, 3), 3))
e, c, x, p = gof([38, 88, 74], [.25, .5, .25]); has("Ex3.1 chi2", f(x, 2)); has("Ex3.1 P", f(p, 5))
for v in c: has("Ex3.1 comp", f(v, 2))
has("1.1", "red 45, green 30, yellow 15")
has("1.2", "= 1 + 0.5 + 0 = 1.5")
e, c, x, p = gof([12, 16, 20, 11, 14, 17], [1 / 6] * 6); has("1.4 chi2", f(x, 2)); [has("1.4 comp", f(v, 3)) for v in c]
has("1.5b", "= 2 + 1.2 + 0.8 = 4.0"); has("1.5c", "= 4 + 2.4 + 1.6 = 8.0")
for x, d in [(7.2, 2), (3.1, 4), (19.8, 8), (30.5, 10)]:
    has(f"2.2 df{d}", f(stats.chi2.sf(x, d), 4))
for a, d, s in [(.05, 1, "3.84 (calculator 3.841)"), (.01, 4, "13.28 (13.277)"), (.10, 6, "10.64 (10.645)")]:
    has("2.3", s); assert f(stats.chi2.ppf(1 - a, d), 3) in s
has("2.4", f(stats.chi2.sf(4.5, 5), 4))
has("2.5 df2", f(stats.chi2.sf(9, 2), 4)); has("2.5 df8", f(stats.chi2.sf(9, 8), 4))
for n, s in [(80, "40, 24, 12, 4"), (100, "50, 30, 15, 5"), (60, "30, 18, 9, 3")]:
    assert ", ".join(f"{n*q:g}" for q in [.5, .3, .15, .05]) == s; has("3.2", s)
e, c, x, p = gof([16, 25, 18, 22, 14, 25], [1 / 6] * 6); has("3.3 chi2", f(x, 2)); has("3.3 P", f(p, 3)); [has("3.3 comp", f(v, 2)) for v in c]
e, c, x, p = gof([38, 27, 30, 35, 50], [.2] * 5); has("3.4 chi2", f(x, 2)); has("3.4 P", f(p, 4)); [has("3.4 comp", f(v, 3)) for v in c]
e, c, x, p = gof([14, 6, 20], [.25, .25, .5]); has("3.5 chi2", f(x, 1)); has("3.5 P", f(p, 4))
e, c, x, p = gof([140, 60, 200], [.25, .25, .5]); has("3.5c chi2", f(x, 1)); print("    3.5c P", p)
# Part 4
has("4.1", f(120 * 75 / 400, 1))
pet = [[18, 22, 20], [32, 18, 10]]; e, c, x, df, p = twoway(pet)
has("4.4 chi2", f(x, 2)); [has("4.4 comp", f(v, 3)) for v in c.ravel()]; print("    4.3 expected", e.ravel())
t45 = [[24, 26, 10], [6, 24, 10]]; e, c, x, df, p = twoway(t45); has("4.5 chi2", f(x, 2)); [has("4.5 comp", f(v, 3)) for v in c.ravel()]
seat = [[24, 30, 16], [14, 32, 34]]; e, c, x, df, p = twoway(seat); has("Ex4.1 chi2", f(x, 3)); [has("Ex4.1 exp", f(v, 2)) for v in e.ravel()]
# Part 5
quit = [[34, 38, 28], [26, 35, 39], [15, 40, 45]]; e, c, x, df, p = twoway(quit)
has("Ex5.1 chi2", f(x, 2)); has("Ex5.1 P", f(p, 4)); [has("Ex5.1 comp", f(v, 3)) for v in c.ravel()]
bike = [[45, 30], [105, 120]]; e, c, x, df, p = twoway(bike); has("Ex5.2 P", f(p, 4)); has("Ex5.2 chi2", f(x, 2))
z = (.3 - .2) / np.sqrt(.25 * .75 * (2 / 150)); has("Ex5.2 z", f(z, 2))
e, c, x, df, p = twoway([[12, 6, 2], [8, 9, 3]]); print("    5.2 expected", e.ravel())
lunch = [[52, 28, 20], [38, 34, 28], [30, 38, 32]]; e, c, x, df, p = twoway(lunch)
has("5.3 chi2", f(x, 2)); has("5.3 P", f(p, 4)); [has("5.3 comp", f(v, 3)) for v in c.ravel()]
ads = [[40, 60], [25, 75], [15, 85]]; e, c, x, df, p = twoway(ads)
has("5.4 chi2", f(x, 2)); has("5.4 P", f(p, 4)); [has("5.4 comp", f(v, 3)) for v in c.ravel()]
news5 = [[58, 142], [82, 118]]; e, c, x, df, p = twoway(news5)
has("5.5 chi2", f(x, 2)); has("5.5 P", f(p, 4)); has("5.5 half", f(p / 2, 4)); [has("5.5 comp", f(v, 3)) for v in c.ravel()]
z = (.29 - .41) / np.sqrt(.35 * .65 * (2 / 200)); has("5.5 z", f(z, 2)); assert abs(z * z - x) < 1e-9
# Part 6
news = [[70, 50, 20], [55, 75, 30], [25, 80, 45]]; e, c, x, df, p = twoway(news)
has("Ex6.1 chi2", f(x, 2)); [has("Ex6.1 comp", f(v, 3)) for v in c.ravel()]; [has("Ex6.1 exp", f(v, 2)) for v in e.ravel()]; print("    Ex6.1 P", p)
mov = [[45, 35, 20], [30, 40, 30]]; e, c, x, df, p = twoway(mov); has("6.3 chi2", f(x, 2)); has("6.3 P", f(p, 4))
scr = [[28, 42, 30], [22, 28, 50]]; e, c, x, df, p = twoway(scr); has("6.4 chi2", f(x, 2)); has("6.4 P", f(p, 4))
dog = [[60, 40], [65, 85]]; e, c, x, df, p = twoway(dog)
has("6.5 exp", f(e[1, 0], 2)); has("6.5 contr", f(c[1, 0], 3)); has("6.5 chi2", f(x, 3)); has("6.5 P", f(p, 4)); has("6.5 z", f(np.sqrt(x), 2))
# Parts 7-9 slope, from output
def tstar(C, df): return stats.t.ppf((1 + C) / 2, df)
def ci(b, se, C, df):
    m = tstar(C, df) * se; return b - m, b + m, m
has("7.4 t", f(-6.8029 / 0.37906, 2))
has("7.3", f(4.2 / (3.5 * np.sqrt(26)), 4))
lo, hi, m = ci(-6.8029, .37906, .95, 10); has("Ex8.1", f(lo, 3)); has("Ex8.1", f(hi, 3))
lo, hi, m = ci(1.85, .42, .90, 28); has("Ex8.2 t*", f(tstar(.9, 28), 3)); print("    Ex8.2", lo, hi)
for n, C, s in [(15, .95, "2.160"), (25, .99, "2.807"), (40, .90, "1.686")]:
    assert f(tstar(C, n - 2), 3) == s; has("8.1", s)
has("8.1c table", f(tstar(.9, 30), 3))
for C, d in [(.90, 3), (.99, 3)]:
    lo, hi, m = ci(-6.8029, .37906, C, 10); has(f"8.3 {C}", f(lo, 3)); has(f"8.3 {C}", f(hi, 3))
for ts in (1.812, 2.228, 3.169): has("8.3 width (table t*)", f(2 * ts * .37906, 3))
has("8.3b me (table t*)", f(3.169 * .37906, 4)); has("Ex8.1 me (table t*)", f(2.228 * .37906, 4))
lo, hi, m = ci(.78844, .028383, .95, 8); has("8.4", f(lo, 3)); has("8.4", f(hi, 3)); has("8.4 m", f(m, 5))
has("8.5 b", f((.12 + .58) / 2, 2)); has("8.5 me", f((.58 - .12) / 2, 2)); has("8.5 se", f(.23 / tstar(.95, 18), 4))
t = .21913 / .081938; has("Ex9.1 t", f(t, 2)); has("Ex9.1 P", f(stats.t.sf(t, 11), 3))
t = 1.1786 / .84325; has("Ex9.2 t", f(t, 2)); has("Ex9.2 P", f(2 * stats.t.sf(t, 18), 3))
has("9.1 t", f(-.48 / .2, 2)); has("9.1 P", f(stats.t.cdf(-2.4, 20), 4))
t = -.055253 / .0089806; has("9.3 t", f(t, 2)); print("    9.3 one-sided P", stats.t.cdf(t, 16))
lo, hi, m = ci(-.055253, .0089806, .95, 16); has("9.3b", f(lo, 4)); has("9.3b", f(hi, 4)); has("9.3b m", f(m, 6))
# Mixed
has("M2", f(100 * 60 / 250, 0)); has("M4", f(tstar(.95, 16), 3))
e, c, x, p = gof([60, 72, 50, 18], [.4, .3, .2, .1]); has("M7 chi2", f(x, 2)); has("M7 P", f(p, 4)); [has("M7 comp", f(v, 3)) for v in c]
fmt = [[46, 34, 20], [30, 40, 30], [24, 46, 30]]; e, c, x, df, p = twoway(fmt)
has("M8 chi2", f(x, 2)); has("M8 P", f(p, 4)); [has("M8 comp", f(v, 3)) for v in c.ravel()]
job = [[24, 66], [33, 72], [46, 55], [60, 44]]; e, c, x, df, p = twoway(job)
has("M9 chi2", f(x, 2)); [has("M9 comp", f(v, 3)) for v in c.ravel()]; print("    M9 exp", e.ravel(), "P", p)
lo, hi, m = ci(3.4061, .16729, .95, 14); has("M10", f(lo, 3)); has("M10", f(hi, 3))
lo, hi, m = ci(3.4061, .16729, .99, 14); has("M10 99", f(lo, 3)); has("M10 99", f(hi, 3)); has("M10 t*99", f(tstar(.99, 14), 3))
xg = np.array([4, 6, 7, 9, 10, 12, 13, 15.]); yh = np.array([21, 24, 23, 28, 27, 31, 30, 34.])
r = stats.linregress(xg, yh); res = yh - (r.intercept + r.slope * xg); s = np.sqrt((res ** 2).sum() / 6)
has("M11 a", f(r.intercept, 3)); has("M11 b", f(r.slope, 4)); has("M11 s", f(s, 4)); has("M11 se", f(r.stderr, 5)); has("M11 r2", f(100 * r.rvalue ** 2, 1))
[has("M11 res", f(v, 2)) for v in res]
t = r.slope / r.stderr; has("M11 t", f(t, 2)); print("    M11 one-sided P", stats.t.sf(t, 6))
lo, hi, m = ci(1.1429, .11294, .95, 6); has("M11 ci", f(lo, 3)); has("M11 ci", f(hi, 3))
bank = [[18, 22, 7, 3], [27, 18, 8, 5]]; e, c, x, df, p = twoway(bank); print("    M12 4-col expected", e.round(2).ravel())
bank2 = [[18, 22, 10], [27, 18, 13]]; e, c, x, df, p = twoway(bank2)
has("M12 chi2", f(x, 2)); has("M12 P", f(p, 3)); [has("M12 exp", f(v, 2)) for v in e.ravel()]
# tables
for d, a, v in [(4, .25, "5.39"), (3, .05, "7.81"), (2, .0005, "15.20"), (100, .0005, "153.17")]:
    assert f(stats.chi2.isf(a, d), 2) == v
for d, a, v in [(14, .025, "2.145"), (1000, .0005, "3.300"), (11, .01, "2.718")]:
    assert f(stats.t.isf(a, d), 3) == v
print("\nMISS count:", len(miss))
