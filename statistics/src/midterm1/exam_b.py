"""Section II (free response) and the reference pages of Statistics Midterm 1."""
from exam_a import *
from scipy.stats import norm


def frq(num, pts, intro, parts, extra_after_intro=(), extra_after_parts=()):
    """A free-response question: intro paragraphs, flowables, then lettered parts."""
    head = [Spacer(1, 4), band(f"Question {num}&nbsp;&nbsp;&nbsp;({pts} points)", "example"), Spacer(1, 4)]
    intro_f = [x if isinstance(x, Flowable) else P(x) for x in intro]
    items = [KeepTogether(flat(head + intro_f[:1]))] + intro_f[1:] + list(extra_after_intro)
    st = ParagraphStyle("frpart", parent=part, leftIndent=26, firstLineIndent=-22, spaceAfter=5)
    for i, t in enumerate(parts):
        items.append(RP(f"({'abcdefgh'[i]})&nbsp;&nbsp;{t}", st))
    items += list(extra_after_parts)
    return items


def data_row(vals, w=None):
    rows = [[str(v) for v in vals]]
    n = len(vals)
    w = w or min(31, (TEXT_W - 10) / n)
    return table(rows, col_widths=[w] * n, header=False, zebra=False)


def store_b_table():
    rows = [["Store", "n", "Mean", "SD", "Min", "Q1", "Median", "Q3", "Max"],
            ["B", "15", f"{D.B_MEAN:.1f}", f"{D.B_SD:.1f}"] + [str(v) for v in D.B5]]
    return table(rows, col_widths=[46, 32, 44, 38, 38, 38, 48, 38, 38],
                 caption_text="Summary statistics for the delivery times (minutes) at Store B.", key="t_b")


def orders_table():
    rows = [["Device used", "Returned", "Not returned", "Total"]]
    tr = tn = 0
    for k, (a, b) in D.ORDERS.items():
        rows.append([k, str(a), str(b), str(a + b)])
        tr += a; tn += b
    rows.append(["<b>Total</b>", f"<b>{tr:,}</b>", f"<b>{tn:,}</b>", f"<b>{tr + tn:,}</b>"])
    return table(rows, col_widths=[105, 80, 95, 70], align_left_cols=(0,),
                 caption_text="Online orders by device used and whether the order was returned.", key="t_orders")


def pop_table():
    rows = [["Census year", "1790", "1800", "1810", "1820", "1830", "1840", "1850", "1860"],
            ["Decades since 1790, x", "0", "1", "2", "3", "4", "5", "6", "7"],
            ["Population (millions)"] + [f"{p / 1e6:.2f}" for p in D.POP]]
    return table(rows, col_widths=[118] + [44] * 8, align_left_cols=(0,),
                 caption_text="U.S. census population, 1790\u20131860 (source on the last page).", key="t_pop")


def output_box(lines, width=330):
    st = ParagraphStyle("mono", fontName="Mono", fontSize=9, leading=11.5)
    t = Table([[Paragraph("<br/>".join(l.replace(" ", "&nbsp;") for l in lines), st)]], colWidths=[width])
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, GRID), ("BACKGROUND", (0, 0), (-1, -1), GRAYROW),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 5),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    t.hAlign = "CENTER"
    return t


def lin_output():
    se, s_ = D.se_slope(D.X, D.Y, D.LIN)
    return output_box([
        "Response: Population (millions)",
        "Predictor     Coef     SE Coef",
        f"Constant     {D.A_LIN:.3f}     {_se_int(D.X, D.Y, D.LIN):.3f}",
        f"Decades      {D.B_LIN:.3f}     {se:.3f}",
        "",
        f"S = {s_:.3f}     R-Sq = {100 * D.LIN.rvalue ** 2:.1f}%"])


def log_output():
    se, s_ = D.se_slope(D.X, D.LY, D.LOG)
    return output_box([
        "Response: log(Population)",
        "Predictor     Coef      SE Coef",
        f"Constant     {D.A_LOG:.4f}    {_se_int(D.X, D.LY, D.LOG):.5f}",
        f"Decades      {D.B_LOG:.5f}   {se:.5f}",
        "",
        f"S = {s_:.5f}     R-Sq = {100 * D.LOG.rvalue ** 2:.2f}%"])


def _se_int(x, y, fit):
    import numpy as np
    se_b, s_ = D.se_slope(x, y, fit)
    n = len(x)
    return s_ * np.sqrt(1 / n + x.mean() ** 2 / ((x - x.mean()) ** 2).sum())


def section2():
    s = [PageBreak(), Marker("s2"), Paragraph("Section II: Free Response", h_part),
         P("<b>5 questions, 70 minutes.</b> Questions 1\u20134 are worth 9 points each (about 12 minutes each). "
           "Question 5 is an investigative task worth 14 points (about 22 minutes). Show your work, and explain your "
           "answers in context.")]
    # ---------------- Q1
    s += frq(1, 9, [
        "A grocery chain recorded the delivery times, in minutes, of 15 randomly selected online orders from each of "
        "two of its stores. The delivery times for Store A, in order, are:",
        data_row(D.STORE_A),
        f"Summary statistics for Store B are in Table [[t_b]], and Figure [[f_box]] shows a modified boxplot of Store "
        "B\u2019s times."], [
        "Find the five-number summary of the delivery times for Store A.",
        "Use the 1.5 \u00d7 IQR rule to decide whether Store A has any outliers. Show your work.",
        f"Copy the axis in Figure [[f_box]] and draw a modified boxplot of Store A\u2019s times above the boxplot "
        "for Store B.",
        "Compare the distributions of delivery times at the two stores.",
        f"The mean of Store A\u2019s times is {D.A_MEAN:.1f} minutes. The manager of Store A writes: \u201cA "
        f"typical delivery from our store takes {D.A_MEAN:.1f} minutes.\u201d Explain why the median is a better "
        "measure of a typical delivery time for Store A. Then explain what happens to the mean and to the median if "
        "the 58-minute delivery is removed. You do not need to recompute the standard deviation."],
        extra_after_intro=[store_b_table(),
                           figure(F("fr1_box"), "Modified boxplot of the delivery times at Store B. The row for "
                                  "Store A is left empty for part (c).", width=TEXT_W * 0.72, key="f_box")])
    # ---------------- Q2
    s += frq(2, 9, [
        "A company sells bags of dried mango slices labeled \u201c200 grams.\u201d The amount the filling machine "
        f"puts in each bag is approximately normal with mean {D.MU} grams and standard deviation {D.SIG} grams. For "
        "each part, show the distribution you use, the boundary values and how you found your answer."], [
        "What proportion of bags contain less than the labeled 200 grams?",
        "What proportion of bags contain between 203 and 210 grams?",
        "An inspector sets aside the heaviest 10% of bags to check the machine. Above what weight is a bag set aside?",
        "The company wants no more than 1% of bags to contain less than 200 grams. If the standard deviation stays "
        f"{D.SIG} grams, what mean should the machine be set to?",
        f"An engineer suggests a different plan: keep the mean at {D.MU} grams and make the machine more "
        "consistent. What standard deviation would give exactly 1% of bags below 200 grams?"])
    # ---------------- Q3
    s += frq(3, 9, [
        "A company that makes shoe insoles wants to know whether its new gel insole reduces foot pain for warehouse "
        "workers better than its standard foam insole. Eighty warehouse workers who report foot pain volunteer for a "
        "study. Of them, 48 work the day shift and 32 work the night shift. Each worker will wear one type of insole "
        "at work for six weeks and then rate their foot pain on a scale from 0 (no pain) to 10 (worst pain)."], [
        "Identify the experimental units, the treatments and the response variable.",
        "Describe how to randomly assign the 80 workers to the two treatments in a completely randomized design, "
        "with 40 workers for each insole. Your method must be clear enough that someone else could carry it out.",
        "Night-shift workers spend more of their shift standing on concrete floors, so they may have more foot pain "
        "than day-shift workers. Explain why a randomized block design that blocks on shift may be better here, and "
        "describe how to carry it out.",
        "The standard insoles will be made to look exactly like the gel insoles. Explain why this is important.",
        "Suppose the gel group has a lower mean pain rating, and the difference is statistically significant. What "
        "can the company conclude, and to which workers does the conclusion apply? Explain."])
    # ---------------- Q4
    s += frq(4, 9, [
        f"An online store classified its last 1,200 orders by the device the customer used and by whether the order "
        f"was returned. The results are in Table [[t_orders]]."], [
        "Choose one of these orders at random. What is the probability that it was returned?",
        "Choose one order at random. What is the probability that it was placed on a phone or was returned (or both)?",
        "Given that a randomly chosen order was placed on a computer, what is the probability that it was returned?",
        "Are the events \u201cthe order was placed on a phone\u201d and \u201cthe order was returned\u201d "
        "independent? Justify your answer with probabilities.",
        "A manager selects 2 of the 156 returned orders at random, without replacement, to study. What is the "
        "probability that both were placed on a phone?",
        "Suppose that, from now on, 13% of all orders are returned, independently of one another. What is the "
        "probability that at least one of the next 3 orders is returned?"],
        extra_after_intro=[orders_table()])
    # ---------------- Q5
    s += [CondPageBreak(300)]
    s += frq(5, 14, [
        "<b>Investigative task.</b> This question asks you to use what you know in a new way. Table [[t_pop]] gives "
        "the population of the United States in each census from 1790 to 1860, where x is the number of decades "
        "since 1790.",
        pop_table(),
        f"Figure [[f_lin]] shows a scatterplot with the least-squares line and its residual plot. Part of the "
        "computer output for this linear model is below. The output uses the unrounded counts.",
        figure(F("fr5_linear"), "Population against decades since 1790: scatterplot with the least-squares line "
               "(left) and residual plot (right).", width=TEXT_W * 0.92, key="f_lin"),
        lin_output(), Spacer(1, 6)], [
        f"A student says: \u201cR-Sq is {100 * D.LIN.rvalue ** 2:.1f}%, so the linear model is a good model for "
        "the population.\u201d Use the residual plot to explain why the student is wrong."],
        )
    st = ParagraphStyle("frpart", parent=part, leftIndent=26, firstLineIndent=-22, spaceAfter=5)
    s += [P("Next, the base-10 logarithm of each population was computed: log(population), with the population as "
            f"a count of people (for example, log(3,929,214) \u2248 6.594). Figure [[f_log]] and the output below "
            "describe the least-squares line for predicting log(population) from x."),
          figure(F("fr5_log"), "log(population) against decades since 1790: scatterplot with the least-squares "
                 "line (left) and residual plot (right).", width=TEXT_W * 0.92, key="f_log"),
          log_output(), Spacer(1, 6)]
    more = [
        "Write the equation of the least-squares line for the transformed data, using words to name the variables. "
        "Then give two reasons, based on the figures and the output, why this model fits better than the linear "
        "model.",
        "The slope of this line is 0.12818. Explain what it tells you about how the population grew from one decade "
        "to the next. Your answer should describe the change in the population, not in log(population).",
        "Use the model to predict the population in 1850. The actual 1850 count was 23,191,876. Find the residual "
        "for 1850, in people, and say whether the model over- or underestimated.",
        "Use the model to predict the population in 1870. The actual 1870 count was 38,558,371. Give two "
        "different reasons why the prediction for 1870 is less trustworthy than the prediction for 1850.",
        "A student says: \u201cAccording to this model, the population of the United States doubled about every "
        "23 years.\u201d Use the model to check whether the student is right. Show your work."]
    for i, t in enumerate(more):
        s.append(RP(f"({'bcdef'[i]})&nbsp;&nbsp;{t}", st))
    s += [Spacer(1, 8), P("<b>End of the exam.</b> If you have time left, go back and check your work.", bodyc)]
    return s


# ------------------------------------------------------------------ reference pages
def formula_rows():
    return [
        ["Topic", "Formulas"],
        ["Mean and standard deviation",
         "$\\bar{x} = \\dfrac{\\sum x_i}{n}$ &nbsp;&nbsp;&nbsp; "
         "$s_x = \\sqrt{\\dfrac{\\sum (x_i - \\bar{x})^2}{n - 1}}$"],
        ["Median, quartiles and outliers",
         "Median at position $\\dfrac{n + 1}{2}$ in the ordered data. IQR = Q3 \u2212 Q1. Outlier if below "
         "Q1 \u2212 1.5 \u00d7 IQR or above Q3 + 1.5 \u00d7 IQR."],
        ["z-score and percentile",
         "$z = \\dfrac{x - \\mu}{\\sigma}$ &nbsp;&nbsp; (value = mean + z \u00d7 SD). Percentile = percent of "
         "values less than the value."],
        ["Changing the data (y = a + bx)",
         "Mean, median, quartiles: $a + b \\times$(old). SD, IQR, range: $|b| \\times$(old)."],
        ["68\u201395\u201399.7 rule", "About 68%, 95% and 99.7% of values within 1, 2 and 3 SD of the mean."],
        ["Correlation",
         "$r = \\dfrac{1}{n - 1} \\sum \\left(\\dfrac{x_i - \\bar{x}}{s_x}\\right)\\left(\\dfrac{y_i - \\bar{y}}"
         "{s_y}\\right)$"],
        ["Least-squares line",
         "$\\hat{y} = a + bx$, &nbsp; $b = r \\dfrac{s_y}{s_x}$, &nbsp; $a = \\bar{y} - b\\bar{x}$"],
        ["Residuals and s",
         "residual = $y - \\hat{y}$ &nbsp;&nbsp; $s = \\sqrt{\\dfrac{\\sum (y_i - \\hat{y}_i)^2}{n - 2}}$"],
        ["Probability rules",
         "$P(A^C) = 1 - P(A)$ &nbsp;&nbsp; $P(A \\cup B) = P(A) + P(B) - P(A \\cap B)$"],
        ["Conditional probability",
         "$P(A \\mid B) = \\dfrac{P(A \\cap B)}{P(B)}$ &nbsp;&nbsp; $P(A \\cap B) = P(A) \\, P(B \\mid A)$"],
        ["Independence", "A and B are independent if $P(A \\mid B) = P(A)$; then $P(A \\cap B) = P(A)\\,P(B)$."],
    ]


def ztable(neg):
    st = ParagraphStyle("zt", parent=cell, fontSize=8.4, leading=10)
    sth = ParagraphStyle("zth", parent=cellh, fontSize=8.4, leading=10)
    data = [[Paragraph("z", sth)] + [Paragraph(f".0{j}", sth) for j in range(10)]]
    rows = [-(34 - i) / 10 for i in range(35)] if neg else [i / 10 for i in range(35)]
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
            ("BACKGROUND", (0, 1), (0, -1), LIGHTBLUE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 1.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4)]
    for i in range(1, len(data)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (1, i), (-1, i), GRAYROW))
        if i % 5 == 0 and i < len(data) - 1:
            cmds.append(("LINEBELOW", (0, i), (-1, i), 1.0, NAVY))
    t.setStyle(TableStyle(cmds))
    return t


def reference():
    s = [PageBreak(), Marker("ref"), Paragraph("Reference Pages: Formulas", h_part),
         P("You may use these pages during the whole exam.")]
    s += [table(formula_rows(), col_widths=[150, TEXT_W - 152], align_left_cols=(0, 1), font_size=10,
                caption_text=None)]
    s += [box("Calculator commands (TI-83/84)", [
        "* normalcdf(lower, upper, \u03bc, \u03c3): area between two values. Use \u22121E99 or 1E99 for no lower or "
        "upper bound.",
        "* invNorm(area to the left, \u03bc, \u03c3): the value with that area to its left.",
        "* LinReg(a+bx) L1, L2: least-squares line, r and r\u00b2 (turn on DiagnosticOn to see r)."], "green")]
    head = Table([[img_w(F("tableA_neg"), 110),
                   Paragraph("Each entry is the <b>area under the standard normal curve to the left of z</b>. Find "
                             "the row for z to one decimal place and the column for the second decimal place. "
                             "Example: z = \u22121.25 is in row \u22121.2, column .05: area 0.1056.", small)]],
                 colWidths=[125, TEXT_W - 130])
    head.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    s += [PageBreak(), Paragraph("Table A: Standard Normal Probabilities (negative z)", h_sec), head, Spacer(1, 4),
          ztable(True), PageBreak()]
    head2 = Table([[img_w(F("tableA_pos"), 110),
                    Paragraph("For z above 3.49 the area is about 1.0000; for z below \u22123.49 it is about 0.0000. "
                              "Example: z = 1.25 is in row 1.2, column .05: area 0.8944.", small)]],
                  colWidths=[125, TEXT_W - 130])
    head2.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "MIDDLE")]))
    s += [Paragraph("Table A: Standard Normal Probabilities (positive z)", h_sec), head2, Spacer(1, 4),
          ztable(False), Marker("ref_end")]
    return s
