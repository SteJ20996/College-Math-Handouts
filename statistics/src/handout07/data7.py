"""Simulated data for Statistics Handout 7 (fixed seeds, so the figures and the text agree)."""
import numpy as np

# Example 2.2: 200 simulated samples of n = 50 candies, p = 0.30 orange
_r = np.random.default_rng(2226)
SIM22 = _r.binomial(50, 0.30, 200) / 50

# Example 3.2: 200 simulated samples each of n = 25 and n = 100, p = 0.40
_r = np.random.default_rng(3207)
SIM32_25 = _r.binomial(25, 0.40, 200) / 25
SIM32_100 = _r.binomial(100, 0.40, 200) / 100

# Figure: three distributions (homework minutes, right-skewed population of 2,000 students)
_r = np.random.default_rng(1207)
POP3 = np.round(_r.gamma(2.0, 15.0, 2000))
SAMP3 = _r.choice(POP3, 20, replace=False)
MEANS3 = np.array([_r.choice(POP3, 20, replace=False).mean() for _ in range(500)])

# Central limit theorem: population exponential with mean 4
_r = np.random.default_rng(7207)
CLT = {n: _r.exponential(4.0, (3000, n)).mean(axis=1) for n in (2, 5, 10, 30)}

# Checkpoint 3.1: lengths (minutes) of 1,500 help line calls, mean 9; 1,000 samples of 10 calls.
# Two estimates of the mean: the sample mean, and (shortest + longest)/2
_r = np.random.default_rng(3210)
CALLS = np.round(_r.gamma(1.6, 5.0, 1500) + 1)
_s = np.array([_r.choice(CALLS, 10, replace=False) for _ in range(1000)])
EST_MEAN = _s.mean(axis=1)
EST_SHORT = (_s.min(axis=1) + _s.max(axis=1)) / 2

if __name__ == "__main__":
    print("SIM22 >=0.44:", int((SIM22 >= 0.44 - 1e-9).sum()), "mean", SIM22.mean().round(4), "sd", SIM22.std(ddof=1).round(4),
          "min", SIM22.min(), "max", SIM22.max(), "<=0.20:", int((SIM22 <= 0.20 + 1e-9).sum()))
    for nm, a in (("n25", SIM32_25), ("n100", SIM32_100)):
        print(nm, "mean", a.mean().round(4), "sd", a.std(ddof=1).round(4), "min", a.min(), "max", a.max())
    print("POP3 mean", POP3.mean().round(2), "sd", POP3.std().round(2), "samp mean", SAMP3.mean().round(2),
          "means mean", MEANS3.mean().round(2), "means sd", MEANS3.std(ddof=1).round(2), "pop/sqrt20", (POP3.std()/20**0.5).round(2))
    print("CALLS mean", CALLS.mean().round(3), "median", np.median(CALLS), "max", CALLS.max(),
          "mean longest", _s.max(axis=1).mean().round(2), "mean shortest", _s.min(axis=1).mean().round(2))
    for nm, a in (("sample mean", EST_MEAN), ("shortcut", EST_SHORT)):
        print(nm, "mean", a.mean().round(2), "sd", a.std(ddof=1).round(2), "min", a.min(), "max", a.max())
    for n, a in CLT.items():
        print("CLT", n, a.mean().round(3), a.std(ddof=1).round(3), 4 / n**0.5)
