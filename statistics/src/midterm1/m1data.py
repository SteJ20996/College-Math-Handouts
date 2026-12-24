"""All numbers used in Midterm 1, with the computed answers (used by the PDF and by the checks)."""
import numpy as np
from scipy import stats
from scipy.stats import norm

# MC 3 histogram: text messages sent in one day by 76 students (bins of width 20 starting at 0)
HIST_COUNTS = [20, 24, 12, 8, 5, 4, 2, 1]

# MC 10 two-way table: 400 museum visitors (age group x membership)
MUSEUM = {"Under 30": (24, 96), "30 to 59": (70, 110), "60 and over": (46, 54)}

# FR 1 delivery times (minutes)
STORE_A = [22, 25, 26, 28, 29, 30, 31, 31, 33, 34, 35, 37, 38, 41, 58]
STORE_B = [18, 21, 23, 24, 25, 26, 26, 27, 28, 29, 30, 30, 32, 34, 36]


def fivenum(d):
    d = sorted(d)
    n = len(d)

    def med(v):
        m = len(v)
        return v[m // 2] if m % 2 else (v[m // 2 - 1] + v[m // 2]) / 2
    lower = d[:n // 2]
    upper = d[(n + 1) // 2:]
    return d[0], med(lower), med(d), med(upper), d[-1]


A5 = fivenum(STORE_A)
B5 = fivenum(STORE_B)
A_MEAN, A_SD = np.mean(STORE_A), np.std(STORE_A, ddof=1)
B_MEAN, B_SD = np.mean(STORE_B), np.std(STORE_B, ddof=1)
A_NO58 = [v for v in STORE_A if v != 58]

# FR 2 bags of dried mango, N(206, 3.2) grams, label 200 g
MU, SIG = 206, 3.2

# FR 4 orders: device -> (returned, not returned)
ORDERS = {"Phone": (81, 459), "Computer": (48, 432), "Tablet": (27, 153)}

# FR 5: U.S. census counts, 1790-1860, and 1870
POP = [3929214, 5308483, 7239881, 9638453, 12866020, 17069453, 23191876, 31443321]
POP1870 = 38558371
X = np.arange(8)
Y = np.array(POP) / 1e6
LIN = stats.linregress(X, Y)
LIN_RES = Y - (LIN.intercept + LIN.slope * X)
LIN_S = np.sqrt((LIN_RES ** 2).sum() / 6)
LY = np.log10(np.array(POP, dtype=float))
LOG = stats.linregress(X, LY)
LOG_RES = LY - (LOG.intercept + LOG.slope * X)
LOG_S = np.sqrt((LOG_RES ** 2).sum() / 6)
# rounded coefficients printed in the output
A_LOG, B_LOG = 6.5973, 0.12818
A_LIN, B_LIN = 0.722, 3.747


def se_slope(x, y, fit):
    res = y - (fit.intercept + fit.slope * x)
    s = np.sqrt((res ** 2).sum() / (len(x) - 2))
    return s / np.sqrt(((x - x.mean()) ** 2).sum()), s


if __name__ == "__main__":
    print("A5", A5, "mean", A_MEAN, "sd", A_SD, "B5", B5, B_MEAN, B_SD)
    print("A no58 mean", np.mean(A_NO58), "median", np.median(A_NO58))
    print("lin", LIN.intercept, LIN.slope, LIN.rvalue ** 2, LIN_S)
    print("log", LOG.intercept, LOG.slope, LOG.rvalue ** 2, LOG_S)
    print(se_slope(X, Y, LIN), se_slope(X, LY, LOG))
