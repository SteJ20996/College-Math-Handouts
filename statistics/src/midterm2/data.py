"""Data for Statistics Midterm 2 (all invented for this exam)."""
import numpy as np

# Q1 coffee bar (seconds)
S_MU, S_SD = 30, 4      # pulling the espresso shot
M_MU, M_SD = 50, 6      # steaming the milk
LIMIT = 95              # promise: latte ready within 95 s
N_RUSH = 20             # lattes in the rush hour

# Q2 seedling experiment
Q2 = dict(nA=150, xA=128, nN=150, xN=113)

# Q3 river sensor (degrees C): low-cost sensor and reference thermometer at 12 sites
Q3_LOW = [14.6, 16.2, 12.9, 18.4, 15.0, 13.7, 17.3, 19.1, 16.8, 14.2, 15.5, 17.9]
Q3_REF = [14.2, 16.1, 12.3, 18.1, 15.2, 13.2, 17.1, 18.4, 16.8, 13.8, 15.2, 17.8]

# Q4 commute survey: rows = age group, cols = main way to work
Q4_ROWS = ["18 to 34", "35 to 54", "55 and older"]
Q4_COLS = ["Car", "Public transit", "Bike or walk", "Works from home"]
Q4 = [[62, 24, 18, 26],
      [88, 16, 10, 36],
      [86, 8, 6, 20]]

# Q5 libraries: x = weekly open hours, y = weekly visits (hundreds)
Q5_X = [34, 40, 42, 44, 46, 48, 50, 54, 56, 58, 60, 62, 64, 66, 68, 70]
Q5_Y = [15.0, 12.9, 9.1, 17.3, 16.3, 13.5, 13.0, 17.1, 11.3, 13.1, 21.3, 18.8, 22.1, 19.3, 24.5, 16.2]
SIM_SEED = 1124
N_SIM = 200


def sim_slopes():
    from stat10 import reg
    rng = np.random.default_rng(SIM_SEED)
    y = np.array(Q5_Y)
    return np.array([round(reg(Q5_X, rng.permutation(y))["b"], 3) for _ in range(N_SIM)])

# MCQ 11 galaxies in four equal-area regions
GAL = [52, 41, 60, 47]
