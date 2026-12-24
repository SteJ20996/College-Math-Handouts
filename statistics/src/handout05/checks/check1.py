"""Pass-1 script check: recompute the handout's numbers from scratch and compare with the printed values."""
import sys, os, itertools
from fractions import Fraction as F
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), ".."))
import data5 as D
from scipy.stats import binom

bad = []
def chk(name, got, want, tol=5e-5):
    ok = abs(float(got) - float(want)) <= tol
    print(("OK  " if ok else "BAD ") + f"{name}: {got} vs {want}")
    if not ok: bad.append(name)

# simulations from the digit table
_, made, c21 = D.ex21(); chk("Ex2.1 all four (line 101)", c21, 1)
_, k22, c22 = D.ex22(); chk("Ex2.2 >=2 type A count", c22, 15)
_, h, c = D.cp22(); chk("CP2.2 >=3 heads", c, 3)
_, sizes, n3, _ = D.m8(); chk("M8 families of 3", n3, 3)
chk("sim Ex2.1", D.sim_ex21()[1], 223, 0); chk("sim Ex2.2", D.sim_ex22()[1], 684, 0)
chk("sim CP2.3", D.sim_cp23()[1], 8, 0); chk("sim CP2.4", D.sim_cp24()[1], 13, 0)
# exact versions of simulated quantities (for the comparisons the text makes)
chk("exact 0.7^4", 0.7**4, 0.2401); chk("exact P(>=2 of 5, p=.42) near sim 0.684", 1 - binom.cdf(1, 5, 0.42), 0.684, 0.02)
chk("exact 0.8^8", 0.8**8, 0.1678, 5e-5)

dice = list(itertools.product(range(1, 7), repeat=2))
P = lambda ev: F(sum(1 for o in dice if ev(o)), 36)
chk("Ex3.2a sum7", P(lambda o: sum(o) == 7), 1/6); chk("Ex3.2b sum>=10", P(lambda o: sum(o) >= 10), 1/6)
chk("Ex3.2c doubles", P(lambda o: o[0] == o[1]), 1/6)
chk("3.4a sum8", P(lambda o: sum(o) == 8), 0.1389); chk("3.4b sum<=4", P(lambda o: sum(o) <= 4), 1/6)
chk("6.2a doubles|sum8", F(1, 5), P(lambda o: o[0] == o[1] and sum(o) == 8) / P(lambda o: sum(o) == 8))
chk("M7 sum7|at least one 4", P(lambda o: sum(o) == 7 and 4 in o) / P(lambda o: 4 in o), 0.1818)
chk("M12a 7 or 11", P(lambda o: sum(o) in (7, 11)), 0.2222)
chk("M12b", 1 - F(7, 9) ** 3, 0.5295)
coins = list(itertools.product("HT", repeat=3))
chk("Ex3.1b exactly 2 heads", F(sum(c.count("H") == 2 for c in coins), 8), 0.375)
chk("9.3a at least one head", 1 - F(1, 8), 0.875)
n = next(n for n in range(1, 50) if F(5, 6) ** n < F(1, 10)); chk("9.3b rolls", n, 13, 0)
chk("9.1", 1 - F(5, 6) ** 4, 0.5177)
# rules
chk("Ex4.1 A or B", 0.40 + 0.11, 0.51)
chk("Ex5.1 dog or cat", 0.38 + 0.25 - 0.10, 0.53); chk("Ex5.1 neither", 1 - 0.53, 0.47)
chk("Ex6.2a cat|dog", 0.10 / 0.38, 0.2632, 5e-4); chk("Ex6.2b dog|cat", 0.10 / 0.25, 0.40)
chk("5.2c", F(180 + 105 - 75, 300), 0.70); chk("5.4 heart or face", F(13 + 12 - 3, 52), 0.4231)
chk("5.5 both", F(160 + 220 - 340, 400), 0.10); chk("5.5 exactly one", F(120 + 180, 400), 0.75)
chk("6.1", F(90, 120), 0.75); chk("6.1b", F(105, 180), 0.5833); chk("6.1c", F(90, 195), 0.4615)
chk("6.3", 0.15 / 0.5, 0.3); chk("6.3b", 0.15 / 0.4, 0.375)
chk("6.5a", F(220, 300), 0.7333); chk("6.5b", F(220, 400), 0.55); chk("6.5c", F(80, 1600), 0.05)
chk("7.2b", F(4, 10) * F(3, 9), 0.1333); chk("7.2c", F(4, 10) * F(3, 9) + F(6, 10) * F(5, 9), 0.4667)
chk("7.3b", 0.3 * 0.4 + 0.7 * 0.1, 0.19); chk("7.3 sum", 0.12 + 0.18 + 0.07 + 0.63, 1)
chk("7.4b", 0.55 * 0.2 + 0.45 * 0.4, 0.29)
chk("7.5a", F(13, 52) * F(12, 51) * F(11, 50), 0.0129); chk("7.5b", F(39, 52) * F(38, 51) * F(37, 50), 0.4135)
chk("Ex8.1a", F(18, 80), 0.225); chk("Ex8.1b", F(20, 100), F(12, 60))
chk("8.2b", 0.3 + 0.6 - 0.18, 0.72); chk("8.3", F(85, 250), 0.34)
chk("8.5a", 0.45 ** 3, 0.0911); chk("8.5b", 0.55 * 0.55 * 0.45, 0.1361)
chk("Ex9.2 P(+)", 0.0095 + 0.0396, 0.0491); chk("Ex9.2 P(D|+)", 0.0095 / 0.0491, 0.1935)
chk("9.4", 0.30 / 0.40, 0.75); chk("9.5c", 0.18 / 0.22, 0.8182); chk("9.5d", 0.02 / 0.78, 0.0256)
chk("M4", 0.3 + 0.4 - 0.12, 0.58); chk("M6b", F(5, 30), 0.1667); chk("M6c", F(5, 18), 0.2778)
chk("M10d", F(460, 800) * F(459, 799), 0.3303)
chk("M11a", 0.6 * 0.03 + 0.4 * 0.05, 0.038); chk("M11b", 0.020 / 0.038, 0.5263)
chk("M11c", 1 - 0.962 ** 4, 0.1436)
print("\nBAD:", bad if bad else "none")
