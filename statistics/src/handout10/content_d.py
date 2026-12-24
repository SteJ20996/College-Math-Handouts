"""Mixed practice, summary, answers, chi-square table and t table for Statistics Handout 10."""
from content_c import *
from scipy import stats as _st
from reportlab.platypus import KeepTogether, Indenter, Table, TableStyle, Spacer, ImageAndFlowables


def mcq(opts, cols=1):
    st = ParagraphStyle("mcq", parent=part, spaceAfter=1.5)
    if cols == 1:
        return [RP(f"({l})&nbsp;&nbsp;{o}", st) for l, o in zip("ABCDE", opts)]
    cst = ParagraphStyle("mcqc", parent=st, leftIndent=0, firstLineIndent=0, spaceAfter=0)
    cells = [RP(f"({l})&nbsp;&nbsp;{o}", cst) for l, o in zip("ABCDE", opts)]
    rows = [cells[i:i + cols] for i in range(0, len(cells), cols)]
    rows[-1] += [""] * (cols - len(rows[-1]))
    ind = part.leftIndent + part.firstLineIndent
    cw = (TEXT_W - ind) / cols
    t = Table(rows, colWidths=[cw] * cols, hAlign="LEFT")
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 4), ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5)]))
    return [Indenter(left=ind), t, Indenter(left=-ind), Spacer(1, 1.5)]


def row_data(vals, label_w=70, w=None):
    n = len(vals[0]) - 1
    w = w or min(44, (TEXT_W - 30 - label_w) / n)
    return table(vals, col_widths=[label_w] + [w] * n, header=False)


PI3 = ParagraphStyle("pi3", parent=body, leftIndent=25, spaceAfter=3)


# ------------------------------------------------------------------ Mixed practice
def mixed():
    s = [CondPageBreak(110), Marker("mx"), Paragraph("Mixed Practice", h_part),
         P("These problems mix the ideas of the whole handout and go from easier to harder. M1 to M6 are "
           "multiple-choice questions like those on an exam. M7 to M12 are written like free-response questions: "
           "use the four steps (State, Plan, Do, Conclude), check the conditions, show your work and answer in "
           "context.")]
    probs = [
        ("M1", "A chi-square test for independence is done on a two-way table with 3 rows and 4 columns (not counting "
               "totals). What is the df?", (),
         mcq(["5", "6", "7", "11", "12"], cols=5)),
        ("M2", "In a two-way table of 250 people, one row has total 100 and one column has total 60. If the null "
               "hypothesis is true, what is the expected count in the cell for that row and column?", (),
         mcq(["0.24", "24", "25", "40", "60"], cols=5)),
        ("M3", "Separate random samples of 150 adults are taken in three cities. Each adult is asked which of four "
               "sports they like to watch most. Which test answers the question \u201cIs the distribution of "
               "favorite sport the same in the three cities?\u201d", (),
         mcq(["Chi-square test for goodness of fit", "Chi-square test for homogeneity",
              "Chi-square test for independence", "Two-sample z-test for proportions", "t test for the slope"],
             cols=2)),
        ("M4", "A random sample of 18 points gives a least-squares line, and the conditions for inference are met. "
               "Which critical value is used for a 95% confidence interval for the population slope $\\beta$?", (),
         mcq(["1.746", "1.960", "2.101", "2.110", "2.120"], cols=5)),
        ("M5", "Which statement about the Large Counts condition for a chi-square test is correct?", (),
         mcq(["All observed counts must be at least 5.",
              "All expected counts must be at least 5.",
              "The sample size must be at least 30.",
              "At least 10 successes and 10 failures are needed in each row.",
              "The expected counts must be whole numbers."])),
        ("M6", "Computer output for a regression of $y$ on $x$ ($n$ = 25) shows a slope of 0.84 with $t$ = 2.05 "
               "and P = 0.052 in the row of $x$. For $H_0$: $\\beta$ = 0 against $H_a$: $\\beta$ > 0 at "
               "$\\alpha$ = 0.05, what is the correct conclusion?", (),
         mcq(["Fail to reject $H_0$, because 0.052 > 0.05.",
              "Reject $H_0$, because the one-sided P-value is 0.026.",
              "Fail to reject $H_0$, because the one-sided P-value is 0.104.",
              "Reject $H_0$, because $t$ > 1.96.",
              "The test cannot be done without the raw data."])),
        ("M7", "A school district says that 40% of its students walk to school, 30% take the bus, 20% come by car and "
               "10% bike. A reporter takes a random sample of 200 of the district\u2019s 6,500 students:",
         ["Do the data give convincing evidence at $\\alpha$ = 0.05 that the district\u2019s claim is not correct? "
          "Use the four steps.",
          "Which category contributes the most to $\\chi^2$? Describe how the sample differs from the claim."],
         [], [row_data([["Method", "Walk", "Bus", "Car", "Bike"], ["Students", "60", "72", "50", "18"]],
                       label_w=70, w=52)]),
        ("M8", "A college randomly assigned 300 students in an introductory course to three formats, 100 to each, "
               "and recorded each student\u2019s result:",
         ["Do the data give convincing evidence at $\\alpha$ = 0.05 that the distribution of results is not the "
          "same for the three formats? Use the four steps.",
          "Which cells contribute the most to $\\chi^2$? Describe what they show.",
          "Can the college conclude that the format <b>causes</b> the difference? Explain."],
         [], [obs_table(["In person", "Online", "Hybrid"], ["A or B", "C or D", "Not passed"], D.M8,
                        col_w=66, first_w=90)]),
        ("M9", "A random sample of 400 students at a large high school were asked their grade and whether they have a "
               "part-time job:",
         ["Explain why this is a test for independence and not a test for homogeneity.",
          "Do the data give convincing evidence at $\\alpha$ = 0.01 of an association between grade and having a "
          "part-time job? Use the four steps.",
          "Describe the association, using the components."],
         [], [obs_table(["Grade 9", "Grade 10", "Grade 11", "Grade 12"], ["Job", "No job"], D.M9,
                        col_w=66, first_w=90)]),
        ("M10", "A random sample of 16 students at a large college recorded the distance from home to campus (km) and "
                "their usual commute time (minutes).",
         ["Check the conditions for inference about the slope.",
          "Interpret the slope of the least-squares line in context.",
          "Construct and interpret a 95% confidence interval for the slope of the population regression line.",
          "A website says that each extra kilometer adds 3 minutes to the mean commute. Is this claim plausible "
          "based on your interval in (c)? Would it be plausible based on a 99% interval?"],
         [], [figure(F("m10"), "Commute data.", width=TEXT_W * 0.98, key="f_m10"),
              output_table(D.M10_X, D.M10_Y, "Distance", "commute (minutes)", "distance (km)")]),
        ("M11", "A gardener randomly assigns 8 young plants of the same kind to different amounts of fertilizer "
                "(grams) and measures each plant\u2019s height (cm) after four weeks:",
         ["Find the least-squares line. Make a residual plot and check the conditions.",
          "Do the data give convincing evidence at $\\alpha$ = 0.01 that more fertilizer increases the mean height "
          "of plants like these? Use the four steps.",
          "Construct a 95% confidence interval for $\\beta$ and interpret it."],
         [], [row_data([["Fertilizer (g)", "4", "6", "7", "9", "10", "12", "13", "15"],
                        ["Height (cm)", "21", "24", "23", "28", "27", "31", "30", "34"]], label_w=92, w=40)]),
        ("M12", "Separate random samples of 50 customers at Branch A and 58 customers at Branch B of a bank rated "
                "their last visit:",
         ["Show that the Large Counts condition is not met for this table.",
          "Combine the last two columns into one column, \u201cUnsatisfied\u201d. Then test, at $\\alpha$ = 0.05, "
          "whether the distribution of ratings is different at the two branches. Use the four steps.",
          "Why did the df change when the columns were combined?"],
         [], [obs_table(["Branch A", "Branch B"], ["Very satisfied", "Satisfied", "Unsatisfied",
                                                   "Very unsatisfied"], D.M12, col_w=72, first_w=80)]),
    ]
    grader = [Spacer(1, 4), box("What AP graders look for in chi-square and slope answers", [
        "* <b>State:</b> hypotheses in words about the <b>population</b> or the treatments. Goodness of fit: "
        "\u201c$H_0$: the claimed distribution is correct\u201d, with the claimed proportions. Homogeneity: "
        "\u201cthe distribution of [variable] is the same for all [groups]\u201d. Independence: \u201cthere is no "
        "association between [variable 1] and [variable 2] for [population]\u201d. Slope: $H_0$: $\\beta$ = 0, with "
        "$\\beta$ defined as the slope of the <b>population</b> regression line relating [y] to [x].",
        "* <b>Plan:</b> name the test exactly. Chi-square: Random, 10% and \u201c<b>all expected counts are at "
        "least 5</b>\u201d (show or list the expected counts). Slope: check LINER with the scatterplot, the residual "
        "plot and a graph of the residuals, and say what each graph shows.",
        "* <b>Do:</b> show the expected counts (or the formula with one cell), $\\chi^2$, df and the P-value; or "
        "$t$ = $b/\\mathrm{SE}_b$, df = $n$ \u2212 2, and the P-value. From output, say which numbers you used; halve "
        "the output P-value for a one-sided $H_a$.",
        "* <b>Conclude:</b> compare the P-value with $\\alpha$, give the decision, and state the conclusion in context "
        "with the alternative hypothesis. For a slope interval: \u201cthe <b>mean</b> [y] changes by between __ and "
        "__ for each 1-unit increase in [x]\u201d.",
        "* <b>Lose credit:</b> df = $n$ \u2212 1 for a chi-square test; using percents in $\\chi^2$; checking observed "
        "counts instead of expected counts; \u201caccept $H_0$\u201d; talking about individuals instead of the mean "
        "for a slope; claiming cause and effect from an observational study."], "green")]
    for p in probs:
        if p[0] == "M7":
            s += grader
        s += problem_flow(*p, keep_max=4, head=2 if p[0] in ("M10",) else 3)
    s += [CondPageBreak(200), Paragraph("Calculator Commands for This Handout", h_sec),
          P("Use these on a TI-83/84 when the problem allows a calculator. Always write the command and its inputs "
            "in your answer."),
          table([["Command", "What it gives", "Inputs"],
                 [C(CHI + "GOF-Test"), "goodness-of-fit test: " + X2 + ", P-value, df, CNTRB",
                  "Observed: L1, Expected: L2 (counts), df"],
                 [C(CHI + "-Test"), "homogeneity or independence test",
                  "Observed: matrix [A]; expected counts are stored in [B]"],
                 [C(CHI + "cdf(lower, upper, df)"), "an area under a chi-square curve",
                  "P-value: " + C(CHI + "cdf(" + "\u03c7\u00b2" + ", 1E99, df)")],
                 [C("LinRegTTest"), "t test for the slope: $t$, P, df, $a$, $b$, $s$, $r^2$",
                  "Xlist: L1, Ylist: L2, direction of $H_a$"],
                 [C("LinRegTInt"), "t interval for the slope", "Xlist: L1, Ylist: L2, C-Level"],
                 [C("invT(area, df)"), "critical value $t^*$", "area to the left = (1 + C)/2, df = $n$ \u2212 2"]],
                col_widths=[128, 170, 170], align_left_cols=(0, 1, 2), caption_text="Calculator commands.",
                key="t_calc")]
    return s


# ------------------------------------------------------------------ Summary
def summary():
    s = [PageBreak(), Marker("sm"), Paragraph("Summary of Key Ideas", h_part)]
    rows = [["Idea", "What to remember"],
            ["Chi-square statistic", "$\\chi^2 = \\sum \\dfrac{(\\mathrm{O} - \\mathrm{E})^2}{\\mathrm{E}}$, using "
                                     "<b>counts</b>. Each term is a component. $\\chi^2$ \u2265 0; large values are "
                                     "evidence against $H_0$."],
            ["Chi-square distributions", "Skewed right, only positive values, mean = df. The P-value is always the "
                                         "area to the <b>right</b> of $\\chi^2$. Table: a range; calculator: "
                                         + C(CHI + "cdf") + "."],
            ["Goodness of fit", "One sample, one categorical variable, a claimed distribution. Expected = "
                                "$n p_i$; df = categories \u2212 1. " + C(CHI + "GOF-Test") + "."],
            ["Two-way tables", "Expected = (row total)(column total)/(table total); df = (r \u2212 1)(c \u2212 1). "
                               + C(CHI + "-Test") + "."],
            ["Homogeneity", "Several independent samples or treatment groups, one variable. $H_0$: the distribution "
                            "is the same in every group."],
            ["Independence", "One sample, two variables. $H_0$: no association. An association is not proof of "
                             "cause and effect."],
            ["Conditions (chi-square)", "Random; 10%; Large Counts: <b>all expected counts at least 5</b> (combine "
                                        "categories if needed)."],
            ["Follow-up", "Look at the largest components and say whether observed is above or below expected. "
                          "A 2 \u00d7 2 table: $\\chi^2 = z^2$ for the two-proportion z-test."],
            ["Regression model", "$\\mu_y = \\alpha + \\beta x$; $b$ estimates $\\beta$, $s$ estimates $\\sigma$. "
                                 "$\\mathrm{SE}_b = \\dfrac{s}{s_x\\sqrt{n - 1}}$, df = $n$ \u2212 2."],
            ["Conditions (slope)", "LINER: Linear, Independent (10%), Normal residuals, Equal SD (no fan), Random. "
                                   "Check with the scatterplot, the residual plot and a graph of the residuals."],
            ["Interval for $\\beta$", "$b \\pm t^* \\mathrm{SE}_b$, df = $n$ \u2212 2. Talk about the change in the "
                                      "<b>mean</b> of $y$ for each 1-unit increase in $x$."],
            ["Test for $\\beta$", "$t = \\dfrac{b - 0}{\\mathrm{SE}_b}$, df = $n$ \u2212 2. Output P is two-sided: "
                                  "halve it for a one-sided $H_a$ in the direction of the data."],
            ["Four steps", "State, Plan, Do, Conclude in context. Random assignment: cause; random sampling: "
                           "generalize to the population."]]
    kt = table(rows, col_widths=[124, TEXT_W - 134], align_left_cols=(0, 1), caption_text=None, font_size=11)
    s += list(kt._content)
    return s


# ------------------------------------------------------------------ Answers
def ah(t):
    return [CondPageBreak(50), Paragraph(t, h_sec)]


class _FigTable(Table):
    def _restrictSize(self, aW, aH):
        return self.wrap(aW, aH)

    def _unRestrictSize(self):
        pass


def answers():
    s = [CondPageBreak(250), Marker("an"), Paragraph("Answers with Steps", h_part),
         P("Expected counts are rounded to 2 decimal places, components to 3, and $\\chi^2$ and $t$ to 2. "
           "\u201cTable\u201d answers use the tables at the end of the handout (for the $t$ table, the next smaller "
           "df if df is not listed). \u201cCalculator\u201d answers use " + C(CHI + "cdf") + ", " +
           C(CHI + "GOF-Test") + ", " + C(CHI + "-Test") + ", tcdf, invT, LinRegTTest and LinRegTInt with "
           "unrounded values. Both are correct.")]
    ans_st = ParagraphStyle("ans", parent=prob, leading=12.7, spaceAfter=2)

    def A(num, text, *extra):
        items = answer(num, text, extra)
        items[0] = RP(f"<b>{num}</b>&nbsp;&nbsp;{text}", ans_st)
        if len(items) == 1:
            s.append(items[0])
        else:
            s.append(KeepTogether(items))

    def AS(num, text, fig):
        figt = _FigTable([[fig._content]], colWidths=[TEXT_W * 0.4])
        figt.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 8), ("RIGHTPADDING", (0, 0), (-1, -1), 0),
                                  ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 2)]))
        s.append(ImageAndFlowables(figt, [RP(f"<b>{num}</b>&nbsp;&nbsp;{text}", ans_st)], imageSide="right"))

    # ---------------- Checkpoint 1
    s.extend(ah("Checkpoint 1"))
    A("1.1", "Expected = 150 \u00d7 proportion: blue 150(0.40) = <b>60</b>, red <b>45</b>, green <b>30</b>, yellow "
             "<b>15</b>. They add to 150.")
    A("1.2", f"{comp(30, 25)} + {comp(45, 50)} + {comp(25, 25)} = 1 + 0.5 + 0 = <b>1.5</b>.")
    A("1.3", "(a) False: each component is a square divided by a positive number, so $\\chi^2$ \u2265 0. (b) True: "
             "every component is 0. (c) False: $\\chi^2$ must be computed with counts (see Problem 1.5). (d) False: "
             "expected counts are averages and can be decimals.")
    A("1.4", "(a) 90/6 = <b>15</b> for each face. (b) Components: 0.600, 0.067, 1.667, 1.067, 0.067, 0.267; "
             "$\\chi^2$ = <b>3.73</b>. Face 3 contributes the most (20 observed, 15 expected).")
    A("1.5", "(a) The expected counts are 50, 30 and 20, the same as the observed counts, so every component is 0 and "
             f"$\\chi^2$ = <b>0</b>. (b) {comp(40, 50)} + {comp(36, 30)} + {comp(24, 20)} = 2 + 1.2 + 0.8 = "
             f"<b>4.0</b>. (c) Expected 100, 60, 40: {comp(80, 100)} + {comp(72, 60)} + {comp(48, 40)} = 4 + 2.4 + "
             "1.6 = <b>8.0</b>. The percents are the same as in (b), but $\\chi^2$ is twice as large, because the "
             "sample is twice as large. The value of $\\chi^2$ depends on the counts, so we cannot use proportions.")

    # ---------------- Checkpoint 2
    s.extend(ah("Checkpoint 2"))
    A("2.1", "(a) False: they are skewed to the <b>right</b>. (b) True: the mean equals df. (c) True. (d) False: it "
             "is the area to the <b>right</b>.")
    A("2.2", "(a) df = 2: 7.2 is between 5.99 (0.05) and 7.38 (0.025): 0.025 < P < 0.05; calculator <b>0.0273</b>. "
             "(b) df = 4: 3.1 is less than 5.39, so P > 0.25; calculator <b>0.5412</b>. (c) df = 8: 19.8 is between "
             "18.17 (0.02) and 20.09 (0.01): 0.01 < P < 0.02; calculator <b>0.0111</b>. (d) df = 10: 30.5 is between "
             "29.59 (0.001) and 31.42 (0.0005): 0.0005 < P < 0.001; calculator <b>0.0007</b>.")
    A("2.3", "(a) <b>3.84</b> (calculator 3.841). (b) <b>13.28</b> (13.277). (c) <b>10.64</b> (10.645).")
    A("2.4", "df = 6 \u2212 1 = 5, so the mean of the distribution is 5. A value of 4.5 is <b>below</b> the mean: it is "
             "a very typical value when $H_0$ is true, so the P-value is large. Table: 4.5 < 6.63, so P > 0.25; "
             f"calculator {C(CHI + 'cdf(4.5, 1E99, 5)')} = <b>0.4799</b>.")
    A("2.5", "(a) df = 2: P = <b>0.0111</b>; df = 8: P = <b>0.3423</b>. (b) With df = 8, $\\chi^2$ is about 8 on "
             "average even when $H_0$ is true, so 9.0 is ordinary. With df = 2, the mean is 2, so 9.0 is far out in "
             "the right tail.")

    # ---------------- Checkpoint 3
    s.extend(ah("Checkpoint 3"))
    A("3.1", "$H_0$: $p_{\\mathrm{Sun}}$ = $p_{\\mathrm{Mon}}$ = \u2026 = $p_{\\mathrm{Sat}}$ = 1/7, where each $p$ is "
             "the true proportion of all the store\u2019s customer visits that happen on that day. $H_a$: at least two "
             "of these proportions are not 1/7. df = 7 \u2212 1 = <b>6</b>.")
    A("3.2", "(a) Expected 40, 24, 12, <b>4</b>: not met. (b) 50, 30, 15, 5: met. (c) 30, 18, 9, <b>3</b>: not met.")
    A("3.3", "<b>State:</b> $H_0$: $p_1$ = $p_2$ = \u2026 = $p_6$ = 1/6 (the die is fair), $H_a$: at least two "
             "$p_i$ are not 1/6, where $p_i$ = the true proportion of all rolls that show face $i$; $\\alpha$ = 0.05. "
             "<b>Plan:</b> chi-square test for goodness of fit; random sample of rolls \u2713; 120 is less than 10% "
             "of all possible rolls \u2713; expected counts 120/6 = 20, all at least 5 \u2713. <b>Do:</b> components "
             "0.80, 1.25, 0.20, 0.20, 1.80, 1.25; $\\chi^2$ = 5.50, df = 5. Table: 5.50 < 6.63, so P > 0.25; "
             "calculator P = <b>0.358</b>. <b>Conclude:</b> 0.358 > 0.05, so we fail to reject $H_0$. There is not "
             "convincing evidence that the die is unfair.")
    A("3.4", "(a) <b>State:</b> $H_0$: $p$ = 0.2 for each weekday, $H_a$: at least two are not 0.2, where $p$ = the "
             "true proportion of all visits on that day; $\\alpha$ = 0.05. <b>Plan:</b> goodness of fit; random "
             "sample \u2713; 180 is less than 10% of all visits in a year \u2713 (assumed); expected 180(0.2) = 36 "
             "each \u2713. <b>Do:</b> components 0.111, 2.250, 1.000, 0.028, 5.444; $\\chi^2$ = 8.83, df = 4. Table: "
             "between 7.78 (0.10) and 9.49 (0.05): 0.05 < P < 0.10; calculator P = <b>0.0654</b>. <b>Conclude:</b> "
             "0.0654 > 0.05, so we fail to reject $H_0$; not convincing evidence at the 5% level. (b) <b>Friday</b> "
             "(5.444: 50 visits, 36 expected). At $\\alpha$ = 0.10, 0.0654 < 0.10, so we would reject $H_0$: there "
             "is convincing evidence at the 10% level that visits are not equally likely; Friday has more visits "
             "than expected.")
    A("3.5", "(a) She used the percents (35, 15, 50) instead of the counts. With counts, the expected counts are "
             f"10, 10 and 20: {comp(14, 10)} + {comp(6, 10)} + {comp(20, 20)} = 1.6 + 1.6 + 0 = <b>3.2</b>. "
             "(b) df = 2: 3.2 is between 2.77 (0.25) and 3.22 (0.20): 0.20 < P < 0.25; calculator <b>0.2019</b>. "
             "0.2019 > 0.05: not convincing evidence against the claim. (c) Expected 100, 100, 200: 16 + 16 + 0 = "
             "<b>32.0</b>, df = 2, P < 0.0005 (calculator about 0.0000001). The sample percents are the same, but "
             "with 10 times as many observations $\\chi^2$ is 10 times as large: the same difference is much harder "
             "to explain by chance in a large sample.")

    # ---------------- Checkpoint 4
    s.extend(ah("Checkpoint 4"))
    A("4.1", f"{fr('120 \\times 75', 400)} = <b>22.5</b>.")
    A("4.2", "(a) (1)(1) = <b>1</b>; (b) (2)(3) = <b>6</b>; (c) (4)(1) = <b>4</b>; (d) (3)(3) = <b>9</b>.")
    A("4.3", f"(a) Apartment: Dog {fr('60 \\times 50', 120)} = 25, Cat {fr('60 \\times 40', 120)} = 20, No pet "
             f"{fr('60 \\times 30', 120)} = 15 (total 60 \u2713). House: the same, 25, 20, 15 (total 60 \u2713). "
             "(b) Overall, 50 of the 120 adults (41.7%) have a dog. If the kind of home and the kind of pet were not "
             "related, about 41.7% of the 60 apartment dwellers, that is 25 people, would have a dog.")
    A("4.4", "Components: Apartment 1.960, 0.200, 1.667; House 1.960, 0.200, 1.667. $\\chi^2$ = <b>7.65</b>, df = "
             "(2 \u2212 1)(3 \u2212 1) = <b>2</b>. The Dog cells contribute the most: fewer apartment dwellers (18) "
             "and more house dwellers (32) have dogs than expected (25).")
    A("4.5", "(a) 30 \u2212 24 = <b>6</b>, 50 \u2212 26 = <b>24</b>, 20 \u2212 10 = <b>10</b> (total 40 \u2713). "
             "(b) Row 1: 18, 30, 12; row 2: 12, 20, 8. (c) 2.000 + 0.533 + 0.333 + 3.000 + 0.800 + 0.500 = "
             "<b>7.17</b>. (d) Once 24 and 26 are chosen in row 1, the third cell (10) is fixed by the row total, "
             "and the whole second row is fixed by the column totals. Only 2 cells are free, so df = 2.")

    # ---------------- Checkpoint 5
    s.extend(ah("Checkpoint 5"))
    A("5.1", "$H_0$: the distribution of the kind of music listened to most is the same for teenagers, adults 20 to "
             "49 and adults 50 and over. $H_a$: the distribution is not the same for all three groups. df = (3 \u2212 "
             "1)(4 \u2212 1) = <b>6</b>.")
    A("5.2", "Column totals 20, 15, 5; each row total 20, so the expected counts are 10, 7.5 and <b>2.5</b> in each "
             "row. Category 3 has expected counts 2.5 < 5, so the condition is <b>not met</b>. Combine Categories 2 "
             "and 3 (expected 10 and 10 in each row), or take larger samples.")
    A("5.3", "<b>State:</b> $H_0$: the distribution of lunch choice is the same at the three schools; $H_a$: it is "
             "not the same; $\\alpha$ = 0.05. <b>Plan:</b> chi-square test for homogeneity; independent random "
             "samples \u2713; 100 is less than 10% of each large school \u2713; expected counts 40, 33.33, 26.67 in "
             "every row, all at least 5 \u2713. <b>Do:</b> components: A 3.600, 0.853, 1.667; B 0.100, 0.013, 0.067; "
             "C 2.500, 0.653, 1.067. $\\chi^2$ = <b>10.52</b>, df = 4. Table: between 9.49 (0.05) and 11.14 "
             "(0.025): 0.025 < P < 0.05; calculator P = <b>0.0325</b>. <b>Conclude:</b> 0.0325 < 0.05, so reject "
             "$H_0$. There is convincing evidence that the distribution of lunch choice is not the same at the three "
             "schools. <b>Follow-up:</b> the largest components are School A, Cafeteria (52 observed, 40 expected) "
             "and School C, Cafeteria (30 observed, 40 expected): more students eat in the cafeteria at School A, and "
             "fewer at School C.")
    A("5.4", "(a) <b>State:</b> $H_0$: the distribution of buying (bought or not) is the same for the three ads; "
             "$H_a$: it is not the same; $\\alpha$ = 0.01. <b>Plan:</b> homogeneity; random assignment of ads \u2713; "
             "expected counts 26.67 (bought) and 73.33 (not) for each ad, all at least 5 \u2713. <b>Do:</b> "
             "components: Ad 1 6.667, 2.424; Ad 2 0.104, 0.038; Ad 3 5.104, 1.856. $\\chi^2$ = <b>16.19</b>, df = 2. "
             "Table: 16.19 > 15.20, so P < 0.0005; calculator P = <b>0.0003</b>. <b>Conclude:</b> reject $H_0$. "
             "There is convincing evidence that the ads differ in the distribution of buying. (b) Ad 1, Bought "
             "(40 observed, 26.67 expected) and Ad 3, Bought (15 observed, 26.67 expected). Yes: the ads were "
             "<b>randomly assigned</b>, so the store can conclude that the ads cause the difference, for visitors "
             "like these.")
    A("5.5", "(a) Expected: Yes 70, No 130 in each group (all at least 5). $\\chi^2$ = 2.057 + 1.108 + 2.057 + "
             "1.108 = <b>6.33</b>, df = 1, P = <b>0.0119</b>. (b) $\\hat{p}_T$ = 0.29, $\\hat{p}_A$ = 0.41, "
             f"$\\hat{{p}}_C$ = 0.35; $z$ = {fr('0.29 - 0.41', '\\sqrt{0.35(0.65)\\left(\\frac{1}{200} + \\frac{1}{200}\\right)}')}"
             " = \u22122.52, and $z^2$ = 6.33 = $\\chi^2$ \u2713. (c) The one-sided two-sample z-test, $H_a$: "
             "$p_A > p_T$. P-value = 0.0119/2 = <b>0.0059</b>.")

    # ---------------- Checkpoint 6
    s.extend(ah("Checkpoint 6"))
    A("6.1", "(a) <b>Independence</b> (one sample, two variables). (b) <b>Homogeneity</b> (three treatment groups). "
             "(c) <b>Goodness of fit</b>. (d) <b>Homogeneity</b> (three separate samples).")
    A("6.2", "$H_0$: there is no association between education level and whether a person voted, for adults in the "
             "population. $H_a$: there is an association between them.")
    A("6.3", "<b>State:</b> $H_0$: no association between age group and favorite kind of movie for the chain\u2019s "
             "moviegoers; $H_a$: there is an association; $\\alpha$ = 0.05. <b>Plan:</b> independence; random sample "
             "\u2713; 200 is less than 10% of all moviegoers \u2713; expected counts 37.5, 37.5, 25 in each row \u2713. "
             "<b>Do:</b> components 1.500, 0.167, 1.000 in each row; $\\chi^2$ = <b>5.33</b>, df = 2. Table: between "
             "4.61 (0.10) and 5.99 (0.05): 0.05 < P < 0.10; calculator P = <b>0.0695</b>. <b>Conclude:</b> 0.0695 > "
             "0.05, so we fail to reject $H_0$. There is not convincing evidence of an association between age group "
             "and favorite kind of movie.")
    A("6.4", "(a) <b>State:</b> $H_0$: no association between screen time before bed and sleep for teenagers in the "
             "city; $H_a$: an association; $\\alpha$ = 0.05. <b>Plan:</b> independence; random sample \u2713; 200 is "
             "less than 10% of the teenagers in a large city \u2713; expected 25, 35, 40 in each row \u2713. <b>Do:</b> "
             "components 0.36, 1.40, 2.50 in each row; $\\chi^2$ = <b>8.52</b>, df = 2. Table: between 7.82 (0.02) "
             "and 9.21 (0.01): 0.01 < P < 0.02; calculator P = <b>0.0141</b>. <b>Conclude:</b> reject $H_0$; there is "
             "convincing evidence of an association. (b) The Over 8 h cells (2.50 each): teenagers with 1 hour or more "
             "of screens sleep over 8 hours less often than expected (30 vs 40), and those with less than 1 hour more "
             "often (50 vs 40). (c) Not justified. This is an observational study; other variables (for example "
             "homework or stress) may affect both screen use and sleep.")
    A("6.5", f"(a) Expected = {fr('150 \\times 125', 250)} = <b>75.00</b>; contribution = {comp(65, 75)} = "
             f"<b>1.333</b>. P-value = {C(CHI + 'cdf(6.667, 1E99, 1)')} = <b>0.0098</b>. (b) 0.0098 < 0.01, so reject "
             "$H_0$: there is convincing evidence of an association between owning a dog and exercising every day "
             "for adults in the town. Dog owners exercise daily more often (60%) than other adults (65/150 = 43%). "
             "(c) Yes. Compare the proportions who exercise for dog owners and for other adults: $z$ = "
             "$\\sqrt{6.667}$ = <b>2.58</b> (for $\\hat{p}_{\\mathrm{dog}} - \\hat{p}_{\\mathrm{no\\ dog}}$), with "
             "the same two-sided P-value.")

    # ---------------- Checkpoint 7
    s.extend(ah("Checkpoint 7"))
    A("7.1", "(a) $\\beta$; (b) $b$; (c) $s$; (d) $\\mathrm{SE}_b$; (e) $\\sigma$.")
    A("7.2", "Plot A: the spread gets <b>smaller</b> as $x$ increases, so <b>Equal SD</b> fails. Plot B: random "
             "scatter with equal spread; no problem. Plot C: a curved pattern, so <b>Linear</b> fails. Plot D: one "
             "residual far from the rest, a problem for the <b>Normal</b> condition (an outlier).")
    A("7.3", f"(a) $\\mathrm{{SE}}_b$ = {fr('4.2', '3.5\\sqrt{26}')} = {fr('4.2', '17.847')} = <b>0.2353</b>. "
             "(b) df = 27 \u2212 2 = <b>25</b>.")
    A("7.4", "(a) Smaller: $\\sqrt{n - 1}$ in the denominator roughly doubles, so $\\mathrm{SE}_b$ is about half as "
             "large. (b) Larger: $s$ in the numerator is larger. (c) Smaller: $s_x$ in the denominator is larger.")
    A("7.5", "(a) The actual highway mileages of the cars typically differ from the mileages predicted by the line "
             "by about <b>0.99 mpg</b>. (b) In repeated random samples of 12 car models, the sample slope typically "
             "differs from the true slope $\\beta$ by about <b>0.38 mpg per 1,000 lb</b>. (c) $t$ = "
             f"{fr('b - 0', '\\mathrm{SE}_b')} = {fr('-6.8029', '0.37906')} = \u221217.95. It tests $H_0$: "
             "$\\beta$ = 0 (no linear relationship) against $H_a$: $\\beta \\neq$ 0.")

    # ---------------- Checkpoint 8
    s.extend(ah("Checkpoint 8"))
    A("8.1", "(a) df = 13: <b>2.160</b>. (b) df = 23: <b>2.807</b>. (c) df = 38: table (df = 30) <b>1.697</b>; "
             "calculator invT(0.95, 38) = <b>1.686</b>.")
    A("8.2", "The interval is about the <b>mean</b> mpg of all cars of a given weight (the population slope), not "
             "about each single car. Also, the data come from an observational sample, so \u201clowers\u201d suggests "
             "cause and effect, which the data cannot show.")
    A("8.3", "(a) $t^*$ = 1.812: \u22126.8029 \u00b1 1.812(0.37906) = \u22126.8029 \u00b1 0.6869 = <b>(\u22127.490, "
             "\u22126.116)</b>. (b) $t^*$ = 3.169: \u22126.8029 \u00b1 1.2012 = <b>(\u22128.004, \u22125.602)</b>. "
             "(c) Widths: 1.374 (90%), 1.689 (95%), 2.402 (99%). Higher confidence needs a larger $t^*$, so the "
             "interval is wider.")
    A("8.4", "(a) Linear: the scatterplot is linear and the residual plot has no curve \u2713. Independent: 10 times "
             "are less than 10% of all summer evening times \u2713. Normal: the dotplot of residuals shows no strong "
             "skewness or outliers \u2713. Equal SD: about the same spread in the residual plot \u2713. Random: "
             "randomly chosen times \u2713. (b) df = 8, $t^*$ = 2.306: 0.78844 \u00b1 2.306(0.028383) = 0.78844 "
             "\u00b1 0.06545 = <b>(0.723, 0.854)</b>. We are 95% confident that for each 1\u00b0F increase in "
             "temperature, the mean number of chirps in 15 seconds increases by between 0.72 and 0.85.")
    A("8.5", f"(a) $b$ = {fr('0.12 + 0.58', 2)} = <b>0.35</b>; margin of error = {fr('0.58 - 0.12', 2)} = "
             f"<b>0.23</b>. (b) df = 18, $t^*$ = 2.101: $\\mathrm{{SE}}_b$ = {fr('0.23', '2.101')} = <b>0.1095</b>. "
             "(c) Yes. 0 is not in the 95% interval, so $\\beta$ = 0 is not plausible and a two-sided test at "
             "$\\alpha$ = 0.05 would reject $H_0$.")

    # ---------------- Checkpoint 9
    s.extend(ah("Checkpoint 9"))
    A("9.1", "(a) $H_0$: $\\beta$ = 0, $H_a$: $\\beta$ < 0, where $\\beta$ is the slope of the population regression "
             "line relating weekly grocery spending to distance for all households in the population. (b) $t$ = "
             f"{fr('-0.48', '0.20')} = \u22122.40, df = 20. Table: 2.40 is between 2.197 (0.02) and 2.528 (0.01): "
             "0.01 < P < 0.02; calculator tcdf(\u22121E99, \u22122.40, 20) = <b>0.0131</b>. 0.0131 < 0.05, so "
             "reject $H_0$: there is convincing evidence that mean spending is lower for households farther from a "
             "supermarket.")
    A("9.2", "(a) The slope is positive, in the direction of $H_a$: P = 0.084/2 = <b>0.042</b>. (b) The data go "
             "against this $H_a$: P = 1 \u2212 0.042 = <b>0.958</b>. (c) Only $H_a$: $\\beta$ > 0 (0.042 < 0.05).")
    A("9.3", "The value 0 is inside the 99% interval, so $\\beta$ = 0 is plausible at that level and the two-sided "
             "test at $\\alpha$ = 0.01 does not reject $H_0$. So the P-value is <b>greater than 0.01</b>.")
    A("9.4", "(a) t test (or interval) for the slope. (b) Chi-square test for goodness of fit. (c) Two-sample t "
             "test for $\\mu_1 - \\mu_2$. (d) Two-sample z-test for $p_1 - p_2$ (or a chi-square test for "
             "homogeneity). (e) Chi-square test for independence.")

    A("9.5", "(a) <b>State:</b> $H_0$: $\\beta$ = 0, $H_a$: $\\beta$ < 0, where $\\beta$ is the slope of the "
             "population regression line relating GPA to weekly TV hours for students at the college; $\\alpha$ = "
             "0.01. <b>Plan:</b> t test for the slope. Linear: linear scatterplot, no curve in the residual plot "
             "\u2713; Independent: 18 is less than 10% of the students \u2713; Normal: no strong skewness or outliers "
             "in the dotplot of residuals \u2713; Equal SD: similar spread \u2713; Random: random sample \u2713. "
             f"<b>Do:</b> $t$ = {fr('-0.055253', '0.0089806')} = \u22126.15, df = 16. The output P (0.000) is "
             "two-sided, so the one-sided P-value is less than 0.0005 (calculator 0.000007). <b>Conclude:</b> reject "
             "$H_0$. There is convincing evidence of a negative linear relationship between TV time and GPA. "
             "(b) $t^*$ = 2.120: \u22120.055253 \u00b1 2.120(0.0089806) = \u22120.055253 \u00b1 0.019039 = "
             "<b>(\u22120.0743, \u22120.0362)</b>. We are 95% confident that for each extra hour of TV per week, the "
             "mean GPA is between 0.036 and 0.074 lower. (c) No. This is an observational study; students who watch "
             "more TV may differ in other ways (for example, hours of work or study).")
    # ---------------- Mixed
    s.extend(ah("Mixed Practice"))
    A("M1", "<b>(B)</b> df = (3 \u2212 1)(4 \u2212 1) = 6.")
    A("M2", f"<b>(B)</b> {fr('100 \\times 60', 250)} = 24.")
    A("M3", "<b>(B)</b> Three separate samples, one variable: homogeneity.")
    A("M4", "<b>(E)</b> df = 18 \u2212 2 = 16, so $t^*$ = 2.120. (2.110 uses df = 17 and 2.101 uses df = 18.)")
    A("M5", "<b>(B)</b> The condition is about the expected counts.")
    A("M6", "<b>(B)</b> The output P-value is two-sided. The slope is positive, so the one-sided P-value is "
            "0.052/2 = 0.026 < 0.05.")
    A("M7", "(a) <b>State:</b> $H_0$: $p_W$ = 0.40, $p_B$ = 0.30, $p_C$ = 0.20, $p_K$ = 0.10, where these are the "
            "true proportions of all the district\u2019s students who walk, take the bus, come by car and bike; "
            "$H_a$: at least two of these proportions differ from the claim; $\\alpha$ = 0.05. <b>Plan:</b> "
            "chi-square test for goodness of fit. Random sample \u2713; 200 \u2264 0.10(6,500) = 650 \u2713; "
            "expected counts 80, 60, 40, 20, all at least 5 \u2713. <b>Do:</b> "
            f"$\\chi^2$ = {comp(60, 80)} + {comp(72, 60)} + {comp(50, 40)} + {comp(18, 20)} = 5.000 + 2.400 + "
            "2.500 + 0.200 = <b>10.10</b>, df = 3. Table: between 9.84 (0.02) and 11.34 (0.01): 0.01 < P < 0.02; "
            "calculator P = <b>0.0177</b>. <b>Conclude:</b> 0.0177 < 0.05, so reject $H_0$. There is convincing "
            "evidence that the district\u2019s claim is not correct. (b) <b>Walk</b> (5.000): only 60 students walk, "
            "but 80 were expected. More students than claimed take the bus (72 vs 60) or come by car (50 vs 40).")
    A("M8", "(a) <b>State:</b> $H_0$: the distribution of results is the same for the three formats; $H_a$: it is "
            "not the same; $\\alpha$ = 0.05. <b>Plan:</b> chi-square test for homogeneity; random assignment \u2713; "
            "expected counts 33.33, 40, 26.67 in every row, all at least 5 \u2713. <b>Do:</b> components: in person "
            "4.813, 0.900, 1.667; online 0.333, 0.000, 0.417; hybrid 2.613, 0.900, 0.417. $\\chi^2$ = <b>12.06</b>, "
            "df = 4. Table: between 11.67 (0.02) and 13.28 (0.01): 0.01 < P < 0.02; calculator P = <b>0.0169</b>. "
            "<b>Conclude:</b> reject $H_0$: there is convincing evidence that the distribution of results differs "
            "among the formats. (b) In person, A or B (46 observed, 33.33 expected) and Hybrid, A or B (24 vs "
            "33.33): in-person students got more A or B grades, and hybrid students fewer, than expected. "
            "(c) Yes. The students were randomly assigned to formats, so the format causes the difference, for "
            "students like these in this course.")
    A("M9", "(a) There is <b>one</b> random sample, and two categorical variables (grade and job) are recorded for "
            "each student. Homogeneity would need separate samples from each grade. (b) <b>State:</b> $H_0$: no "
            "association between grade and having a part-time job for students at the school; $H_a$: an association; "
            "$\\alpha$ = 0.01. <b>Plan:</b> independence; random sample \u2713; 400 is less than 10% of a large "
            "school (assumed) \u2713; expected counts (Job, No job): grade 9 36.68, 53.33; grade 10 42.79, 62.21; "
            "grade 11 41.16, 59.84; grade 12 42.38, 61.62, all at least 5 \u2713. <b>Do:</b> components: 4.381, "
            "3.013; 2.239, 1.540; 0.570, 0.392; 7.326, 5.038. $\\chi^2$ = <b>24.50</b>, df = 3. Table: 24.50 > "
            "17.73, so P < 0.0005; calculator P = 0.00002. <b>Conclude:</b> reject $H_0$; there is convincing "
            "evidence of an association between grade and having a part-time job. (c) The largest components are "
            "Grade 12, Job (60 observed, 42.38 expected) and Grade 9, Job (24 vs 36.68): older students are more "
            "likely, and younger students less likely, to have a job than independence would predict.")
    A("M10", "(a) Linear: the scatterplot is linear and the residual plot shows no curve \u2713. Independent: 16 is "
             "less than 10% of the students \u2713. Normal: the dotplot of residuals shows no strong skewness or "
             "outliers \u2713. Equal SD: about the same spread for all distances \u2713. Random: random sample "
             "\u2713. (b) For each extra kilometer from campus, the <b>predicted</b> commute time goes up by about "
             "3.41 minutes. (c) df = 14, $t^*$ = 2.145: 3.4061 \u00b1 2.145(0.16729) = 3.4061 \u00b1 0.3588 = "
             "<b>(3.047, 3.765)</b>. We are 95% confident that for each extra kilometer, the mean commute time "
             "increases by between 3.05 and 3.76 minutes, for students at this college. (d) 3 is <b>not</b> in the "
             "95% interval, so the claim is not plausible at that level. With 99%: $t^*$ = 2.977, 3.4061 \u00b1 0.4980 "
             "= (2.908, 3.904), which contains 3, so the claim is plausible at the 99% level.")
    A("M11", "(a) LinRegTTest: $\\hat{y}$ = 16.393 + 1.1429$x$, $s$ = 1.1180, $\\mathrm{SE}_b$ = 0.11294, $r^2$ "
              "= 94.5%. Residuals: 0.04, 0.75, \u22121.39, 1.32, \u22120.82, 0.89, \u22121.25, 0.46. The residual "
              "plot (Figure [[f_m11]]) shows no curve and similar spread; the residuals have no outliers or strong "
              "skewness; the amounts were randomly assigned. Conditions met. (b) <b>State:</b> $H_0$: $\\beta$ = 0, "
              "$H_a$: $\\beta$ > 0, where $\\beta$ is the slope of the true regression line relating mean height to "
              "the amount of fertilizer for plants like these; $\\alpha$ = 0.01. <b>Plan:</b> t test for the slope; "
              f"conditions from (a). <b>Do:</b> $t$ = {fr('1.1429', '0.11294')} = 10.12, df = 6, P = "
              "<b>0.00003</b> (table: P < 0.0005). <b>Conclude:</b> reject $H_0$. Because the fertilizer amounts "
              "were randomly assigned, there is convincing evidence that more fertilizer <b>increases</b> the mean "
              "height of plants like these. (c) $t^*$ = 2.447: 1.1429 \u00b1 2.447(0.11294) = 1.1429 \u00b1 0.2764 "
              "= <b>(0.867, 1.419)</b>. We are 95% confident that each extra gram of fertilizer increases the mean "
              "height by between 0.87 and 1.42 cm.")
    s.append(figure(F("m11_ans"), "Problem M11: scatterplot with line, residual plot and dotplot of the residuals.",
             width=TEXT_W * 0.7, key="f_m11"))
    A("M12", "(a) Column totals 45, 40, 15, 8; row totals 50 and 58; table total 108. The expected counts for "
             f"\u201cVery unsatisfied\u201d are {fr('50 \\times 8', 108)} = <b>3.70</b> and {fr('58 \\times 8', 108)} "
             "= <b>4.30</b>, both less than 5, so the condition is not met. (b) Combined table: Branch A 18, 22, "
             "10; Branch B 27, 18, 13. <b>State:</b> $H_0$: the distribution of ratings is the same at the two "
             "branches; $H_a$: it is not the same; $\\alpha$ = 0.05. <b>Plan:</b> homogeneity; independent random "
             "samples \u2713; less than 10% of each branch\u2019s customers \u2713; expected counts 20.83, 18.52, "
             "10.65 and 24.17, 21.48, 12.35, all at least 5 \u2713. <b>Do:</b> $\\chi^2$ = <b>2.01</b>, df = 2. "
             "Table: 2.01 < 2.77, so P > 0.25; calculator P = <b>0.366</b>. <b>Conclude:</b> fail to reject $H_0$. "
             "There is not convincing evidence that the distribution of ratings differs at the two branches. "
             "(c) The table now has 3 columns instead of 4, so df = (2 \u2212 1)(3 \u2212 1) = 2 instead of 3.")
    return s


# ------------------------------------------------------------------ tables
TAILS = [.25, .20, .15, .10, .05, .025, .02, .01, .005, .0025, .001, .0005]
TLAB = (".25", ".20", ".15", ".10", ".05", ".025", ".02", ".01", ".005", ".0025", ".001", ".0005")
CONF = ["50%", "60%", "70%", "80%", "90%", "95%", "96%", "98%", "99%", "99.5%", "99.8%", "99.9%"]
DFS = list(range(1, 31)) + [40, 50, 60, 80, 100, 1000, None]
CDFS = list(range(1, 31)) + [40, 50, 60, 80, 100]


def _grid_table(rows, n_body):
    cw = (TEXT_W - 30) / 12.6
    t = Table(rows, colWidths=[cw * 1.5] + [cw] * 12, hAlign="CENTER", repeatRows=1)
    cmds = [("GRID", (0, 0), (-1, -1), 0.4, GRID), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 1.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
            ("LEFTPADDING", (0, 0), (-1, -1), 1), ("RIGHTPADDING", (0, 0), (-1, -1), 1),
            ("BACKGROUND", (0, 0), (-1, 0), NAVY), ("BACKGROUND", (0, 1), (0, n_body), LIGHTBLUE)]
    for i in range(1, n_body + 1):
        if (i - 1) % 5 == 4:
            cmds.append(("LINEBELOW", (0, i), (-1, i), 1.0, NAVY))
    return t, cmds


def chitable():
    s = [PageBreak(), Marker("ct"), Paragraph("Table: Chi-Square Distribution Critical Values", h_part),
         P("Each entry is the value $\\chi^{2*}$ with the given <b>upper-tail probability</b> $p$ to its right, "
           "under the chi-square curve with the given df. A chi-square P-value is always an upper-tail area.")]
    hs = ParagraphStyle("cth", fontName="Sans-Bold", fontSize=7.8, leading=9.5, alignment=TA_CENTER,
                        textColor=colors.white)
    cs = ParagraphStyle("ctc", fontName="Serif", fontSize=8.2, leading=9.6, alignment=TA_CENTER)
    csb = ParagraphStyle("ctcb", parent=cs, fontName="Serif-Bold")
    rows = [[Paragraph("df", hs)] + [Paragraph(lab, hs) for lab in TLAB]]
    for df in CDFS:
        vals = [_st.chi2.isf(p, df) for p in TAILS]
        rows.append([Paragraph(str(df), csb)] + [Paragraph(f"{v:.2f}", cs) for v in vals])
    t, cmds = _grid_table(rows, len(rows) - 1)
    t.setStyle(TableStyle(cmds))
    s += [Spacer(1, 2), t, Spacer(1, 6),
          P("<b>Example.</b> For $\\chi^2$ = 5.86 with df = 4, the row df = 4 shows 5.39 ($p$ = 0.25) and 5.99 "
            "($p$ = 0.20), so 0.20 < P-value < 0.25. If $\\chi^2$ is smaller than the first entry of its row, "
            "P-value > 0.25; if it is larger than the last entry, P-value < 0.0005. The critical value for a test "
            "at $\\alpha$ = 0.05 with df = 3 is 7.81.", small)]
    return s


def ttable():
    s = [PageBreak(), Marker("tt"), Paragraph("Table: t Distribution Critical Values", h_part),
         P("Each entry is the value $t^*$ with the given <b>upper-tail probability</b> $p$ to its right, under the "
           "$t$ curve with the given df. The bottom of each column also shows the confidence level $C$ that uses "
           "this $t^*$ (the middle area). If df is not in the table, use the next smaller df. The last row "
           "($\\infty$) gives the $z^*$ values. For the slope, df = $n$ \u2212 2.")]
    hs = ParagraphStyle("tth", fontName="Sans-Bold", fontSize=7.8, leading=9.5, alignment=TA_CENTER,
                        textColor=colors.white)
    cs = ParagraphStyle("ttc", fontName="Serif", fontSize=8.2, leading=9.6, alignment=TA_CENTER)
    csb = ParagraphStyle("ttcb", parent=cs, fontName="Serif-Bold")
    rows = [[Paragraph("df", hs)] + [Paragraph(lab, hs) for lab in TLAB]]
    for df in DFS:
        lab = "\u221e" if df is None else str(df)
        vals = [_st.norm.ppf(1 - p) if df is None else _st.t.ppf(1 - p, df) for p in TAILS]
        rows.append([Paragraph(lab, csb)] + [Paragraph(f"{v:.3f}", cs) for v in vals])
    rows.append([Paragraph("C", hs)] + [Paragraph(c, hs) for c in CONF])
    t, cmds = _grid_table(rows, len(rows) - 2)
    cmds.append(("BACKGROUND", (0, -1), (-1, -1), NAVY))
    t.setStyle(TableStyle(cmds))
    s += [Spacer(1, 2), t, Spacer(1, 6),
          P("<b>Example.</b> For a 95% interval for a slope with $n$ = 16, df = 14: go to the row df = 14 and the "
            "column with $p$ = 0.025 (C = 95%): $t^*$ = 2.145. For a P-value, find where your $t$ falls in the row "
            "for df; the P-value is between the two $p$ values at the top of those columns (double them for a "
            "two-sided test).", small)]
    return s
