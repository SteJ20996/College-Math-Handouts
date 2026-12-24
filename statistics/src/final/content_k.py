"""Answer key (Section I), scoring guide (Section II) and credits."""
from common import *
import numpy as np
import fdata as D

KEY = [
    ("1", "C", "1", "Weight is measured, so it can take any value in a range (continuous). Visits is quantitative but "
                    "discrete (a count). Breed, vaccinated and age group are categorical."),
    ("2", "E", "1", "The median is resistant: one very large value moves the middle position by only half a "
                    "place. The mean, SD, range and maximum are all pulled up."),
    ("3", "B", "4", "Whole groups (neighborhoods) are chosen at random and everyone in them is surveyed: a cluster "
                    "sample."),
    ("4", "D", "2", "Lower times are better. Ana: $z=\\dfrac{24.0-27.5}{2.5}=-1.40$. Ben: "
                    "$z=\\dfrac{26.2-31.0}{4.0}=-1.20$. Ana is farther below the mean of her event."),
    ("5", "A", "5", "$P(\\mathrm{sport}\\,|\\,\\mathrm{music})=\\dfrac{P(\\mathrm{sport\\ and\\ music})}"
                    "{P(\\mathrm{music})}=\\dfrac{0.09}{0.25}=0.36$."),
    ("6", "C", "3", "The data cover 70\u00b0F to 100\u00b0F, so x = 0 is far outside the data (extrapolation); "
                    "the intercept is only a starting value for the line. Predictions are not exact."),
    ("7", "B", "4", "Random sampling lets us generalize the association to students at this school, but this is an "
                    "observational study, so it cannot show cause and effect."),
    ("8", "E", "3", f"r = \u2212{abs(D.R_STATE):.3f}: negative and moderately strong. r is not a slope, does not "
                    f"show cause, and does not change when the units of a variable change."),
    ("9", "D", "2", "Charge = 40 + 25 \u00d7 hours. Mean: 40 + 25(1.6) = \\$80. SD: 25(0.5) = \\$12.50; adding "
                    "\\$40 does not change the spread."),
    ("10", "A", "1", "Removing a very large value makes the mean and the SD smaller (it was far from the mean). The "
                     "median moves at most half a position."),
    ("11", "E", "5", "P(long | casual) = 40/160 = 0.25 but P(long) = 70/400 = 0.175. The probabilities differ, so "
                     "the events are not independent."),
    ("12", "B", "4", "Double blinding keeps the subjects' and the raters' expectations from affecting the response "
                     "differently in the two groups."),
    ("13", "C", "6", "Binomial: $\\mu=np=150(0.04)=6$; $\\sigma=\\sqrt{150(0.04)(0.96)}=\\sqrt{5.76}=2.4$."),
    ("14", "A", "8", "The P-value is the probability, computed assuming H<sub>0</sub> is true, of a result as "
                     "extreme as or more extreme than the one observed."),
    ("15", "D", "7", "The SD of $\\bar{x}$ is $\\dfrac{\\sigma}{\\sqrt{n}}$. To make it one-third as large (0.6 to "
                     "0.2), $n$ must be 9 times as large: 9 \u00d7 36 = 324. Check: $\\dfrac{3.6}{\\sqrt{324}}="
                     "\\dfrac{3.6}{18}=0.2$."),
    ("16", "B", "2", "$z=\\dfrac{16.3-17.2}{0.6}=-1.50$; Table A: 0.0668."),
    ("17", "E", "6", "Mean 34 \u2212 9 = 25. Variances add, even for a difference: "
                     "$\\sqrt{4^2+2^2}=\\sqrt{20}=4.47$."),
    ("18", "A", "6", "Net gains: \\$8 (p = 0.15), \\$1 (p = 0.10), \u2212\\$2 (p = 0.75). Expected net gain = "
                     "8(0.15) + 1(0.10) \u2212 2(0.75) = \u22120.20, or 10(0.15) + 3(0.10) \u2212 2 = \u22120.20."),
    ("19", "C", "9", "df = 25 \u2212 1 = 24. In row 24, 2.30 is between 2.172 (p = 0.02) and 2.492 (p = 0.01). "
                     "The test is one-sided, so 0.01 < P-value < 0.02."),
    ("20", "D", "8", "Pooled proportion $=\\dfrac{48+30}{120+100}=\\dfrac{78}{220}=0.355$&nbsp;(not the average of "
                     "0.40 and 0.30, because the group sizes differ)."),
    ("21", "B", "9", "With n = 12 (less than 30) the sample data must show no strong skewness or outliers; a clear "
                     "outlier means t procedures may not be reliable."),
    ("22", "A", "10", "Expected $=\\dfrac{(120)(90)}{360}=30$; df = (3 \u2212 1)(4 \u2212 1) = 6."),
    ("23", "E", "7", "Mean of $\\hat{p}_A-\\hat{p}_B$ = 0.10; SD $=\\sqrt{\\dfrac{0.45(0.55)}{300}+"
                     "\\dfrac{0.35(0.65)}{300}}=0.0398$; $z=\\dfrac{0.15-0.10}{0.0398}=1.26$; area to the right = "
                     "1 \u2212 0.8962 = 0.1038. (Large Counts: 135, 165, 105 and 195 are all at least 10.)"),
    ("24", "C", "10", "b \u00b1 t* SE_b with df = 20 \u2212 2 = 18 and t* = 2.101 (Table B, 95%). SE_b is the "
                      "SE Coef of Elevation, 0.0011; the interval is (\u22120.0075, \u22120.0029) \u00b0C per meter."),
    ("25", "D", "5", "P(late) = 0.5(0.02) + 0.3(0.05) + 0.2(0.10) = 0.045; "
                     "$P(C\\,|\\,\\mathrm{late})=\\dfrac{0.020}{0.045}=0.444$."),
]


def ah(t):
    return Paragraph(t, ParagraphStyle("ah", parent=h_sec, spaceBefore=10))


KS = ParagraphStyle("ks", parent=body, fontSize=10.5, leading=14, leftIndent=25, spaceAfter=3)


def k(t):
    return RP(t, KS)


def rub(lines):
    """Scoring box: list of (points, text)."""
    data = []
    st = ParagraphStyle("rb", parent=body, fontSize=9.6, leading=12.4, spaceAfter=0)
    sth = ParagraphStyle("rbh", parent=st, fontName="Sans-Bold", fontSize=9, textColor=colors.white)
    data.append([Paragraph("Points", sth), Paragraph("What earns the points (key phrases a grader looks for)", sth)])
    for pts, txt in lines:
        data.append([Paragraph(pts, ParagraphStyle("rbp", parent=st, alignment=TA_CENTER)), RP(txt, st)])
    t = Table(data, colWidths=[46, TEXT_W - 52], hAlign="CENTER")
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, GRID), ("BACKGROUND", (0, 0), (-1, 0), GREEN),
                           ("BACKGROUND", (0, 1), (-1, -1), LIGHTGREEN), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("TOPPADDING", (0, 0), (-1, -1), 2.2), ("BOTTOMPADDING", (0, 0), (-1, -1), 3.2)]))
    kt = KeepTogether([Spacer(1, 2), t, Spacer(1, 7)])
    kt._is_rub = True
    return kt


def join_rubrics(items):
    """Keep each rubric box on the same page as the solution paragraph right above it."""
    out = []
    for it in items:
        if getattr(it, "_is_rub", False) and out and isinstance(out[-1], Paragraph):
            prev = out.pop()
            out.append(KeepTogether([prev] + list(it._content)))
        else:
            out.append(it)
    return out


def section_key():
    s = [PageBreak(), Marker("k1"), Paragraph("Answer Key: Section I", h_part),
         P("Each correct answer earns 2 points (50 points in all). The column \u201cHandout\u201d shows where the "
           "topic is taught.")]
    rows = [["Q", "Answer", "Handout", "Q", "Answer", "Handout", "Q", "Answer", "Handout"]]
    for i in range(9):
        r = []
        for j in range(3):
            idx = i + 9 * j
            if idx < 25:
                q, a, h, _ = KEY[idx]
                r += [q, f"<b>{a}</b>", h]
            else:
                r += ["", "", ""]
        rows.append(r)
    s.append(table(rows, col_widths=[30, 48, 52] * 3, zebra=True))
    s.append(sec("Short explanations"))
    st = ParagraphStyle("kx", parent=body, fontSize=10.3, leading=13.8, leftIndent=25, firstLineIndent=-25,
                        spaceAfter=3)
    for q, a, h, why in KEY:
        s.append(RP(f"<b>{q}. ({a})</b>&nbsp;&nbsp;{why}", st))
    cnt = {L: sum(1 for x in KEY if x[1] == L) for L in "ABCDE"}
    s.append(Spacer(1, 4))
    s.append(P("Topic coverage in Section I: Handout 1 (one-variable data) Q1, 2, 10; Handout 2 (z-scores and "
               "normal) Q4, 9, 16; Handout 3 (regression) Q6, 8; Handout 4 (collecting data) Q3, 7, 12; Handout 5 "
               "(probability) Q5, 11, 25; Handout 6 (random variables) Q13, 17, 18; Handout 7 (sampling "
               "distributions) Q15, 23; Handout 8 (proportions) Q14, 20; Handout 9 (means) Q19, 21; Handout 10 "
               "(chi-square and slope) Q22, 24. Each letter A to E is the answer " + str(cnt["A"]) + " times.", small))
    return s


def scoring():
    a5, b5 = D.fivenum(D.CO2_A), D.fivenum(D.CO2_B)
    am, asd = np.mean(D.CO2_A), np.std(D.CO2_A, ddof=1)
    bm, bsd = np.mean(D.CO2_B), np.std(D.CO2_B, ddof=1)
    biqr, aiqr = b5[3] - b5[1], a5[3] - a5[1]
    zb = (2.91 - round(bm, 3)) / round(bsd, 3)
    s = [CondPageBreak(120), Marker("k2"), Paragraph("Scoring Guide: Section II", h_part),
         P("Each part is scored <b>E</b> (essentially correct: all its points), <b>P</b> (partially correct: the "
           "points listed for the parts that are right) or <b>I</b> (incorrect: 0). Points are listed for each "
           "piece of a part. Answers must be in context where the question asks for it. Accept answers that "
           "differ from the key only by rounding."),
         box(None, ["Total for Section II: Q1 (9) + Q2 (9) + Q3 (9) + Q4 (9) + Q5 (14) = 50 points."], "key")]
    # ---------------------------------------------------------------- Q1
    s += [ah("Question 1 (9 points): Carbon dioxide at Mauna Loa"),
          k(f"<b>(a)</b> <i>Center:</i> the typical yearly increase was larger in 1981\u20132000 (median "
            f"{b5[2]:g} ppm) than in 1961\u20131980 (median {a5[2]:g} ppm); the means show the same ({bm:.3f} vs "
            f"{am:.3f} ppm). <i>Variability:</i> the middle half of the increases is less spread out in "
            f"1981\u20132000 (IQR {biqr:.2f} vs {aiqr:.3f} ppm), although the range is larger "
            f"({b5[4] - b5[0]:.2f} vs {a5[4] - a5[0]:.2f} ppm) because of 1998; the SDs are similar "
            f"({bsd:.3f} vs {asd:.3f}). <i>Shape and outliers:</i> 1961\u20131980 is skewed to the right with no "
            f"outliers; 1981\u20132000 is roughly symmetric apart from one high outlier (1998)."),
          rub([("1", "Compares centers with a comparing word (larger, greater) and values, in context (yearly "
                     "increase in CO\u2082)."),
               ("1", "Compares variability (IQR, range or SD) with a comparing word. Either \u201cIQR smaller in "
                     "1981\u20132000\u201d or \u201cabout the same SD\u201d is fine if supported."),
               ("1", "Describes shape and/or outliers of <b>both</b> distributions (right skew for 1961\u20131980; "
                     "an outlier in 1981\u20132000).")]),
          k(f"<b>(b)</b> IQR = {b5[3]:g} \u2212 {b5[1]:g} = {biqr:.2f}. Upper fence = {b5[3]:g} + 1.5({biqr:.2f}) "
            f"= {b5[3] + 1.5 * biqr:.2f} ppm. Because 2.91 > {b5[3] + 1.5 * biqr:.2f}, the 1998 increase is an "
            f"outlier."),
          rub([("1", "Correct IQR and upper fence (Q3 + 1.5 \u00d7 IQR = 2.70)."),
               ("1", "Compares 2.91 with the fence and concludes it is an outlier.")]),
          k(f"<b>(c)</b> $z=\\dfrac{{2.91-{bm:.3f}}}{{{bsd:.3f}}}$ = {zb:.2f}. The 1998 increase was about "
            f"{zb:.2f} standard deviations above the mean yearly increase for 1981\u20132000."),
          rub([("1", f"Correct z \u2248 {zb:.2f} with work shown."),
               ("1", "Interpretation: number of standard deviations, above the mean, in context of the "
                     "1981\u20132000 yearly increases.")]),
          k(f"<b>(d)</b> The median. The 1961\u20131980 distribution is skewed to the right: the mean ({am:.3f}) is "
            f"greater than the median ({a5[2]:g}), the distance from the median to Q3 ({a5[3] - a5[2]:.2f}) is "
            f"larger than from Q1 to the median ({a5[2] - a5[1]:.3f}), and the right whisker is longer. The mean is "
            f"pulled toward the long right tail, while the median is resistant."),
          rub([("1", "Chooses the median because the distribution is skewed (right)."),
               ("1", "Supports the skew with given values or the boxplot, and/or says the mean is pulled toward "
                     "the tail. Choosing the mean earns 0 for this part.")])]
    # ---------------------------------------------------------------- Q2
    s += [ah("Question 2 (9 points): A dental clinic"),
          k("<b>(a)</b> A convenience sample. The patients in the waiting room on one Monday morning may differ from "
            "all patients. For example, patients who have just waited may be less satisfied than usual, so the "
            "estimate would be <b>too low</b>; or patients who come on weekday mornings (such as retired adults, and "
            "few school children) may feel differently from the rest. Any sensible reason that names a direction "
            "earns credit."),
          rub([("1", "Names a convenience sample."),
               ("1", "Explains how the patients in the sample differ from all patients, and links it to a "
                     "direction (too high or too low).")]),
          k("<b>(b)</b> Make two lists (strata): adult patients and child patients. Number the adults 1 to 6,000 and "
            "use a random number generator to choose 400 different numbers (skip repeats). Number the children 1 to "
            "1,500 and choose 100 different numbers the same way. Survey the 500 chosen patients. <i>Reason:</i> "
            "adults and children (and their parents) are likely to differ in how satisfied they are, because they "
            "get different kinds of care, so stratifying gives a more precise estimate than an SRS. It also "
            "guarantees that both age groups are represented in the planned numbers."),
          rub([("1", "Separates the patients into the strata adults and children."),
               ("1", "Random selection inside each stratum with labels, a random method, no repeats and the "
                     "correct sizes (400 and 100)."),
               ("1", "A reason tied to the context: satisfaction likely differs by age group (more precise "
                     "estimate), or both groups are sure to be represented.")]),
          k("<b>(c)</b> Number the 600 appointments 1 to 600. Use a random number generator to pick integers from 1 "
            "to 600, ignoring repeats, until 300 different appointments are chosen. Those patients get a text "
            "message; the other 300 get a phone call. (Equivalent: 600 equal slips, 300 marked \u201ctext\u201d, "
            "mixed well and drawn one per appointment.)"),
          rub([("1", "A random method with labels that can be carried out."),
               ("1", "Exactly 300 per group, and says which group gets which reminder.")]),
          k("<b>(d)</b> Adult and child appointments are likely to be kept at different rates no matter which "
            "reminder is used (for example, a parent arranges a child's visit around school). In a block design the "
            "two reminders are compared inside each block, so this difference between age groups does not add to "
            "the variation in the comparison. The estimate of the difference between text and phone call is more "
            "precise, so a real difference is easier to detect. It also makes sure each reminder goes to the same "
            "number of child appointments (60 and 60)."),
          rub([("1", "Explains that age group is likely related to the response (arriving for the appointment)."),
               ("1", "Explains that blocking removes this source of variation from the comparison (more precise "
                     "comparison of the two reminder methods).")])]
    # ---------------------------------------------------------------- Q3
    p0, p1, p2 = (D.stats.binom.pmf(k_, 12, 0.15) for k_ in range(3))
    s += [ah("Question 3 (9 points): Orders at a taco truck"),
          k(f"<b>(a)</b> $\\mu_X$ = 1(0.35) + 2(0.30) + 3(0.20) + 4(0.15) = {D.T_MU:.2f} tacos. "
            f"$\\sigma_X^2$ = (1 \u2212 2.15)\u00b2(0.35) + (2 \u2212 2.15)\u00b2(0.30) + (3 \u2212 2.15)\u00b2(0.20) "
            f"+ (4 \u2212 2.15)\u00b2(0.15) = {D.T_VAR:.4f}, so $\\sigma_X$ = {D.T_SD:.3f} tacos."),
          rub([("1", "Correct mean 2.15 with work."), ("1", "Correct SD \u2248 1.062 with work (not the variance).")]),
          k(f"<b>(b)</b> $\\mu_Y$ = 3.50(2.15) + 1.00 = \\${D.Y_MU:.3f} \u2248 \\${D.Y_MU:.2f}. "
            f"$\\sigma_Y$ = 3.50({D.T_SD:.3f}) = \\${D.Y_SD:.3f}. The \\$1.00 fee shifts the mean but does not "
            f"change the spread."),
          rub([("1", "Correct mean of Y."), ("1", "Correct SD of Y: multiplies by 3.50 and does not add the fee.")]),
          k(f"<b>(c)</b> Let $W$ = number of 4-taco orders among 12 orders. $W$ is binomial with $n$ = 12 and $p$ = "
            f"0.15 (fixed number of independent orders; each is a 4-taco order with the same probability). "
            f"P($W$ \u2265 3) = 1 \u2212 [P(0) + P(1) + P(2)] = 1 \u2212 ({p0:.4f} + {p1:.4f} + {p2:.4f}) = "
            f"{D.BIN:.4f}. Calculator: 1 \u2212 binomcdf(12, 0.15, 2) = {D.BIN:.4f}."),
          rub([("1", "Identifies a binomial distribution with n = 12 and p = 0.15."),
               ("1", "Correct setup: 1 \u2212 P(W \u2264 2) (not 1 \u2212 P(W \u2264 3))."),
               ("1", "Correct answer \u2248 0.264. Calculator syntax alone, with the inputs labeled, earns this "
                     "point.")]),
          k(f"<b>(d)</b> Let $T$ = $Y_1$ + $Y_2$. $\\mu_T$ = 8.525 + 8.525 = \\${D.TWO_MU:.2f}. Because the orders "
            f"are independent, the variances add: $\\sigma_T=\\sqrt{{3.716^2+3.716^2}}$ = "
            f"\\${D.TWO_SD:.3f}."),
          rub([("1", "Correct mean \\$17.05."),
               ("1", "Correct SD \u2248 \\$5.256 using variances, <b>and</b> states that the two orders are "
                     "independent. 2(3.716) = 7.43 earns 0 for this point.")])]
    # ---------------------------------------------------------------- Q4
    lo_w = D.PM - D.QM - D.stats.t.ppf(0.975, D.BAT_DF_W) * D.BAT_SE
    hi_w = D.PM - D.QM + D.stats.t.ppf(0.975, D.BAT_DF_W) * D.BAT_SE
    s += [ah("Question 4 (9 points): Paint drying times"),
          k("<b>(a) State.</b> $\\mu_P$ = true mean drying time (hours) of all Brand P exterior paint in the "
            "chain's stock under these test conditions; $\\mu_Q$ = the same for all Brand Q paint. $H_0$: $\\mu_P-\\mu_Q$ = 0; $H_a$: $\\mu_P-\\mu_Q$ "
            "\u2260 0; \u03b1 = 0.05."),
          k("<b>Plan.</b> Two-sample t-test for $\\mu_P-\\mu_Q$. <i>Random:</i> independent random samples of cans "
            "from each brand. <i>10%:</i> 10 cans are less than 10% of all cans of each brand in the stock. <i>Normal:</i> the "
            "samples are small (10 &lt; 30), but the dotplots show no strong skewness and no outliers for either "
            "brand, so a t procedure is reasonable."),
          k(f"<b>Do.</b> $t$ = {fr('7.44-6.79', '\\sqrt{\\dfrac{0.462^2}{10}+\\dfrac{0.438^2}{10}}')} = "
            f"{fr('0.65', f'{D.BAT_SE:.4f}')} = {D.BAT_T:.2f}. Calculator: df = {D.BAT_DF_W:.2f}, "
            f"P-value = {D.BAT_P2:.4f}. With the table and df = 9: t = 3.23 is between 2.821 (p = 0.01) and 3.250 "
            f"(p = 0.005), so 0.01 &lt; P-value &lt; 0.02 (calculator with df 9: {D.BAT_P2_CONS:.4f})."),
          k(f"<b>Conclude.</b> Because the P-value ({D.BAT_P2:.4f}) is less than \u03b1 = 0.05, we reject $H_0$. "
            f"There is convincing evidence that the mean drying time of all Brand P paint differs from the mean "
            f"drying time of all Brand Q paint (the data suggest Brand P takes longer to dry)."),
          rub([("1", "Correct two-sided hypotheses about a difference of population means."),
               ("1", "Parameters defined in context (true mean drying time of all paint of each brand)."),
               ("1", "Names the two-sample t-test (or gives the correct formula)."),
               ("1", "Checks Random, 10% and Normal (refers to the graphs because n &lt; 30)."),
               ("1", "Correct test statistic t \u2248 3.23."),
               ("1", "P-value consistent with t and df (0.0047 with calculator df, or between 0.01 and 0.02 with "
                     "df = 9)."),
               ("1", "Decision based on P-value vs \u03b1 and a conclusion in context about the population means, "
                     "without saying H<sub>0</sub> is proven false or the alternative is proven.")]),
          k(f"<b>(b)</b> The test statistic is the same, t = {D.BAT_T:.2f}, and the data are in the direction of "
            f"$H_a$ (Brand P's sample mean is larger), so the one-sided P-value is half the two-sided one: "
            f"$\\dfrac{{{D.BAT_P2:.4f}}}{{2}}$ = {D.BAT_P2 / 2:.4f} (table with df 9: between 0.005 and 0.01). The conclusion does "
            f"not change: {D.BAT_P2 / 2:.4f} < 0.05, so we reject $H_0$ and there is convincing evidence that the "
            f"mean drying time of Brand P paint is greater than that of Brand Q paint."),
          rub([("1", "One-sided P-value is half the two-sided P-value (about 0.0023), because the data point the "
                     "same way as H<sub>a</sub>."),
               ("1", "The conclusion does not change (still reject at \u03b1 = 0.05), stated in context for the "
                     "one-sided alternative.")])]
    # ---------------------------------------------------------------- Q5
    ssd = sum((v - 10) ** 2 for v in D.CNTS)
    t15 = (D.stats.chi2.isf(0.02, 15), D.stats.chi2.isf(0.01, 15))
    s += [ah("Question 5 (14 points): Investigative task: are the plants clumped?"),
          k("<b>(a) State.</b> $p$ = the probability that a milkweed plant in this meadow is in the north half. $H_0$: $p$ = 0.5; $H_a$: $p$ \u2260 0.5; \u03b1 = 0.05."),
          k("<b>Plan.</b> One-sample z-test for a proportion. The positions are treated as independent (given). "
            "Large Counts: $np_0$ = 160(0.5) = 80 and $n(1-p_0)$ = 80 are both at least 10."),
          k(f"<b>Do.</b> $\\hat{{p}}$ = 86/160 = {D.H_PHAT:.4f}. $z$ = "
            f"{fr('0.5375-0.5', '\\sqrt{\\dfrac{0.5(0.5)}{160}}')} = {fr('0.0375', '0.03953')} = {D.H_Z:.2f}. "
            f"P-value = 2P($Z$ \u2265 0.95) = 2(1 \u2212 0.8289) = 2(0.1711) = 0.3422 (calculator "
            f"{D.H_P:.4f})."),
          k("<b>Conclude.</b> Because the P-value is greater than 0.05, we fail to reject $H_0$. There is not "
            "convincing evidence that the plants are divided unequally between the north and south halves of the "
            "meadow."),
          rub([("1", "Correct hypotheses about the proportion of plants in the north half (p = 0.5 vs p \u2260 0.5)."),
               ("1", "Names the one-sample z-test for a proportion and checks Large Counts (80 \u2265 10)."),
               ("1", "Correct z \u2248 0.95 (with p\u0302 = 0.5375)."),
               ("1", "Correct two-sided P-value \u2248 0.34. A one-sided P-value (0.17) loses this point."),
               ("1", "Conclusion in context linked to P-value vs \u03b1; does not \u201caccept\u201d H<sub>0</sub>. "
                     "(A chi-square goodness-of-fit test with two categories, \u03c7\u00b2 = 0.90, df = 1, "
                     "P = 0.34, also earns full credit.)")]),
          k(f"<b>(b)</b> Mean $\\bar{{x}}=\\dfrac{{160}}{{16}}$ = {D.C_MEAN:g}. The squared deviations from 10 add to "
            f"{ssd}, so $s^2=\\dfrac{{{ssd}}}{{15}}$ = {D.C_VAR:.2f}, and $R=\\dfrac{{{D.C_VAR:.2f}}}{{10}}$ = "
            f"{D.R_OBS:.2f}."),
          rub([("1", "Correct mean 10 and variance \u2248 19.87 (dividing by n \u2212 1 = 15)."),
               ("1", "Correct R \u2248 1.99. (Using n = 16 gives R = 1.86; give this point if the rest is "
                     "consistent.)")]),
          k("<b>(c)</b> In the dotplot, 2 of the 200 simulated values of $R$ are at least 1.99 (the dots near 2.05 and "
            "2.15). Estimated P-value \u2248 2/200 = 0.01. If the plants were scattered at random, a value of $R$ as "
            "large as 1.99 would happen only about 1% of the time. This is small (less than 0.05), so there is "
            "convincing evidence that the milkweed plants grow in clumps: the plot counts vary more than random "
            "scattering would produce."),
          rub([("1", "Counts the simulated values at or above the observed R (2 of 200; accept 1 to 3)."),
               ("1", "Estimated P-value \u2248 0.01 (consistent with the count)."),
               ("1", "Conclusion in context with reasoning: a value this large is unlikely if plants are scattered "
                     "at random, so there is convincing evidence of clumping (R larger than expected).")]),
          k("<b>(d)</b> A half adds eight plots, so crowded plots and nearly empty plots inside the same half balance "
            "out. For example, the north half has plots with 19 and 15 plants but also plots with 6 and 8; the south "
            "half has 16 and 14 next to 3 and 4. Each half ends up close to 80 (86 and 74). The clumps are about the "
            "size of one plot (10 m), so they show up in the variation among plots (part c) but mostly disappear in "
            "the totals for the halves (part a)."),
          rub([("1", "Explains that combining plots into halves hides (averages out) variation at the smaller "
                     "scale."),
               ("1", "Uses specific plot counts (for example 3 and 16 in the south half) to support it.")]),
          k(f"<b>(e)</b> Each plot has expected count $\\dfrac{{160}}{{16}}$ = 10, so "
            f"$\\chi^2=\\sum\\dfrac{{(O-10)^2}}{{10}}$. Because $\\bar{{x}}$ = 10, "
            f"$s^2=\\dfrac{{\\sum(O-10)^2}}{{15}}$, so $\\sum(O-10)^2=15s^2$ and "
            f"$\\chi^2=\\dfrac{{15s^2}}{{10}}=\\dfrac{{15s^2}}{{\\bar{{x}}}}=15R$. Here "
            f"$\\chi^2=\\dfrac{{{ssd}}}{{10}}$ = {D.CHI16:.1f} "
            f"= 15({D.R_OBS:.3f}). With df = 16 \u2212 1 = 15, Table C gives {t15[0]:.2f} (p = 0.02) &lt; "
            f"{D.CHI16:.1f} &lt; {t15[1]:.2f} (p = 0.01), so 0.01 &lt; P-value &lt; 0.02 (calculator "
            f"{D.P16:.4f}). This agrees with the simulation estimate of about 0.01: both give convincing evidence "
            f"of clumping."),
          rub([("1", "Shows why \u03c7\u00b2 = 15R (uses mean 10 and the variance formula), or computes both "
                     "29.8 and 15 \u00d7 1.987 = 29.8."),
               ("1", "Correct df = 15, P-value between 0.01 and 0.02, and says it agrees with part (c).")])]
    return join_rubrics(s)


CB = ParagraphStyle("cb", parent=bullet, fontSize=9.6, leading=12.4, spaceAfter=2)


def bullets_s(lines):
    return [RP("\u2022&nbsp;&nbsp;" + l, CB) for l in lines]


def credits():
    s = [CondPageBreak(150), Marker("cr"), Paragraph("Data Sources and Image Credits", h_part), sec("Real data")]
    s = s
    s += bullets_s([
        "<b>Section II, Question 1 (CO\u2082 at Mauna Loa).</b> Keeling, C. D. and T. P. Whorf (2004). Atmospheric "
        "CO\u2082 concentrations derived from flask air samples at sites in the SIO network. In <i>Trends: A "
        "Compendium of Data on Global Change</i>. Carbon Dioxide Information Analysis Center, Oak Ridge National "
        "Laboratory, U.S. Department of Energy. Weekly values 1958\u20132001, as distributed in the statsmodels "
        "Python package (dataset <i>co2</i>, version 0.15), listed there as public domain. For the exam: monthly "
        "averages with the average seasonal cycle removed (so months with missing weeks do not bias a year), then "
        "yearly averages, then the change from the year before, rounded to 0.01 ppm.",
        "<b>Section I, Question 8 (high school and poverty by state, 2009).</b> U.S. Census Bureau, "
        "<i>Statistical Abstract of the United States</i> and 2009 American Community Survey, as distributed in the "
        "statsmodels package (dataset <i>statecrime</i>, listed as public domain). Variables: percent of the "
        "population who graduated from high school or higher; percent of individuals below the poverty line. "
        "50 states and the District of Columbia.",
        "All other data in the exam are invented for this exam. The simulation in Question 5 was run by the exam "
        "author (200 trials, random seed 2027)."])
    ph = [sec("Photographs")]
    rows = [["Figure", "Title and source", "License"],
            ["Section I, Q15", "Cell floating in saline (quantitative phase image). P. M\u00fcller, M. "
                               "Sch\u00fcrmann, S. Girardo, G. Cojoc and J. Guck; distributed as the <i>cell</i> "
                               "sample image of scikit-image 0.26.", "CC0 1.0 (public domain dedication)"],
            ["Section I, Q16", "Greek coins from Pompeii. Brooklyn Museum Open Collection; distributed as the "
                               "<i>coins</i> sample image of scikit-image 0.26.", "No known copyright restrictions"]]
    ph.append(table(rows, col_widths=[80, 270, 135], align_left_cols=(1, 2)))
    s.append(KeepTogether(flat(ph)))
    s.append(RP("The licenses above are the ones recorded with each image in the scikit-image package (the "
               "<i>skimage.data</i> documentation). Wikimedia Commons and NOAA image pages could not be reached "
               "from the computer used to build this exam, so no photos were taken from them.", CB))
    s.append(sec("Graphs made for this exam"))
    s.append(RP("Drawn from real data: the scatterplot in Section I, Q8 and the boxplots in Section II, Q1 (sources "
                "above). Drawn from the question's own data, because no published graph shows them: the dotplots of "
                "the invented drying-time data in Section II, Q4 (needed to check the Normal condition) and the dotplot "
                "of the exam author's simulation in Section II, Q5.", CB))
    return s
