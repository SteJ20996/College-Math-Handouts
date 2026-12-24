"""Simulated data for Statistics Handout 8 (fixed seed, so the figure and the text agree)."""
import numpy as np

# Part 1: 50 random samples of n = 100 from a population with p = 0.60; a 95% interval from each
_r = np.random.default_rng(8015)
SIM_PHAT = _r.binomial(100, 0.60, 50) / 100
SIM_SE = np.sqrt(SIM_PHAT * (1 - SIM_PHAT) / 100)
SIM_LO = SIM_PHAT - 1.96 * SIM_SE
SIM_HI = SIM_PHAT + 1.96 * SIM_SE
SIM_CAP = int(((SIM_LO <= 0.60) & (0.60 <= SIM_HI)).sum())
