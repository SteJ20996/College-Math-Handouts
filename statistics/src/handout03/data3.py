"""All data sets for Statistics Handout 3 (shared by figures.py and the answer checks)."""
import numpy as np

# Part 1 two-way table: school level x transport
TRANSPORT = {"Middle school": [60, 90, 50], "High school": [45, 105, 150]}
TRANSPORT_COLS = ["Walk or bike", "Bus", "Car"]
# CP 1.1/1.2 news format
NEWS = {"Under 40": [96, 24], "40 and over": [66, 54]}
# CP 1.3 breakfast percents by school (Yes, Sometimes, No)
BREAKFAST = {"School A": [50, 30, 20], "School B": [52, 28, 20], "School C": [30, 30, 40]}
# CP 1.4 drinks
DRINKS = {"Hot": [40, 100, 60], "Cold": [20, 50, 30]}

# Part 2 arm span vs height (cm), 12 students
ARM = [152, 156, 160, 162, 165, 167, 170, 173, 175, 178, 181, 186]
HT = [155, 157, 159, 165, 163, 170, 169, 175, 174, 180, 179, 188]
# CP 2.2 / 4.4 temperature (F) vs hot drinks sold
TEMP = [40, 45, 50, 55, 60, 65, 70, 75]
HOTSOLD = [95, 85, 86, 72, 70, 58, 55, 46]

# Part 3 study hours vs test score (hand computation)
STUDY_X = [1, 2, 4, 6, 7]
STUDY_Y = [60, 68, 72, 84, 86]
# CP 3.2 hand computation
CP32_X = [1, 2, 3, 4, 5]
CP32_Y = [3, 5, 4, 8, 10]
# CP 3.5 outlier effect
CP35_X = [1, 2, 3, 4, 5, 6]
CP35_Y = [2, 3, 5, 4, 6, 7]
CP35_NEW = (12, 2)

# Part 4/5 used cars: age (years) vs price (thousands of dollars)
AGE = [1, 1, 2, 3, 3, 4, 5, 6, 7, 8, 9, 10]
PRICE = [24.8, 23.0, 23.2, 22.6, 20.8, 19.0, 19.6, 17.3, 14.3, 15.0, 12.5, 12.3]

# Part 6 fat (g) vs calories in 12 sandwiches
FAT = [9, 12, 14, 17, 19, 22, 24, 27, 30, 33, 36, 40]
CAL = [280, 280, 325, 370, 365, 380, 435, 480, 475, 525, 535, 610]
# CP 6.2 screen time (hours/day) vs sleep (hours), 20 students (data not printed; output only)
SCREEN = [6.0, 8.2, 7.2, 2.8, 3.4, 8.0, 1.0, 7.6, 7.4, 4.7, 3.4, 3.2, 3.0, 4.6, 5.0, 5.4, 9.0, 7.3, 6.0, 8.9]
SLEEP = [5.6, 5.5, 5.4, 8.1, 7.8, 5.6, 7.3, 5.6, 6.0, 7.2, 6.8, 7.5, 7.3, 6.7, 7.6, 6.4, 5.3, 6.5, 6.3, 5.3]

# Part 7 influence (Example 7.1)
INF_X = [2, 3, 4, 5, 6, 7, 8, 9]
INF_Y = [5, 7, 6, 9, 8, 11, 10, 12]
INF_PTS = {"A": (5.5, 17), "B": (18, 19.5), "C": (18, 6)}
# CP 7.1
CP71_X = [3, 4, 5, 6, 7, 8, 9, 10, 11]
CP71_Y = [45, 41, 40, 38, 37, 33, 33, 29, 28]
CP71_PTS = {"A": (7, 47), "B": (22, 6), "C": (22, 35)}
# CP 7.3 shots taken vs points
BB_X = [4, 6, 7, 9, 10, 12, 13, 15]
BB_Y = [5, 8, 8, 12, 11, 15, 16, 18]
BB_NEW = (30, 12)

# Part 8 bacteria (thousands) vs hours
BAC_T = [0, 1, 2, 3, 4, 5, 6, 7]
BAC = [2.1, 3.6, 4.8, 8.9, 12.5, 22.0, 31.0, 56.5]
# fish length (cm) vs weight (g)
FISH_L = [10, 15, 20, 25, 30, 35, 40]
FISH_W = [11, 44, 90, 200, 305, 540, 745]
# CP 8.3 app users (thousands) by month
APP_M = [1, 2, 3, 4, 5, 6, 7, 8]
APP_U = [3.0, 4.6, 5.9, 9.2, 12.5, 19.4, 26.1, 40.3]
# Mixed M11 distance (miles) vs commute time (min)
DIST = [1.2, 2.5, 3.0, 4.1, 5.0, 5.6, 6.8, 7.5, 8.9, 10.0]
CTIME = [6, 10, 13, 14, 17, 22, 21, 26, 28, 33]


def linreg(x, y):
    x = np.asarray(x, float); y = np.asarray(y, float)
    n = len(x)
    r = np.corrcoef(x, y)[0, 1]
    sx, sy = x.std(ddof=1), y.std(ddof=1)
    b = r * sy / sx
    a = y.mean() - b * x.mean()
    res = y - (a + b * x)
    s = np.sqrt((res ** 2).sum() / (n - 2))
    return dict(n=n, xbar=x.mean(), ybar=y.mean(), sx=sx, sy=sy, r=r, r2=r * r, a=a, b=b, s=s, res=res)
