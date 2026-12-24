"""Mixed practice, summary, appendix table and answers for Statistics Handout 2."""
from content_a import *
from scipy.stats import norm


# ------------------------------------------------------------------ Mixed practice
def mixed():
    s = [PageBreak(), Marker("mx"), Paragraph("Mixed Practice", h_part),
         P("These problems mix the ideas of the whole handout and go from easier to harder. For each normal "
           "calculation, draw a sketch first. Use the table or a calculator.")]
    probs = [
        ("M1", "In a class of 40 students, 30 students scored lower than Rosa on a test.",
         ["What is Rosa's percentile?", "How many students scored lower than a student at the 20th percentile?"]),
        ("M2", "Mia scored 28 on test A, which has mean 21 and standard deviation 5. Sam scored 1310 on test B, which "
               "has mean 1050 and standard deviation 200. Who did better compared with the other people who took the "
               "same test?"),
        ("M3", "Heights of adult men are N(176, 7) cm and heights of adult women are N(162, 6) cm. A man is 193 cm "
               "tall and a woman is 180 cm tall. Who is more unusually tall for their own group? Explain using "
               "z-scores."),
        ("M4", "At a company, the yearly salaries have mean 52,000 dollars, median 49,000 dollars, standard deviation "
               "8,000 dollars and IQR 10,000 dollars. Every worker gets a 3% raise plus a bonus of 500 dollars, so "
               "the new salary is $y = 1.03x + 500$. Find the new mean, median, standard deviation and IQR."),
        ("M5", "A density curve is a flat line from 0 to 2.",
         ["What is its height?", "What proportion of values are between 0.5 and 1.8?",
          "What proportion of values are greater than 1.5?"]),
        ("M6", "The length of pregnancy for a dog breed is approximately N(63, 2) days. Use the 68–95–99.7 rule. What "
               "percent of pregnancies last",
         ["between 61 and 67 days?", "more than 67 days?", "less than 59 days?"]),
        ("M7", "Scores on a placement test are N(500, 100). Jamal scored 650. What is his percentile?"),
        ("M8", "The amount of sleep that high school students get on school nights is approximately N(7.2, 0.9) hours. "
               "What proportion of students sleep",
         ["less than 6 hours?", "between 7 and 8 hours?"]),
        ("M9", "Foot lengths of adult women are approximately N(25.5, 1.3) cm. A shoe company wants to make shoes for "
               "the middle 90% of foot lengths. Between which two lengths is that?"),
        ("M10", "A test had mean 72 and standard deviation 9. The teacher curves the scores with $y = 1.1x + 5$.",
         ["Find the mean and standard deviation of the curved scores.",
          "Lia scored 81 before the curve. Find her curved score, and her z-score before and after the curve. "
          "What do you notice?"]),
        ("M11", "Here are the scores of 25 students on a quiz: 62, 71, 75, 78, 80, 82, 84, 85, 86, 87, 88, 88, 89, 90, "
                "90, 91, 92, 92, 93, 94, 94, 95, 96, 97, 98. Their mean is 87.08, their standard deviation is 8.62, "
                "and their median is 89. Figure [[f_quiz]] is a normal probability plot of the scores. Are the scores "
                "approximately normal? Give two reasons.", [],
         [figure(F("quiz_npp"), "Histogram and normal probability plot of the quiz scores for Problem M11", width=TEXT_W * 0.8,
                 key="f_quiz")]),
        ("M12", "The weights of a type of fish are approximately normal. 10% of the fish weigh less than 40 g, and 20% "
                "weigh more than 70 g. Find the mean and the standard deviation of the weights."),
        ("M13", "(Challenge) In Handout 1 a value is called an outlier if it is more than 1.5 \u00d7 IQR below Q1 or above "
                "Q3. For a normal distribution, find Q1 and Q3 as z-scores, find the two fences as z-scores, and find "
                "the proportion of all values that are outliers by this rule.")]
    for pr in probs:
        s += problem_flow(*pr)
    return s


# ------------------------------------------------------------------ Summary
def summary():
    s = [PageBreak(), Marker("sm"), Paragraph("Summary of Key Ideas", h_part)]
    rows = [["Idea", "What to remember"],
            ["Percentile", "The pth percentile has p% of the values less than it. Percentile = (number of values less "
                           "than it) \u00f7 (total) \u00d7 100%."],
            ["Cumulative relative frequency graph", "Plot cumulative relative frequency at the upper end of each class. "
                           "Read across from a percent to get a percentile; read up from a value to get its percentile."],
            ["z-score", "$z = \\dfrac{\\mathrm{value} - \\mathrm{mean}}{\\mathrm{SD}}$: how many standard deviations a "
                        "value is above (+) or below (\u2212) the mean. Working backward: value = mean + z \u00d7 SD."],
            ["Changing data: $y = a + bx$", "Center and position: $a + b \\times$ (old). Spread: $b \\times$ (old); "
                                            "adding <i>a</i> does not change spread. Shape does not change."],
            ["Density curve", "On or above the axis, total area 1. Area over an interval = proportion of values. "
                              "Median: equal-areas point. Mean: balance point, pulled toward a long tail."],
            ["Normal distribution N(\u03bc, \u03c3)", "Symmetric and bell-shaped; mean = median = \u03bc; inflection "
                                                      "points at \u03bc \u00b1 \u03c3."],
            ["68–95–99.7 rule", "About 68%, 95% and 99.7% of values within 1, 2 and 3 standard deviations of the mean. "
                                "Pieces: 34%, 13.5%, 2.35%, 0.15%."],
            ["Normal proportion (value \u2192 area)", "State, draw, compute $z = \\dfrac{x - \\mu}{\\sigma}$ and use "
                                                      "the table (area to the left), or normalcdf(lower, upper, \u03bc, "
                                                      "\u03c3); answer in context."],
            ["Inverse normal (area \u2192 value)", "Find the area to the left, look it up inside the table to get z, "
                                                   "then $x = \\mu + z\\sigma$; or invNorm(area, \u03bc, \u03c3). For "
                                                   "area 0.95 use z = 1.645."],
            ["Unknown \u03bc or \u03c3", "Get z from the area, then solve $z = \\dfrac{x - \\mu}{\\sigma}$ for the "
                                          "unknown."],
            ["Checking normality", "Graph is symmetric and single-peaked; mean \u2248 median; about 68% / 95% / 99.7% "
                                   "within 1 / 2 / 3 SD; normal probability plot close to a straight line."]]
    s.append(table(rows, col_widths=[140, TEXT_W - 150], align_left_cols=(0, 1), caption_text=None))
    s.append(box(None, ["<b>Coming next (Handout 3):</b> two-variable data: scatterplots, correlation and "
                        "regression lines."], "green"))
    return s


# ------------------------------------------------------------------ Appendix: Table A
def ztable(neg):
    st = ParagraphStyle("zt", parent=cell, fontSize=8.4, leading=10)
    sth = ParagraphStyle("zth", parent=cellh, fontSize=8.4, leading=10)
    header = [Paragraph("z", sth)] + [Paragraph(f".0{j}", sth) for j in range(10)]
    data = [header]
    if neg:
        rows = [-(34 - i) / 10 for i in range(35)]
    else:
        rows = [i / 10 for i in range(35)]
    for r in rows:
        if neg:
            label = "\u2212" + f"{abs(r):.1f}"
            vals = [norm.cdf(r - j / 100) for j in range(10)]
        else:
            label = f"{r:.1f}"
            vals = [norm.cdf(r + j / 100) for j in range(10)]
        data.append([Paragraph(f"<b>{label}</b>", st)] + [Paragraph(f"{v:.4f}", st) for v in vals])
    t = Table(data, colWidths=[36] + [43] * 10, hAlign="CENTER", repeatRows=1)
    cmds = [("GRID", (0, 0), (-1, -1), 0.4, GRID), ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("BACKGROUND", (0, 1), (0, -1), colors.HexColor("#E8F0F8")),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 1.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4)]
    for i in range(1, len(data)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (1, i), (-1, i), GRAYROW))
        if i % 5 == 0 and i < len(data) - 1:
            cmds.append(("LINEBELOW", (0, i), (-1, i), 1.0, NAVY))
    t.setStyle(TableStyle(cmds))
    return t


def img_w(path, w):
    im = PILImage.open(path)
    return Image(path, width=w, height=w * im.size[1] / im.size[0])


def appendix():
    s = [PageBreak(), Marker("ap"), Paragraph("Appendix: Standard Normal Table", h_part)]
    head = Table([[img_w(F("tableA_neg"), 110),
                   Paragraph("Each entry is the <b>area under the standard normal curve to the left of z</b>. Find the "
                             "row for z to one decimal place and the column for the second decimal place. Example: "
                             "z = \u22121.25 is in row \u22121.2, column .05: area 0.1056.", small)]],
                 colWidths=[125, TEXT_W - 130])
    head.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    s += [Paragraph("Table A (negative z)", h_sec), head, Spacer(1, 4), ztable(True), PageBreak()]
    head2 = Table([[img_w(F("tableA_pos"), 110),
                    Paragraph("For z above 3.49 the area is about 1.0000; for z below \u22123.49 it is about 0.0000. "
                              "Example: z = 1.25 is in row 1.2, column .05: area 0.8944.", small)]],
                  colWidths=[125, TEXT_W - 130])
    head2.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    s += [Paragraph("Table A (positive z)", h_sec), head2, Spacer(1, 4), ztable(False)]
    return s


# ------------------------------------------------------------------ Answers
def ah(t):
    return [CondPageBreak(80), Paragraph(t, h_sec)]


def answers():
    s = [PageBreak(), Marker("an"), Paragraph("Answers with Steps", h_part),
         P("For normal calculations, the table answer (z rounded to two decimal places) is given first and the "
           "calculator answer second. Small differences in the last decimal place are expected. Answers read from a "
           "graph are estimates.")]
    A = lambda num, text, *extra: s.extend(answer(num, text, extra))

    s.extend(ah("Checkpoint 1"))
    A("1.1", "24 of 30 heights are less than Leo's: $\\dfrac{24}{30} \\times 100\\% = 80\\%$. Leo is at the "
             "<b>80th percentile</b>.")
    A("1.2", "(a) 15% of the people tested had reaction times less than Nina's. (b) Yes. A smaller time is better, so "
             "only 15% of the people tested were faster than Nina; she was faster than about 85% of them.")
    A("1.3", "(a) 12 values are less than 30: $\\dfrac{12}{20} \\times 100\\% = 60\\%$, the <b>60th percentile</b>. "
             "(b) 2 values (8 and 12) are less than 15: $\\dfrac{2}{20} \\times 100\\% = 10\\%$, the <b>10th "
             "percentile</b>. (c) We need $0.90 \\times 20 = 18$ values below it. The 18 smallest values go up to 40, "
             "so the 19th value, <b>44</b>, is at the 90th percentile.")
    A("1.4", "(a) Go up from 35 to the graph: <b>75%</b>. (b) Across from 50%: <b>30 minutes</b>. (c) Across from 90%: "
             "about <b>40 minutes</b>. She was <b>slower</b> than most runners: 90% finished in less time. "
             "(d) Q1 \u2248 26 minutes (across from 25%) and Q3 = 35 minutes (across from 75%), so "
             "IQR \u2248 35 \u2212 26 = <b>9 minutes</b>.")
    A("1.5", "Highest: the top student has 24 of 25 scores below: $\\dfrac{24}{25} \\times 100\\% = 96\\%$, the "
             "<b>96th percentile</b>. Lowest: no scores below, the <b>0th percentile</b>. A student at the 100th "
             "percentile would need all 25 scores, including that student's own score, to be less than that "
             "score, which is impossible.")

    s.extend(ah("Checkpoint 2"))
    A("2.1", "(a) $\\dfrac{58 - 50}{4} = 2$ (b) $\\dfrac{44 - 50}{4} = -1.5$ (c) $\\dfrac{50 - 50}{4} = 0$ "
             "(d) $\\dfrac{51 - 50}{4} = 0.25$")
    A("2.2", "The baby's weight is 0.8 standard deviations <b>below</b> the mean weight of newborns.")
    A("2.3", "(a) $196 + 1.4(7) = 196 + 9.8 = 205.8$ cm. (b) $196 + (-2)(7) = 196 - 14 = 182$ cm.")
    A("2.4", "Ali: $z = \\dfrac{11.2 - 11.8}{0.4} = -1.5$. Ben: $z = \\dfrac{23.0 - 24.1}{0.5} = -2.2$. Both are faster "
             "than average (negative z means a smaller time). Ben's time is 2.2 standard deviations below his league's "
             "mean, farther than Ali's 1.5, so <b>Ben</b> did better compared with his league.")
    A("2.5", "Use value = mean + z \u00d7 SD: $88 = \\mu + 1.5\\sigma$ and $72 = \\mu - 0.5\\sigma$. Subtract: "
             "$16 = 2\\sigma$, so $\\sigma = 8$. Then $\\mu = 72 + 0.5(8) = 76$. Mean <b>76</b>, standard deviation "
             "<b>8</b>.")

    s.extend(ah("Checkpoint 3"))
    A("3.1", "Mean 71 + 4 = <b>75</b>; median 73 + 4 = <b>77</b>; standard deviation <b>9</b> and IQR <b>12</b> do not "
             "change.")
    A("3.2", "Multiply everything by 2.54: mean $12.5 \\times 2.54 = 31.75$ cm, median $12 \\times 2.54 = 30.48$ cm, "
             "standard deviation $2 \\times 2.54 = 5.08$ cm.")
    A("3.3", "fare = 3.50 + 2.25 \u00d7 miles. (a) Mean $3.50 + 2.25(6.2) = 17.45$ dollars; median "
             "$3.50 + 2.25(5.5) = 15.875 \\approx 15.88$ dollars. (b) SD $2.25 \\times 2.4 = 5.40$ dollars; IQR "
             "$2.25 \\times 3.0 = 6.75$ dollars. (c) Still <b>skewed right</b>.")
    A("3.4", "Mean <b>0</b>, standard deviation <b>1</b>, and the shape is still <b>skewed left</b>.")
    A("3.5", "SD: $15 = b \\times 3$, so $b = 5$. Mean: $100 = a + 5 \\times 12 = a + 60$, so $a = 40$. The change is "
             "$y = 40 + 5x$.")

    s.extend(ah("Checkpoint 4"))
    A("4.1", "<b>A: yes</b>. It is never below the axis and its area is $4 \\times 0.25 = 1$. <b>B: no</b>. Its area is "
             "$2 \\times 0.6 = 1.2$, not 1. <b>C: no</b>. Part of it is below the horizontal axis. <b>D: yes</b>. It is "
             "never below the axis and its area is $\\dfrac{1}{2} \\times 4 \\times 0.5 = 1$.")
    A("4.2", "(a) A flat line from 0 to 5 at height $\\dfrac{1}{5} = 0.2$, so that the area is $5 \\times 0.2 = 1$. "
             "(b) $1 \\times 0.2 = 0.2$ (c) $(4 - 1.5) \\times 0.2 = 0.5$ (d) $(5 - 4.2) \\times 0.2 = 0.16$ "
             "(e) <b>0</b>: the area above a single point is 0.")
    A("4.3", "For a skewed-left curve the mean is pulled farthest into the long left tail, the median is next, and the "
             "peak is on the right. So <b>A is the mean</b>, <b>B is the median</b> and <b>C is the peak</b>.")
    A("4.4", "(a) Triangle area $= \\dfrac{1}{2} \\times 2 \\times 1 = 1$. (b) Halfway down: height <b>0.5</b>. "
             "(c) Area from 1 to 2 is a triangle $\\dfrac{1}{2} \\times 1 \\times 0.5 = 0.25$, so the area from 0 to 1 "
             "is $1 - 0.25 = 0.75$. (d) Less than 1, because 75% of the area is already to the left of 1, more than "
             "half. (e) The area to the right of the median <i>m</i> is a triangle with base $2 - m$ and height "
             "$\\dfrac{2 - m}{2}$, so $\\dfrac{(2 - m)^2}{4} = \\dfrac{1}{2}$, $(2 - m)^2 = 2$, and "
             "$m = 2 - \\sqrt{2} \\approx 0.586$. The median 0.586 is less than the mean 0.667, as expected for a "
             "skewed-right curve.")

    s.extend(ah("Checkpoint 5"))
    A("5.1", "(a) $500 \\pm 2(100)$: <b>300 to 700</b>. (b) 600 is $\\mu + \\sigma$: 50% \u2212 34% = <b>16%</b>. "
             "(c) 300 is $\\mu - 2\\sigma$: 50% \u2212 47.5% = <b>2.5%</b>. (d) 800 is $\\mu + 3\\sigma$: half of 99.7% "
             "= <b>49.85%</b>.")
    A("5.2", "(a) 26 to 34 is $30 \\pm 2(2)$: <b>95%</b>. (b) 28 is $\\mu - \\sigma$ and 36 is $\\mu + 3\\sigma$: "
             "34% + 49.85% = <b>83.85%</b>. (c) 24 is $\\mu - 3\\sigma$: <b>0.15%</b>.")
    A("5.3", "(a) The center is at 45, so $\\mu = 45$. The inflection points are at 40 and 50, so $\\sigma = 5$. "
             "(b) 55 is $\\mu + 2\\sigma$, so about <b>2.5%</b> of the values are above 55.")
    A("5.4", "$68{,}000 - 2(40{,}000) = -12{,}000$ dollars. No household can earn a negative amount, so far fewer than "
             "2.5% are below this value. The mean is less than 2 standard deviations above 0, which shows that the "
             "incomes are <b>not normal</b> (they are skewed right). The 68–95–99.7 rule does not apply.")
    A("5.5", "16% above 74 means 74 is $\\mu + \\sigma$. 2.5% below 50 means 50 is $\\mu - 2\\sigma$. Subtract: "
             "$74 - 50 = 3\\sigma$, so $\\sigma = 8$ and $\\mu = 74 - 8 = 66$.")

    s.extend(ah("Checkpoint 6"))
    A("6.1", "(a) <b>0.9850</b> (b) $1 - 0.0934 = $ <b>0.9066</b> (c) $0.9332 - 0.3085 = $ <b>0.6247</b> "
             "(d) $0.0228 + 0.0228 = $ <b>0.0456</b>. Calculator: 0.9850, 0.9066, 0.6247, 0.0455.")
    A("6.2", "(a) $z = \\dfrac{60 - 72}{8} = -1.50$: <b>0.0668</b> (calculator 0.0668). "
             "(b) $z = \\dfrac{90 - 72}{8} = 2.25$: $1 - 0.9878 = $ <b>0.0122</b> (calculator 0.0122). "
             "(c) $z_1 = \\dfrac{66 - 72}{8} = -0.75$ and $z_2 = \\dfrac{82 - 72}{8} = 1.25$: "
             "$0.8944 - 0.2266 = $ <b>0.6678</b> (calculator " + C("normalcdf(66, 82, 72, 8)") + " = 0.6677).",
      figure(F("ans_pulse"), "Answer 6.2(c)", width=TEXT_W * 0.55))
    A("6.3", "She is late when the drive takes more than 35 minutes. $z = \\dfrac{35 - 28}{6} \\approx 1.17$: "
             "$1 - 0.8790 = $ <b>0.1210</b>. Calculator: " + C("normalcdf(35, 1E99, 28, 6)") + " = 0.1217. She is late "
             "on about 12% of days.")
    A("6.4", "Neither is wrong. The exact z-score is 1.1667. Lee rounded it to 1.17 to use the table; the calculator "
             "uses the exact value. The rounding changes the fourth decimal place.")
    A("6.5", "(a) $z = \\dfrac{130 - 150}{12} \\approx {-}1.67$: <b>0.0475</b> (calculator 0.0478). "
             "(b) $z = \\dfrac{175 - 150}{12} \\approx 2.08$: $1 - 0.9812 = $ <b>0.0188</b> (calculator 0.0186). "
             "(c) $1 - 0.0475 - 0.0188 = 0.9337$, and $0.9337 \\times 5000 \\approx $ <b>4669 apples</b> "
             "(calculator: $0.9336 \\times 5000 \\approx 4668$).",
      figure(F("ans_apples"), "Answer 6.5", width=TEXT_W * 0.62))

    s.extend(ah("Checkpoint 7"))
    A("7.1", "(a) Closest area to 0.2000 is 0.2005: <b>z = \u22120.84</b> (calculator " + C("invNorm(0.20)") +
             " = \u22120.8416). (b) Area to the left = 0.85; closest is 0.8508: <b>z = 1.04</b> (calculator 1.0364). "
             "(c) 20% in each tail, so area 0.80 to the left of z: 0.7995 gives <b>z = 0.84</b>; the middle 60% is "
             "between \u22120.84 and 0.84 (calculator \u00b10.8416).")
    A("7.2", "Area to the left = 0.90, so z = 1.28. Score = $500 + 1.28(100) = $ <b>628</b> (calculator "
             + C("invNorm(0.90, 500, 100)") + " = 628.16).")
    A("7.3", "Q1 has area 0.25 to its left: closest table area 0.2514, z = \u22120.67, so Q1 = $72 - 0.67(8) = 66.64$. "
             "Q3: z = 0.67, Q3 = $72 + 0.67(8) = 77.36$. IQR = $77.36 - 66.64 = 10.72$ beats per minute. Calculator: "
             "Q1 = 66.60, Q3 = 77.40, IQR = 10.79.")
    A("7.4", "Area 0.01 to the left of 50: closest table area 0.0099, z = \u22122.33. Solve $-2.33 = \\dfrac{50 - 52}"
             "{\\sigma}$: $\\sigma = \\dfrac{2}{2.33} \\approx $ <b>0.858&nbsp;g</b>. Calculator: z = \u22122.3263, "
             "$\\sigma \\approx 0.860$ g. The standard deviation must be at most about 0.86 g.")
    A("7.5", "Area 0.95 to the left of 45, so z = 1.645. Solve $1.645 = \\dfrac{45 - \\mu}{6}$: $45 - \\mu = 9.87$, so "
             "$\\mu = $ <b>35.13 minutes</b>. (Calculator: z = 1.6449, $\\mu \\approx 35.13$.)")

    s.extend(ah("Checkpoint 8"))
    A("8.1", "<b>B</b> is approximately normal (a straight line). <b>C</b> is skewed right (it flattens out on the "
             "right). <b>A</b> is skewed left (it flattens out on the left).")
    A("8.2", "No. Standardizing gives mean 0 and standard deviation 1, but it does <b>not change the shape</b>. The "
             "z-scores are still skewed right, so they are not standard normal and the z-table would give wrong "
             "proportions.")

    A("8.3", "No evidence against normal: the mean (50) and median (49) are close, the minimum is "
             "$\\dfrac{24 - 50}{10} = -2.6$ SD and the maximum is $\\dfrac{78 - 50}{10} = 2.8$ SD from the mean, both "
             "within 3 SD and about equally far. But summary numbers can hide gaps, clusters or skew, so look at a "
             "<b>graph</b> (a histogram or a normal probability plot) before deciding.")
    A("8.4", "(a) The mean (15.0) is much larger than the median (10.5), which suggests a long right tail: <b>skewed "
             "right</b>. (b) Within one SD (2.5 to 27.5 minutes): 17 of 20 times, <b>85%</b>. Within two SD (\u221210.0 "
             "to 40.0): 19 of 20, <b>95%</b>. (c) $15.0 - 2(12.5) = -10.0$ minutes. A normal model would put 2.5% of "
             "the times below \u221210 minutes, which is impossible. (d) <b>No</b>: the mean is far above the median, "
             "85% (not about 68%) of the times are within one SD, and the large values 38 and 51 make a long right "
             "tail.")
    s.extend(ah("Mixed Practice"))
    A("M1", "(a) $\\dfrac{30}{40} \\times 100\\% = 75\\%$: the <b>75th percentile</b>. (b) $0.20 \\times 40 = $ "
            "<b>8 students</b>.")
    A("M2", "Mia: $z = \\dfrac{28 - 21}{5} = 1.4$. Sam: $z = \\dfrac{1310 - 1050}{200} = 1.3$. <b>Mia</b> did "
            "slightly better compared with her group.")
    A("M3", "Man: $z = \\dfrac{193 - 176}{7} \\approx 2.43$. Woman: $z = \\dfrac{180 - 162}{6} = 3.0$. The "
            "<b>woman</b> is more unusually tall for her group.")
    A("M4", "Here $a = 500$ and $b = 1.03$. Mean $1.03(52{,}000) + 500 = 54{,}060$ dollars; median "
            "$1.03(49{,}000) + 500 = 50{,}970$ dollars; SD $1.03(8{,}000) = 8{,}240$ dollars; IQR "
            "$1.03(10{,}000) = 10{,}300$ dollars. The bonus of 500 dollars changes only the center.")
    A("M5", "(a) $\\dfrac{1}{2} = 0.5$ (b) $(1.8 - 0.5) \\times 0.5 = 0.65$ (c) $(2 - 1.5) \\times 0.5 = 0.25$")
    A("M6", "(a) 61 is $\\mu - \\sigma$ and 67 is $\\mu + 2\\sigma$: 34% + 47.5% = <b>81.5%</b>. (b) 67 is "
            "$\\mu + 2\\sigma$: <b>2.5%</b>. (c) 59 is $\\mu - 2\\sigma$: <b>2.5%</b>.")
    A("M7", "$z = \\dfrac{650 - 500}{100} = 1.50$. Area to the left: 0.9332. Jamal is at about the <b>93rd "
            "percentile</b> (calculator 0.9332).")
    A("M8", "(a) $z = \\dfrac{6 - 7.2}{0.9} \\approx {-}1.33$: <b>0.0918</b> (calculator 0.0912). "
            "(b) $z_1 = \\dfrac{7 - 7.2}{0.9} \\approx {-}0.22$ and $z_2 = \\dfrac{8 - 7.2}{0.9} \\approx 0.89$: "
            "$0.8133 - 0.4129 = $ <b>0.4004</b> (calculator 0.4009).")
    A("M9", "The middle 90% leaves 5% in each tail, so z = \u00b11.645. $25.5 - 1.645(1.3) \\approx 23.36$ and "
            "$25.5 + 1.645(1.3) \\approx 27.64$. Shoes for foot lengths from about <b>23.4 cm to 27.6 cm</b> "
            "(calculator: 23.36 to 27.64).")
    A("M10", "(a) Mean $1.1(72) + 5 = 84.2$; SD $1.1(9) = 9.9$. (b) Curved score $1.1(81) + 5 = 94.1$. Before: "
             "$z = \\dfrac{81 - 72}{9} = 1$. After: $z = \\dfrac{94.1 - 84.2}{9.9} = 1$. The z-score does not change: "
             "a change $y = a + bx$ with $b > 0$ does not change anyone's position in the group.")
    A("M11", "<b>No</b>. (1) The mean (87.08) is less than the median (89), which suggests a long left tail. (2) The "
             "normal probability plot is not straight: the smallest scores (62 and 71) are spread far to the left, "
             "so the plot flattens out on the left. The scores are skewed left.")
    A("M12", "10% below 40: z = \u22121.28, so $40 = \\mu - 1.28\\sigma$. 20% above 70 means 80% below: z = 0.84, so "
             "$70 = \\mu + 0.84\\sigma$. Subtract: $30 = 2.12\\sigma$, so $\\sigma \\approx 14.15$ g and "
             "$\\mu = 40 + 1.28(14.15) \\approx 58.11$ g. (Calculator values z = \u22121.2816 and 0.8416 give "
             "$\\sigma \\approx 14.13$ g and $\\mu \\approx 58.11$ g.)")
    A("M13", "Q1: area 0.25, z = \u22120.67; Q3: z = 0.67. IQR = 1.34. Fences: $-0.67 - 1.5(1.34) = -2.68$ and "
             "$0.67 + 1.5(1.34) = 2.68$. Proportion outside: $2 \\times 0.0037 = 0.0074$, about <b>0.7%</b>. "
             "(Calculator: fences \u00b12.698, proportion 0.0070.) So even perfectly normal data have a few outliers "
             "by the 1.5 \u00d7 IQR rule in a large data set.",
      figure(F("ans_outlier"), "Answer M13", width=TEXT_W * 0.46))
    return s
