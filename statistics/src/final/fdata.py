"""All numbers used in the Statistics Final Exam, with computed answers (used by the PDF and the checks)."""
import numpy as np
from scipy import stats

# ---------------- real data (statsmodels datasets, public domain)
def co2_increases():
    import statsmodels.datasets as d
    import pandas as pd
    co = d.co2.load_pandas().data.dropna()
    mon = co['co2'].resample('MS').mean().dropna()
    t = mon.index.year + (mon.index.month - 0.5) / 12
    c = np.polyfit(t, mon.values, 3)
    res = mon.values - np.polyval(c, t)
    seas = pd.Series(res, index=mon.index).groupby(mon.index.month).mean()
    seas -= seas.mean()
    adj = mon - seas.reindex(mon.index.month).values
    ann = adj.groupby(adj.index.year).mean()
    inc = ann.diff().round(2)
    return {y: float(inc[y]) for y in range(1961, 2001)}


CO2 = co2_increases()
CO2_A = [CO2[y] for y in range(1961, 1981)]   # 1961-1980
CO2_B = [CO2[y] for y in range(1981, 2001)]   # 1981-2000


def fivenum(d):
    d = sorted(d)
    n = len(d)

    def med(v):
        m = len(v)
        return v[m // 2] if m % 2 else (v[m // 2 - 1] + v[m // 2]) / 2
    return d[0], med(d[:n // 2]), med(d), med(d[(n + 1) // 2:]), d[-1]


def state_data():
    import statsmodels.datasets as d
    sc = d.statecrime.load_pandas().data
    return sc['hs_grad'].values, sc['poverty'].values


HS, POV = state_data()
R_STATE = float(np.corrcoef(HS, POV)[0, 1])

# ---------------- MC numbers
MC = {}
MC['z_ferry'] = (49.7 - 42) / 3.5
MC['addition'] = 1 - (0.38 + 0.25 - 0.09)
MC['temp_F'] = (1.8 * 18 + 32, 1.8 * 4)
MC['fences'] = (14 - 1.5 * 16, 30 + 1.5 * 16)
BIKE = {"Member": (126, 84, 30), "Casual": (54, 66, 40)}   # short, medium, long
MC['bike'] = 40 / 160
MC['bolts'] = (150 * 0.04, np.sqrt(150 * 0.04 * 0.96))
MC['cells'] = (14.2, 3.6 / 6)
MC['z_ana'] = ((24.0 - 27.5) / 2.5, (26.2 - 31.0) / 4.0)
MC['sport_given_music'] = 0.09 / 0.25
MC['tutor'] = (40 + 25 * 1.6, 25 * 0.5)
MC['n_cells'] = 36 * 9
MC['game'] = 10 * 0.15 + 3 * 0.10 - 2
MC['paired_p'] = stats.t.sf(2.30, 24)
MC['pooled'] = 78 / 220
_sdd = np.sqrt(.45 * .55 / 300 + .35 * .65 / 300)
MC['diff_phat'] = 1 - stats.norm.cdf(round(0.05 / _sdd, 2))
MC['late_C'] = 0.2 * 0.10 / (0.5 * 0.02 + 0.3 * 0.05 + 0.2 * 0.10)
MC['coin'] = stats.norm.cdf(round((16.3 - 17.2) / 0.6, 2))
MC['diff_sd'] = np.sqrt(2 ** 2 + 4 ** 2)
MC['geom'] = 0.6 * 0.6 * 0.4
MC['tstar'] = stats.t.ppf(0.95, 14)
MC['chi_exp'] = (120 * 90 / 360, (3 - 1) * (4 - 1))
_sd = np.sqrt(0.62 * 0.38 / 200)
MC['phat_z'] = (0.55 - 0.62) / _sd
MC['phat'] = stats.norm.cdf(round(MC['phat_z'], 2))
MC['slope_ci'] = (-0.0052 - stats.t.ppf(0.975, 18) * 0.0011, -0.0052 + stats.t.ppf(0.975, 18) * 0.0011)
MC['spam'] = 0.20 * 0.95 / (0.20 * 0.95 + 0.80 * 0.04)
MC['r2'] = R_STATE ** 2

# ---------------- FR3 tacos
TX = [1, 2, 3, 4]
TP = [0.35, 0.30, 0.20, 0.15]
T_MU = sum(x * p for x, p in zip(TX, TP))
T_VAR = sum((x - T_MU) ** 2 * p for x, p in zip(TX, TP))
T_SD = np.sqrt(T_VAR)
Y_MU, Y_SD = 3.5 * T_MU + 1, 3.5 * T_SD
BIN = 1 - stats.binom.cdf(2, 12, 0.15)
TWO_MU, TWO_SD = 2 * Y_MU, np.sqrt(2) * Y_SD

# ---------------- FR4 paint drying times (hours)
BAT_P = [7.4, 6.9, 7.8, 7.1, 8.2, 7.6, 6.7, 7.9, 7.3, 7.5]
BAT_Q = [6.8, 7.2, 6.4, 7.0, 6.1, 7.5, 6.6, 6.9, 6.3, 7.1]
P_MEAN, P_SD = np.mean(BAT_P), np.std(BAT_P, ddof=1)
Q_MEAN, Q_SD = np.mean(BAT_Q), np.std(BAT_Q, ddof=1)
# printed (rounded) summary values
PM, PS, QM, QS = round(P_MEAN, 2), round(P_SD, 3), round(Q_MEAN, 2), round(Q_SD, 3)
BAT_SE = np.sqrt(PS ** 2 / 10 + QS ** 2 / 10)
BAT_T = (PM - QM) / BAT_SE
BAT_DF_W = BAT_SE ** 4 / ((PS ** 2 / 10) ** 2 / 9 + (QS ** 2 / 10) ** 2 / 9)
BAT_P2 = 2 * stats.t.sf(BAT_T, BAT_DF_W)
BAT_P2_CONS = 2 * stats.t.sf(BAT_T, 9)

# ---------------- FR2 utility (no numbers beyond design)

# ---------------- FR5 milkweed plots (4 x 4 grid of 10 m x 10 m plots), rows top to bottom
GRID = [[8, 6, 19, 15],
        [11, 9, 10, 8],
        [4, 16, 6, 10],
        [8, 13, 3, 14]]
QUAD = {"Northwest": GRID[0][0] + GRID[0][1] + GRID[1][0] + GRID[1][1],
        "Northeast": GRID[0][2] + GRID[0][3] + GRID[1][2] + GRID[1][3],
        "Southwest": GRID[2][0] + GRID[2][1] + GRID[3][0] + GRID[3][1],
        "Southeast": GRID[2][2] + GRID[2][3] + GRID[3][2] + GRID[3][3]}
NORTH = sum(GRID[0]) + sum(GRID[1])
H_PHAT = NORTH / 160
H_Z = (H_PHAT - 0.5) / np.sqrt(0.25 / 160)
H_P = 2 * stats.norm.sf(H_Z)
Q_CHI = sum((v - 40) ** 2 / 40 for v in QUAD.values())
Q_P = stats.chi2.sf(Q_CHI, 3)
CNTS = [v for r in GRID for v in r]
C_MEAN = np.mean(CNTS)
C_VAR = np.var(CNTS, ddof=1)
R_OBS = C_VAR / C_MEAN
CHI16 = sum((v - 10) ** 2 / 10 for v in CNTS)
P16 = stats.chi2.sf(CHI16, 15)
SIM_SEED = 2027
N_SIM = 200


def sim_R():
    rng = np.random.default_rng(SIM_SEED)
    out = []
    for _ in range(N_SIM):
        c = np.bincount(rng.integers(0, 16, 160), minlength=16)
        out.append(round(np.var(c, ddof=1) / c.mean(), 2))
    return np.array(out)


if __name__ == "__main__":
    print("CO2 A", CO2_A, fivenum(CO2_A), np.mean(CO2_A), np.std(CO2_A, ddof=1))
    print("CO2 B", CO2_B, fivenum(CO2_B), np.mean(CO2_B), np.std(CO2_B, ddof=1))
    print("R state", R_STATE, MC['r2'])
    for k, v in MC.items():
        print(k, v)
    print("taco", T_MU, T_VAR, T_SD, Y_MU, Y_SD, BIN, TWO_MU, TWO_SD)
    print("bat", P_MEAN, P_SD, Q_MEAN, Q_SD, BAT_SE, BAT_T, BAT_DF_W, BAT_P2, BAT_P2_CONS)
    print("half", NORTH, H_PHAT, H_Z, H_P)
    print("grid", C_MEAN, C_VAR, R_OBS, CHI16, P16)
    s = sim_R()
    print("sim >= R", (s >= round(R_OBS, 2)).sum(), s.mean(), s.max(), sorted(s)[-6:])
