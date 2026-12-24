"""Self-check: re-solve the handout's numbers with scipy (independent of stat10) and look for them in the PDF text."""
import os, re, sys, subprocess
import numpy as np
from scipy import stats
sys.path.insert(0, ".")
import data10 as D
PDF = os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "Statistics_Handout_10_Chi_Square_and_Inference_for_Slope.pdf")
T = subprocess.run(["pdftotext", PDF, "-"], capture_output=True, text=True).stdout
T = re.sub(r"\s+", " ", T).replace("\u2212", "-")
bad = 0
def chk(label, *strs):
    global bad
    miss = [s for s in strs if s not in T]
    if miss:
        bad += 1
    print(("OK  " if not miss else "MISS"), label, "|", ", ".join(strs), ("  missing: " + str(miss)) if miss else "")
def gof(o, p):
    o = np.array(o, float); e = o.sum() * np.array(p); x = ((o - e) ** 2 / e).sum()
    return x, stats.chi2.sf(x, len(o) - 1), e
def tw(m):
    x, p, df, e = stats.chi2_contingency(np.array(m), correction=False); return x, p, df, e
def reg(x, y):
    r = stats.linregress(x, y); n = len(x)
    return r, n - 2
f2 = lambda v: f"{v:.2f}"; f3 = lambda v: f"{v:.3f}"; f4 = lambda v: f"{v:.4f}"

x, p, e = gof(D.CHEW_O, D.CHEW_P); chk("Chew GOF", f2(x))
x, p, e = gof(D.FLOWER_O, D.FLOWER_P); chk("Flower GOF", f2(x))
x, p, e = gof(D.DIE_O, [1/6]*6); chk("3.3 die", "5.5", f"{p:.3f}")
x, p, e = gof(D.TRAFFIC_O, [0.2]*5); chk("3.4 traffic", f2(x), f4(p))
x, p, e = gof(D.M7_O, D.M7_P); chk("M7", f2(x), f4(p))
for name, m in [("Quit", D.QUIT), ("Seat", D.SEAT), ("Bike", D.BIKE), ("News", D.NEWS), ("4.4", D.CP44),
                ("5.3", D.CP53), ("5.4", D.CP54), ("6.3", D.CP63), ("6.4", D.CP64), ("M8", D.M8), ("M9", D.M9)]:
    x, p, df, e = tw(m); print(f"     {name}: chi2={x:.3f} df={df} p={p:.5f} minE={e.min():.2f}")
chk("Seat", "8.55", "8.547"); chk("4.4", "7.65", "0.0218"); chk("5.3", "10.52", "0.0325"); chk("5.4", "16.19")
chk("6.3", "5.33", "0.0695"); chk("6.4", "8.52", "0.0141"); chk("M8", "12.06", "0.0169"); chk("M9", "24.50")
x, p, df, e = tw(D.M9); chk("M9 expected", *[f2(v) for v in e.flatten()])
m = np.array(D.M12); _, _, _, e = tw(m); chk("M12 small expected", f2(e.min()))
mc = np.c_[m[:, :2], m[:, 2] + m[:, 3]]; x, p, df, e = tw(mc); chk("M12 combined", f2(x), f"{p:.3f}")
x, p, df, e = tw(D.BIKE); z = np.sqrt(x); print(f"     bike z^2 check: chi2={x:.4f}")
# critical values / tails
chk("2.3 crit", f2(stats.chi2.isf(.05, 1)), f2(stats.chi2.isf(.01, 6)), f2(stats.chi2.isf(.10, 7)))
# regression
for name, X, Y in [("car", D.CAR_W, D.CAR_MPG), ("app", D.APP_MIN, D.APP_SCORE), ("water", D.SHOE_X, D.SHOE_Y),
                   ("tv", D.TV_X, D.TV_Y), ("cricket", D.CRICKET_T, D.CRICKET_C), ("m10", D.M10_X, D.M10_Y),
                   ("m11", D.M11_X, D.M11_Y)]:
    r, df = reg(X, Y); t = r.slope / r.stderr
    print(f"     {name}: b={r.slope:.5g} a={r.intercept:.5g} SE={r.stderr:.5g} t={t:.3f} df={df} P2={2*stats.t.sf(abs(t), df):.6f} r2={r.rvalue**2:.4f}")
r, df = reg(D.CAR_W, D.CAR_MPG)
for c, lo, hi in [(0.95, "-7.647", "-5.958"), (0.90, "-7.490", "-6.116"), (0.99, "-8.004", "-5.602")]:
    ts = stats.t.isf((1-c)/2, df); print(f"     car {c}: {r.slope-ts*r.stderr:.3f}, {r.slope+ts*r.stderr:.3f}"); chk(f"car CI {c}", lo, hi)
r, df = reg(D.APP_MIN, D.APP_SCORE); t = r.slope/r.stderr; chk("Ex 9.1", "2.67", f"{stats.t.sf(t, df):.3f}")
r, df = reg(D.SHOE_X, D.SHOE_Y); t = r.slope/r.stderr; chk("Ex 9.2", "1.40", f"{2*stats.t.sf(t, df):.3f}")
r, df = reg(D.TV_X, D.TV_Y); t = r.slope/r.stderr; ts = stats.t.isf(.025, df)
chk("9.3 TV", "-6.15", f"{r.slope-ts*r.stderr:.4f}", f"{r.slope+ts*r.stderr:.4f}")
r, df = reg(D.CRICKET_T, D.CRICKET_C); ts = stats.t.isf(.025, df); chk("8.4 cricket", f3(r.slope-ts*r.stderr), f3(r.slope+ts*r.stderr))
r, df = reg(D.M10_X, D.M10_Y)
for c in (0.95, 0.99):
    ts = stats.t.isf((1-c)/2, df); chk(f"M10 {c}", f3(r.slope-ts*r.stderr), f3(r.slope+ts*r.stderr))
r, df = reg(D.M11_X, D.M11_Y); t = r.slope/r.stderr; ts = stats.t.isf(.025, df)
chk("M11", f3(r.intercept), f4(r.slope), f2(t), f3(r.slope-ts*r.stderr), f3(r.slope+ts*r.stderr))
print("     M11 one-sided P", stats.t.sf(t, df))
# summary-number problems
ts = stats.t.isf(.05, 28); chk("Ex 8.2", f3(ts), f3(1.85-ts*.42), f3(1.85+ts*.42))
chk("8.1 t*", f3(stats.t.isf(.025, 13)), f3(stats.t.isf(.005, 23)), f3(stats.t.isf(.05, 38)), "1.697")
chk("CP7 SE", "0.2353", "25")
t = -2.40; print("     9.1 one-sided P df?", [round(stats.t.cdf(t, d), 4) for d in range(10, 40)])
chk("M6", "0.026"); print("     M4 t* df?", [(d, round(stats.t.isf(.025, d), 3)) for d in (14, 15, 16, 17, 18)])
print("BAD", bad)
