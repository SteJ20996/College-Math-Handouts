"""Exact computations for Handout 10 (used by the checks, not by the text)."""
import numpy as np
from scipy import stats

def gof(obs, p):
    obs = np.array(obs, float); n = obs.sum(); exp = n * np.array(p)
    comp = (obs - exp) ** 2 / exp
    chi = comp.sum(); df = len(obs) - 1
    return dict(n=n, exp=exp, comp=comp, chi=chi, df=df, p=stats.chi2.sf(chi, df))

def twoway(tab):
    o = np.array(tab, float)
    r = o.sum(1); c = o.sum(0); n = o.sum()
    e = np.outer(r, c) / n
    comp = (o - e) ** 2 / e
    chi = comp.sum(); df = (o.shape[0] - 1) * (o.shape[1] - 1)
    return dict(r=r, c=c, n=n, exp=e, comp=comp, chi=chi, df=df, p=stats.chi2.sf(chi, df))

def reg(x, y):
    x = np.array(x, float); y = np.array(y, float); n = len(x)
    b, a = np.polyfit(x, y, 1)
    res = y - (a + b * x)
    s = np.sqrt((res ** 2).sum() / (n - 2))
    sx = x.std(ddof=1)
    seb = s / (sx * np.sqrt(n - 1))
    sea = s * np.sqrt(1 / n + x.mean() ** 2 / ((x - x.mean()) ** 2).sum())
    r = np.corrcoef(x, y)[0, 1]
    t = b / seb; ta = a / sea
    return dict(n=n, a=a, b=b, s=s, sx=sx, seb=seb, sea=sea, r=r, r2=r * r, t=t, ta=ta,
                p=2 * stats.t.sf(abs(t), n - 2), pa=2 * stats.t.sf(abs(ta), n - 2), res=res,
                df=n - 2, r2adj=1 - (1 - r * r) * (n - 1) / (n - 2), xbar=x.mean(), ybar=y.mean())


def g5(v):
    """5 significant digits, software style."""
    from math import log10, floor
    if v == 0:
        return "0"
    d = 5 - int(floor(log10(abs(v)))) - 1
    d = max(d, 0)
    return f"{v:.{d}f}"


def regout_rows(x, y, xname):
    r = reg(x, y)
    pfmt = lambda p: "0.000" if p < 0.0005 else f"{p:.3f}"
    rows = [("Constant", g5(r["a"]), g5(r["sea"]), f"{r['ta']:.2f}", pfmt(r["pa"])),
            (xname, g5(r["b"]), g5(r["seb"]), f"{r['t']:.2f}", pfmt(r["p"]))]
    return rows, g5(r["s"]), f"{100 * r['r2']:.1f}%", f"{100 * r['r2adj']:.1f}%"
