"""Data sets for Statistics Handout 10 (fixed, so the figures, the text and the checks agree)."""

# ---------------- Part 1: fruit chews (claimed color distribution)
CHEW_CATS = ["Red", "Orange", "Yellow", "Green", "Purple"]
CHEW_P = [0.25, 0.20, 0.20, 0.15, 0.20]
CHEW_O = [42, 48, 35, 38, 37]                                   # n = 200

# ---------------- Part 3: flower colors, genetic model 1:2:1
FLOWER_CATS = ["Red", "Pink", "White"]
FLOWER_P = [0.25, 0.50, 0.25]
FLOWER_O = [38, 88, 74]                                         # n = 200

# Example 3.2: blood types
BLOOD_CATS = ["O", "A", "B", "AB"]
BLOOD_P = [0.45, 0.40, 0.11, 0.04]

# Checkpoint 3
DIE_O = [16, 25, 18, 22, 14, 25]                                # 3.3: die rolled 120 times
TRAFFIC_CATS = ["Mon", "Tue", "Wed", "Thu", "Fri"]
TRAFFIC_O = [38, 27, 30, 35, 50]                                # 3.4: help-desk visits by weekday, n = 180

# ---------------- Part 4/5: quitting-smoking experiment (3 treatments x 3 outcomes)
QUIT_ROWS = ["Patch", "Gum", "Counseling only"]
QUIT_COLS = ["Quit", "Cut down", "No change"]
QUIT = [[34, 38, 28], [26, 35, 39], [15, 40, 45]]

# Example 4.1: seat preference by class section (2 x 3)
SEAT_ROWS = ["Morning class", "Afternoon class"]
SEAT_COLS = ["Front", "Middle", "Back"]
SEAT = [[24, 30, 16], [14, 32, 34]]

# Example 5.2: bike to work in two cities (2 x 2)
BIKE = [[45, 105], [30, 120]]

# ---------------- Part 6: age group x main news source (3 x 3)
NEWS_ROWS = ["18\u201334", "35\u201354", "55 and older"]
NEWS_COLS = ["Social media", "Television", "Print or radio"]
NEWS = [[70, 50, 20], [55, 75, 30], [25, 80, 45]]

# Checkpoint 4/5/6 tables
CP44 = [[18, 22, 20], [32, 18, 10]]                              # 4.4: apartment / house x dog, cat, none
CP53 = [[52, 28, 20], [38, 34, 28], [30, 38, 32]]                # 5.3: three schools x cafeteria, home, off campus
CP54 = [[40, 60], [25, 75], [15, 85]]                            # 5.4: three ads x bought / not
CP63 = [[45, 35, 20], [30, 40, 30]]                              # 6.3: under 30 / 30+ x action, comedy, drama
CP64 = [[28, 42, 30], [22, 28, 50]]                              # 6.4: screens 1 h+ / under 1 h x sleep <7, 7-8, >8
# ---------------- Parts 7-8: car weight (1000 lb) and highway mpg, n = 12
CAR_W = [2.4, 2.7, 2.9, 3.1, 3.3, 3.4, 3.6, 3.8, 4.0, 4.3, 4.6, 5.0]
CAR_MPG = [38, 36, 35, 31, 33, 30, 29, 28, 26, 25, 22, 21]

# ---------------- Part 9: practice minutes and quiz score, n = 13
APP_MIN = [10, 15, 20, 25, 30, 35, 40, 45, 50, 55, 60, 70, 80]
APP_SCORE = [60, 72, 64, 58, 74, 70, 68, 77, 66, 80, 71, 84, 73]

# Checkpoint 8.4: air temperature (deg F) and cricket chirps per 15 s, n = 10
CRICKET_T = [58, 61, 64, 66, 69, 72, 75, 78, 81, 84]
CRICKET_C = [19, 21, 24, 24, 27, 30, 31, 35, 36, 40]

# Example 9.2: cups of water per day and concentration score, n = 20 (output only)
SHOE_X = [6, 6.5, 7, 7, 7.5, 8, 8, 8.5, 8.5, 9, 9, 9.5, 9.5, 10, 10, 10.5, 11, 11, 11.5, 12]
SHOE_Y = [71, 64, 80, 66, 73, 69, 77, 62, 75, 81, 68, 72, 79, 66, 84, 70, 76, 83, 69, 78]

# Checkpoint 9.3: hours of TV per week and GPA, n = 18 (output only)
TV_X = [2, 3, 4, 5, 6, 6, 7, 8, 9, 10, 10, 12, 13, 14, 15, 16, 18, 20]
TV_Y = [3.6, 3.8, 3.4, 3.5, 3.7, 3.1, 3.3, 3.5, 3.0, 3.2, 3.4, 2.9, 3.3, 2.8, 3.1, 2.7, 2.9, 2.6]

# ---------------- Mixed practice
M7_CATS = ["Walk", "Bus", "Car", "Bike"]
M7_P = [0.40, 0.30, 0.20, 0.10]
M7_O = [60, 72, 50, 18]                                          # how students get to school, n = 200
M8 = [[46, 34, 20], [30, 40, 30], [24, 46, 30]]                  # in person / online / hybrid x A-B, C-D, not passed
M9 = [[24, 66], [33, 72], [46, 55], [60, 44]]                    # grade 9-12 x part-time job yes / no (one sample of 400)
M10_X = [1.2, 1.8, 2.1, 2.6, 3.0, 3.3, 3.9, 4.2, 4.8, 5.1, 5.7, 6.0, 6.6, 7.1, 7.5, 8.0]   # km from campus
M10_Y = [10, 11, 12, 13, 19, 19, 19, 22, 23, 22, 27, 26, 28, 29, 32, 33]                  # commute minutes
M11_X = [4, 6, 7, 9, 10, 12, 13, 15]                             # fertilizer (g)
M11_Y = [21, 24, 23, 28, 27, 31, 30, 34]                         # plant height (cm)
M12 = [[18, 22, 7, 3], [27, 18, 8, 5]]                           # 2 x 4 with small expected counts (combine last two columns)
