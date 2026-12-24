"""Mixed practice, summary, answers and t table for Statistics Handout 9."""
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


PI = ParagraphStyle("pi3", parent=body, leftIndent=25, spaceAfter=3)


# ------------------------------------------------------------------ Mixed practice
def mixed():
    s = [CondPageBreak(110), Marker("mx"), Paragraph("Mixed Practice", h_part),
         P("These problems mix the ideas of the whole handout and go from easier to harder. M1 to M6 are "
           "multiple-choice questions like those on an exam. M7 to M12 are written like free-response questions: "
           "use the four steps (State, Plan, Do, Conclude), check the conditions, show your work and answer in "
           "context.")]
    probs = [
        ("M1", "A random sample of 20 values will be used to build a 95% confidence interval for a population mean. "
               "What critical value should be used?", (),
         mcq(["1.729", "1.960", "2.086", "2.093", "2.528"], cols=5)),
        ("M2", "Why do we use a $t$ distribution instead of the standard normal distribution for a confidence "
               "interval for a mean?", (),
         mcq(["Because the sample size is always small.",
              "Because the population standard deviation $\\sigma$ is unknown and is estimated by $s$.",
              "Because the population is never normal.",
              "Because the sample mean $\\bar{x}$ is unknown.",
              "Because $t$ intervals are always narrower than $z$ intervals."])),
        ("M3", "A researcher asks 20 typists to type the same passage on an old keyboard and on a new keyboard, in a "
               "random order, and records each typist's speed on each. Which procedure should be used to test "
               "whether the new keyboard raises the mean speed?", (),
         mcq(["Two-sample t-test", "One-sample z-test for a proportion", "Paired t-test",
              "Two-sample z-test for proportions", "One-sample t-interval for the mean speed on the new keyboard"],
             cols=2)),
        ("M4", "A 95% confidence interval for a population mean $\\mu$ is (12.4, 15.8). A test of $H_0$: $\\mu$ = 16 "
               "against $H_a$: $\\mu \\neq$ 16 is done with the same data at $\\alpha$ = 0.05. What is the "
               "result?", (),
         mcq(["Reject $H_0$, because 16 is not in the interval.",
              "Fail to reject $H_0$, because 16 is close to 15.8.",
              "Reject $H_0$, because the interval contains 14.",
              "Fail to reject $H_0$, because the interval is too wide.",
              "No decision is possible without the P-value."])),
        ("M5", "Two independent random samples have $n_1$ = 36, $s_1$ = 6 and $n_2$ = 64, $s_2$ = 8. What is the "
               "standard error of $\\bar{x}_1 - \\bar{x}_2$?", (),
         mcq(["0.707", "1.000", "1.414", "2.000", "14"], cols=5)),
        ("M6", "All else being equal, which change increases the power of a one-sample t-test?", (),
         mcq(["Use $\\alpha$ = 0.01 instead of $\\alpha$ = 0.05.", "Use a smaller sample.",
              "Test a value $\\mu_0$ closer to the true mean.", "Measure with less precise tools.",
              "Use a larger sample."], cols=2)),
        ("M7", "A bank says that the mean waiting time at its downtown branch is 5 minutes. A reporter records the "
               "waiting times (minutes) of a random sample of 15 customers:",
         ["Make a graph of the data and check the conditions for a t-interval.",
          "Construct and interpret a 95% confidence interval for the mean waiting time of all customers at the "
          "branch.",
          "Does the interval give convincing evidence that the mean waiting time is more than 5 minutes? "
          "Explain."],
         [], [P("4.2 &nbsp;&nbsp;6.8 &nbsp;&nbsp;3.5 &nbsp;&nbsp;5.9 &nbsp;&nbsp;7.4 &nbsp;&nbsp;4.8 &nbsp;&nbsp;5.1 "
                "&nbsp;&nbsp;6.2 &nbsp;&nbsp;3.9 &nbsp;&nbsp;5.6 &nbsp;&nbsp;8.1 &nbsp;&nbsp;4.4 &nbsp;&nbsp;5.3 "
                "&nbsp;&nbsp;6.6 &nbsp;&nbsp;4.9", bodyc)]),
        ("M8", "A school district says that the mean one-way commute of its 1,200 teachers is 25 minutes. A teachers' "
               "union surveys a random sample of 45 of the teachers and finds $\\bar{x}$ = 27.3 minutes and $s$ = 7.2 "
               "minutes.",
         ["Do the data give convincing evidence at $\\alpha$ = 0.05 that the true mean commute is longer than 25 "
          "minutes? Use the four steps.",
          "Interpret the P-value in context.",
          "Which type of error could the union have made? Describe it in context."]),
        ("M9", "A reading coach measured the reading speed (words per minute) of 10 randomly chosen students at a "
               "large school before and after a 6-week reading program:",
         ["Do the data give convincing evidence at $\\alpha$ = 0.01 that the mean reading speed of students at the "
          "school increases after the program? Use the four steps.",
          "Construct a 99% confidence interval for the true mean increase.",
          "The principal says, \u201cThe program caused the increase.\u201d Comment on this statement."],
         [], [row_data([["Student", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"],
                        ["Before", "210", "245", "198", "260", "232", "215", "240", "225", "252", "205"],
                        ["After", "224", "254", "215", "266", "250", "223", "255", "237", "259", "216"]], w=38)]),
        ("M10", "Researchers randomly assigned 48 volunteers to Diet A or Diet B, 24 to each. After 3 months, the "
                "weight loss (kg) was: Diet A $\\bar{x}$ = 9.4, $s$ = 5.1; Diet B $\\bar{x}$ = 5.8, $s$ = 4.6. "
                "Dotplots of both groups show no strong skewness and no outliers.",
         ["Construct a 95% confidence interval for $\\mu_A - \\mu_B$. Give the table and calculator answers.",
          "Does the interval give convincing evidence that Diet A leads to a greater mean weight loss? Can we say "
          "that Diet A causes the greater weight loss? Explain.",
          "To whom can the results be applied? Explain."]),
        ("M11", "A random sample of 10 one-bedroom apartments in the north part of a city and a separate random "
                "sample of 12 in the south part gave these monthly rents (dollars):",
         ["Do the data give convincing evidence at $\\alpha$ = 0.05 that the mean rents in the two parts of the "
          "city are different? Use the four steps.",
          "Explain why a two-sample procedure, not a paired procedure, is correct here.",
          "The table P-value and the calculator P-value are quite different. Explain why."],
         [], [row_data([["North", "1450", "1520", "1380", "1610", "1495", "1550", "1420", "1580", "1475", "1530",
                         "", ""],
                        ["South", "1390", "1440", "1360", "1475", "1410", "1350", "1500", "1425", "1385", "1460",
                         "1400", "1430"]], label_w=56, w=34)]),
        ("M12", "A phone maker says its battery lasts 11 hours on average. A reviewer tests a random sample of 9 "
                "phones and records the battery life (hours):",
         ["Make a dotplot. Is it safe to use a t-test? Explain.",
          "Ignore the problem in (a) for now. Test $H_0$: $\\mu$ = 11 against $H_a$: $\\mu$ < 11 at "
          "$\\alpha$ = 0.05 using all 9 values. Find $t$ and the P-value.",
          "Repeat the calculation of (b) without the value 6.1.",
          "What should the reviewer do and report? Explain."],
         [], [P("11.2 &nbsp;&nbsp;10.8 &nbsp;&nbsp;11.5 &nbsp;&nbsp;10.9 &nbsp;&nbsp;11.1 &nbsp;&nbsp;11.4 "
                "&nbsp;&nbsp;10.7 &nbsp;&nbsp;11.0 &nbsp;&nbsp;6.1", bodyc)]),
    ]
    grader = [Spacer(1, 4), box("What AP graders look for in an answer about means", [
        "* <b>State:</b> define the parameter in context: \u201c$\\mu$ = the true mean waiting time of <b>all</b> "
        "customers at the branch\u201d. For paired data use $\\mu_{\\mathrm{diff}}$ and say the order of "
        "subtraction. Hypotheses use parameters ($\\mu$, $\\mu_1 - \\mu_2$), never $\\bar{x}$.",
        "* <b>Plan:</b> name the procedure (\u201cpaired t-test for $\\mu_{\\mathrm{diff}}$\u201d). Check each "
        "condition with numbers or a graph: \u201c$n$ = 45 \u2265 30\u201d, or for a small sample \u201cthe dotplot "
        "shows no strong skewness and no outliers\u201d. For paired data, graph the differences; for two samples, "
        "check both groups.",
        "* <b>Do:</b> show the formula with numbers, the $t$ statistic, df and the P-value (or the interval). If you "
        "use a calculator, name the command and its inputs, for example \u201c2-SampTTest, $\\bar{x}_1$ = 41.475, "
        "\u2026, Pooled: No\u201d.",
        "* <b>Conclude:</b> compare the P-value with $\\alpha$, and give the decision and a conclusion in context "
        "about the <b>mean</b>. For an interval: \u201cWe are 95% confident that the interval from __ to __ captures "
        "the true mean \u2026\u201d.",
        "* <b>Lose credit:</b> \u201caccept $H_0$\u201d, \u201cproves\u201d, a statement about individuals instead of "
        "the mean, using a two-sample test on paired data, or no context. <b>Scope:</b> random sampling lets you "
        "generalize; random assignment lets you conclude cause and effect."], "green")]
    for p in probs:
        if p[0] == "M7":
            s += grader
        s += problem_flow(*p, keep_max=4)
    s += [CondPageBreak(200), Paragraph("Calculator Commands for Means", h_sec),
          P("Use these on a TI-83/84 when the problem allows a calculator. Always write the command and its inputs "
            "in your answer."),
          table([["Command", "What it gives", "Inputs"],
                 [C("TInterval"), "one-sample or paired t-interval",
                  "Data (a list) or Stats ($\\bar{x}$, $s$, $n$); C-Level"],
                 [C("T-Test"), "one-sample or paired t-test", "$\\mu_0$; Data or Stats; the direction of $H_a$"],
                 [C("2-SampTInt"), "t-interval for $\\mu_1 - \\mu_2$", "both samples; C-Level; Pooled: No"],
                 [C("2-SampTTest"), "t-test for $\\mu_1 - \\mu_2$", "both samples; direction of $H_a$; Pooled: No"],
                 [C("invT(area, df)"), "critical value $t^*$", "area to the left = (1 + C)/2"],
                 [C("tcdf(lower, upper, df)"), "an area under a $t$ curve",
                  "for $t$ = 2.11, df = 19, right tail: tcdf(2.11, 1E99, 19)"]],
                col_widths=[128, 150, 190], align_left_cols=(0, 1, 2), caption_text="Calculator commands for means.",
                key="t_calc")]
    return s


# ------------------------------------------------------------------ Summary
def summary():
    s = [PageBreak(), Marker("sm"), Paragraph("Summary of Key Ideas", h_part)]
    rows = [["Idea", "What to remember"],
            ["Why $t$", "$\\sigma$ is unknown, so we use $s$. Standard error SE = $s/\\sqrt{n}$. The $t$ distributions "
                        "are symmetric about 0 with heavier tails than $z$; they get closer to normal as df grows."],
            ["Critical value $t^*$", "Table: row df (if not listed, the next smaller df), column C. Calculator: "
                                     "invT((1 + C)/2, df). $t^*$ > $z^*$ for the same C."],
            ["Conditions", "Random; 10% ($n \\leq 0.10N$ when sampling); Normal/Large Sample: population normal or "
                           "$n \\geq 30$, or a graph of the data with no strong skewness and no outliers."],
            ["One-sample t-interval", "$\\bar{x} \\pm t^* \\dfrac{s}{\\sqrt{n}}$, df = $n$ \u2212 1. It is about the "
                                      "<b>mean</b>, not individual values."],
            ["Margin of error", "Smaller with larger $n$ or lower C; larger with more variability. Sample size: "
                                "$n \\geq (z^* \\sigma / M)^2$, round up."],
            ["One-sample t-test", "$t = \\dfrac{\\bar{x} - \\mu_0}{s/\\sqrt{n}}$, df = $n$ \u2212 1. P-value from the "
                                  "table (a range) or tcdf / T-Test. Two-sided: both tails."],
            ["Paired data", "Two values for each individual or matched pair. Analyze the differences with one-sample "
                            "$t$ procedures for $\\mu_{\\mathrm{diff}}$; df = pairs \u2212 1; graph the "
                            "differences."],
            ["Two-sample t", "$(\\bar{x}_1 - \\bar{x}_2) \\pm t^* \\sqrt{\\dfrac{s_1^2}{n_1} + \\dfrac{s_2^2}{n_2}}$;"
                             " test: $t = \\dfrac{\\bar{x}_1 - \\bar{x}_2}{\\mathrm{SE}}$. df: smaller $n$ \u2212 1 "
                             "(table) or calculator (Pooled: No). Is 0 in the interval?"],
            ["Choosing", "Means or proportions? One group, paired, or two independent groups? Estimate (interval) "
                         "or test a claim?"],
            ["Errors and power", "Type I: reject a true $H_0$ (probability $\\alpha$). Type II: fail to reject a "
                                 "false $H_0$. Power rises with larger $n$, larger $\\alpha$, a bigger effect, or "
                                 "less variability."],
            ["Robustness", "$t$ procedures handle mild non-normality, but not outliers or a non-random sample."],
            ["Four steps", "State (parameter, hypotheses, $\\alpha$ or C), Plan (procedure, conditions), Do, "
                           "Conclude (in context). Random assignment: cause; random sampling: generalize."]]
    kt = table(rows, col_widths=[112, TEXT_W - 122], align_left_cols=(0, 1), caption_text=None, font_size=11.4)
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
         P("Means and standard deviations are rounded to 3 or 4 significant digits, standard errors to 4 decimal "
           "places, and $t$ to 2 decimal places. \u201cTable\u201d answers use the t table at the end of the handout "
           "(next smaller df if df is not listed; for two samples, the smaller of $n_1$ \u2212 1 and $n_2$ \u2212 1). "
           "\u201cCalculator\u201d answers use invT, tcdf, TInterval, T-Test, 2-SampTInt and 2-SampTTest (Pooled: No) "
           "with unrounded values. Both are correct.")]
    ans_st = ParagraphStyle("ans", parent=prob, leading=13.3, spaceAfter=2.5)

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
    A("1.1", "(a) True: every $t$ curve is centered at 0 and symmetric. (b) False: it has <b>more</b> area in its "
             "tails. (c) True. (d) False: df = $n$ \u2212 1 = <b>11</b>.")
    A("1.2", "(a) 2.262 (both). (b) df = 19: 1.729 (both). (c) df = 30: 2.457 (both; invT(0.99, 30)). (d) df = 74: "
             "table (df = 60) <b>2.000</b>; calculator invT(0.975, 74) = <b>1.993</b>.")
    A("1.3", f"SE = {se1('1.5', 25)} = {fr('1.5', 5)} = <b>0.3 hours</b>. In random samples of 25 adults, the sample "
             "mean screen time typically differs from the true mean screen time of all adults by about 0.3 hours.")
    A("1.4", "df = 5: <b>2.571</b>; df = 50: <b>2.009</b>; $z^*$ = 1.960. With few df, $s$ is a less reliable "
             "estimate of $\\sigma$, so the $t$ distribution has heavier tails and we must go farther out to get "
             "the middle 95%. With df = 50, $t^*$ is close to $z^*$.")
    A("1.5", "(a) df = 10: 2.0 is between 1.812 (tail 0.05) and 2.228 (tail 0.025), so 0.025 < P < 0.05. "
             "Calculator: tcdf(2, 1E99, 10) = <b>0.0367</b>. (b) df = 20: 1.5 is between 1.325 (0.10) and 1.725 "
             "(0.05); two tails: 0.10 < P < 0.20. Calculator: 2 tcdf(1.5, 1E99, 20) = <b>0.1492</b>.")

    # ---------------- Checkpoint 2
    s.extend(ah("Checkpoint 2"))
    A("2.1", "(a) Yes: $n$ = 50 \u2265 30, so skewness is not a problem. (b) No: $n$ = 10 < 30 and there is an "
             "outlier. (c) Yes: the population is normal. (d) Yes: no strong skewness and no outliers.")
    A("2.2", f"(a) $\\bar{{x}}$ = {fr('11.2 + 14.6', 2)} = <b>12.9 hours</b>; margin of error = "
             f"{fr('14.6 - 11.2', 2)} = <b>1.7 hours</b>. (b) 15 is outside the interval, so it is <b>not</b> "
             "plausible; 12 is inside, so it <b>is</b> plausible. (c) No. The interval estimates the <b>mean</b> "
             "hours of all students, not the hours of individual students; many students work fewer than 11.2 or "
             "more than 14.6 hours.")
    A("2.3", "Random sample \u2713; 20 is less than 10% of a large shipment \u2713; the dotplot shows no strong "
             f"skewness and no outliers \u2713. SE = {se1('0.12', 20)} = 0.0268; df = 19, $t^*$ = 2.093. "
             "3.08 \u00b1 2.093(0.0268) = 3.08 \u00b1 0.056 = <b>(3.024, 3.136) pounds</b>. We are 95% confident "
             "that this interval captures the true mean weight of all bags in the shipment.")
    A("2.4", "<b>State:</b> $\\mu$ = the true mean resting pulse rate of all 900 members; 90% confidence. "
             "<b>Plan:</b> one-sample t-interval. Random \u2713; 10 \u2264 0.10(900) = 90 \u2713; $n$ = 10 < 30, so "
             "graph the data: sorted 64, 66, 68, 69, 70, 71, 72, 73, 75, 80; Q1 = 68, Q3 = 73, IQR = 5, upper fence "
             "73 + 7.5 = 80.5, so 80 is not an outlier, and the dotplot has no strong skewness \u2713. <b>Do:</b> "
             "$\\bar{x}$ = 70.8, $s$ = 4.590, SE = 1.4514, df = 9, $t^*$ = 1.833: 70.8 \u00b1 2.660 = "
             "<b>(68.14, 73.46)</b> (calculator: the same). <b>Conclude:</b> We are 90% confident that the interval "
             "from 68.14 to 73.46 beats per minute captures the true mean resting pulse rate of all members of the "
             "club.")
    A("2.5", "(a) $\\bar{x}$ = 45.0, margin of error = 3.8. (b) df = 15, 99%: $t^*$ = 2.947. SE = "
             f"{fr('3.8', '2.947')} = <b>1.2894</b>; $s$ = SE$\\sqrt{{n}}$ = 1.2894(4) = <b>5.158</b>. (c) 95%: "
             "$t^*$ = 2.131. 45.0 \u00b1 2.131(1.2894) = 45.0 \u00b1 2.748 = <b>(42.25, 47.75)</b>.")

    # ---------------- Checkpoint 3
    s.extend(ah("Checkpoint 3"))
    A("3.1", "(a) Narrower. (b) Narrower (a little less than half as wide). (c) Wider. (d) About the same.")
    A("3.2", "$n \\geq \\left(\\dfrac{1.96(3)}{0.5}\\right)^2$ = (11.76)$^2$ = 138.30, so <b>139</b> melons.")
    A("3.3", "$n \\geq \\left(\\dfrac{2.576(20)}{5}\\right)^2$ = (10.304)$^2$ = 106.17, so <b>107</b> students.")
    A("3.4", "(a) Only sampling variability: the chance differences between random samples. (b) Voluntary "
             "response: the 500 visitors chose to answer. If the people who spend a lot on lunch are "
             "more likely to answer, the sample mean will be too high. The website visitors are also not a "
             "random sample of all people. The margin of error does not account for these biases.")
    A("3.5", "(a) $n$ = 10: $t^*$ = 2.262, ME = 2.262 \u00b7 $6/\\sqrt{10}$ = <b>4.292</b>. $n$ = 40: table (df = 30) "
             "$t^*$ = 2.042, ME = 2.042 \u00b7 $6/\\sqrt{40}$ = <b>1.937</b>; calculator (df = 39) $t^*$ = 2.023, ME = "
             "<b>1.919</b>. (b) No. $s/\\sqrt{n}$ is exactly halved (1.897 to 0.949), but $t^*$ also gets smaller "
             f"(2.262 to 2.023), so the margin of error is a little <b>less</b> than half: {fr('1.919', '4.292')} "
             "\u2248 0.45.")

    # ---------------- Checkpoint 4
    s.extend(ah("Checkpoint 4"))
    A("4.1", "(a) $\\mu$ = the true mean battery life (hours) of all phones of this kind; $H_0$: $\\mu$ = 20, $H_a$: "
             "$\\mu$ < 20. (b) $\\mu$ = the true mean commute time (minutes) of all commuters in the city; $H_0$: "
             "$\\mu$ = 24, $H_a$: $\\mu \\neq$ 24. (c) $\\mu$ = the true mean test score of students taught with the "
             "new method; $H_0$: $\\mu$ = 75, $H_a$: $\\mu$ > 75.")
    A("4.2", "(a) df = 15: 2.30 is between 2.249 (0.02) and 2.602 (0.01): 0.01 < P < 0.02; calculator <b>0.0181</b>. "
             "(b) df = 24: 1.20 is between 1.059 (0.15) and 1.318 (0.10): 0.10 < P < 0.15; calculator <b>0.1209</b>. "
             "(c) df = 8: 2.90 is between 2.896 (0.01) and 3.355 (0.005); two-sided, so 0.01 < P < 0.02; calculator "
             "<b>0.0199</b>.")
    A("4.3", "(a) Assuming the true mean sleep of all adults is 7 hours, there is a 0.08 probability of getting a "
             "sample mean of 6.8 hours or less in a random sample of 50 adults, just by chance. (b) 0.08 > 0.05, so "
             "we fail to reject $H_0$. We do not have convincing evidence that the true mean sleep is less than 7 "
             "hours. (c) Failing to reject $H_0$ does not prove it. The data only show that 7 hours is plausible; "
             "many other values (such as 6.8) are plausible too.")
    A("4.4", "<b>State:</b> $H_0$: $\\mu$ = 500, $H_a$: $\\mu \\neq$ 500, where $\\mu$ = the true mean amount (mL) in "
             "all bottles of the batch; $\\alpha$ = 0.05. <b>Plan:</b> one-sample t-test; random \u2713; 40 is less "
             "than 10% of a large batch \u2713; $n$ = 40 \u2265 30 \u2713. <b>Do:</b> SE = $3.6/\\sqrt{40}$ = 0.5692, "
             f"$t$ = {fr('498.7 - 500', '0.5692')} = \u22122.28, df = 39. Table (df = 30): 2.28 is between 2.147 "
             "(0.02) and 2.457 (0.01); two-sided: 0.02 < P < 0.04. Calculator: P-value = <b>0.0279</b>. "
             "<b>Conclude:</b> 0.0279 < 0.05, so we reject $H_0$. There is convincing evidence that the true mean "
             "amount in the bottles is different from 500 mL (it appears to be less).")
    A("4.5", "(a) <b>State:</b> $H_0$: $\\mu$ = 30, $H_a$: $\\mu \\neq$ 30, where $\\mu$ = the true mean length (cm) "
             "of all trout in the lake; $\\alpha$ = 0.05. <b>Plan:</b> one-sample t-test; random \u2713; 12 is less "
             "than 10% of the trout in the lake \u2713; $n$ = 12 < 30, but no strong skewness and no outliers \u2713. "
             "<b>Do:</b> $\\bar{x}$ = 28.85, $s$ = 1.533, SE = 0.4425, $t$ = \u22122.60, df = 11. Table: 2.60 is "
             "between 2.328 (0.02) and 2.718 (0.01); two-sided: 0.02 < P < 0.04. Calculator: <b>0.0248</b>. "
             "<b>Conclude:</b> 0.0248 < 0.05, so we reject $H_0$. There is convincing evidence that the mean length "
             "of trout in the lake is not 30 cm. (b) $t^*$ = 2.201: 28.85 \u00b1 2.201(0.4425) = 28.85 \u00b1 0.974 "
             "= <b>(27.88, 29.82) cm</b>. The interval does not contain 30, which agrees with rejecting $H_0$ at "
             "$\\alpha$ = 0.05.")

    # ---------------- Checkpoint 5
    s.extend(ah("Checkpoint 5"))
    A("5.1", "(a) Paired. (b) Independent. (c) Paired (matched twins). (d) Paired (each item at both stores). "
             "(e) Independent.")
    A("5.2", "Differences: 3, 3, 2, 4, 2, 4. Mean $\\bar{x}_{\\mathrm{diff}}$ = <b>3.0 kg</b>; standard deviation "
             "$s_{\\mathrm{diff}}$ = <b>0.894 kg</b>.")
    A("5.3", "Random sample \u2713; 30 pairs \u2265 30, so the Normal/Large Sample condition is met \u2713. SE = "
             f"{se1('32.0', 30)} = 5.8424; df = 29, $t^*$ = 2.045. 18.5 \u00b1 2.045(5.8424) = 18.5 \u00b1 11.95 = "
             "<b>(6.55, 30.45) points</b>. We are 95% confident that this interval captures the true mean "
             "improvement for all students who take the course.")
    A("5.4", "<b>State:</b> $\\mu_{\\mathrm{diff}}$ = the true mean difference (old \u2212 new) in 200-m time for "
             "runners like these; $H_0$: $\\mu_{\\mathrm{diff}}$ = 0, $H_a$: $\\mu_{\\mathrm{diff}}$ > 0; $\\alpha$ = "
             "0.05. <b>Plan:</b> paired t-test; random order of shoes \u2713; differences have no strong skewness "
             "and no outliers \u2713. <b>Do:</b> differences 0.5, 0.5, \u22120.1, 0.9, 0.5, 0.4, 0.8, 0.1; "
             "$\\bar{x}_{\\mathrm{diff}}$ = 0.45, $s_{\\mathrm{diff}}$ = 0.3295, SE = 0.1165, $t$ = 3.86, df = 7. Table: "
             "3.86 is between 3.499 (0.005) and 4.029 (0.0025): 0.0025 < P < 0.005. Calculator: <b>0.0031</b>. "
             "<b>Conclude:</b> 0.0031 < 0.05, so we reject $H_0$. There is convincing evidence that the new shoes "
             "give faster mean times for runners like these.")
    A("5.5", "(a) Runners differ a lot in speed. Comparing each runner's two times removes this runner-to-runner "
             "variation, so the standard error is smaller and the test is more powerful. (b) So that the order "
             "(for example getting tired, or warming up) is not confounded with the shoes. (c) Only to runners like "
             "these club volunteers, because they were not a random sample. The random order lets us say the shoes "
             "caused the faster times for these runners.")

    # ---------------- Checkpoint 6
    s.extend(ah("Checkpoint 6"))
    A("6.1", "(a) Contains 0: no convincing evidence of a difference. (b) All positive: convincing evidence that "
             "$\\mu_1 > \\mu_2$. (c) All negative: convincing evidence that $\\mu_1 < \\mu_2$.")
    A("6.2", f"(a) SE = {se2('4.2', 25, '5.0', 30)} = $\\sqrt{{0.7056 + 0.8333}}$ = <b>1.2405</b>. (b) df = 24 "
             "(the smaller of 24 and 29); 95%: $t^*$ = <b>2.064</b>.")
    A("6.3", "(a) Two-sample t-interval: two separate, independent groups. (b) Paired t-interval: two values for the "
             "same patient.")
    A("6.4", "<b>State:</b> $\\mu_X - \\mu_Y$, the difference in true mean monthly bills of all homes in Town X and "
             "Town Y; 90% confidence. <b>Plan:</b> two-sample t-interval; independent random samples \u2713; 40 and "
             "45 are less than 10% of the homes in each town \u2713; 40 \u2265 30 and 45 \u2265 30 \u2713. <b>Do:</b> "
             f"SE = {se2(38, 40, 31, 45)} = 7.580. Table: df = 39, use 30: $t^*$ = 1.697; 21 \u00b1 12.86 = "
             "<b>(8.14, 33.86)</b>. Calculator: df = 75.40, $t^*$ = 1.665; <b>(8.38, 33.62)</b>. <b>Conclude:</b> "
             "We are 90% confident that the interval from \\$8.14 to \\$33.86 captures the true difference in mean "
             "monthly bills (Town X \u2212 Town Y). The interval is all positive, so Town X homes pay more on "
             "average.")
    A("6.5", "(a) The calculator uses df = 75.40, larger than the conservative df (39, read as 30 in the table), so "
             "its $t^*$ is smaller (1.665 versus 1.697). (b) No. The interval is about the <b>means</b>. Bills vary "
             "a lot from home to home ($s$ = \\$38 and \\$31), so many homes in Town Y pay more than many homes in "
             "Town X.")

    # ---------------- Checkpoint 7
    s.extend(ah("Checkpoint 7"))
    A("7.1", "(a) $\\mu_B$, $\\mu_G$ = the true mean weekly screen time of all boys and of all girls at the school; "
             "$H_0$: $\\mu_B - \\mu_G$ = 0, $H_a$: $\\mu_B - \\mu_G \\neq$ 0. (b) $\\mu_N$, $\\mu_O$ = the true mean "
             "scores of students like these taught with the new and the old method; $H_0$: $\\mu_N - \\mu_O$ = 0, "
             "$H_a$: $\\mu_N - \\mu_O$ > 0.")
    A("7.2", f"SE = {se2('7.1', 22, '8.4', 25)} = 2.2614; $t$ = {fr('52.3 - 48.0', '2.2614')} = <b>1.90</b>. "
             "Table: df = 21; 1.90 is between 1.721 (0.05) and 2.080 (0.025): 0.025 < P < 0.05. Calculator: "
             "df = 44.94, P-value = <b>0.0318</b>.")
    A("7.3", "(a) 0.003 < 0.01, so reject $H_0$: there is convincing evidence that the drug lowers mean blood "
             "pressure more than the placebo. (b) Yes, because the volunteers were randomly assigned to the drug or "
             "the placebo. (c) No. The volunteers were not a random sample of all adults with high blood pressure; "
             "the result applies to people like these volunteers.")
    A("7.4", "<b>State:</b> $H_0$: $\\mu_S - \\mu_M$ = 0, $H_a$: $\\mu_S - \\mu_M \\neq$ 0, where $\\mu_S$, $\\mu_M$ = "
             "the true mean number of words recalled by students like these in silence and with music; $\\alpha$ = "
             "0.05. <b>Plan:</b> two-sample t-test; random assignment \u2713; 30 \u2265 30 in each group \u2713. "
             f"<b>Do:</b> SE = {se2('3.4', 30, '3.9', 30)} = 0.9446; $t$ = {fr('15.2 - 13.6', '0.9446')} = 1.69. "
             "Table: df = 29; 1.69 is between 1.311 (0.10) and 1.699 (0.05); two-sided: 0.10 < P < 0.20. Calculator: "
             "df = 56.94, P-value = <b>0.0958</b>. <b>Conclude:</b> both are greater than 0.05, so we fail to "
             "reject $H_0$. There is not convincing evidence that music changes the mean number of words recalled "
             "by students like these.")
    A("7.5", "(a) <b>State:</b> $H_0$: $\\mu_T - \\mu_P$ = 0, $H_a$: $\\mu_T - \\mu_P$ > 0 ($T$ = treats, $P$ = "
             "praise, puppies like these); $\\alpha$ = 0.05. <b>Plan:</b> two-sample t-test; random assignment "
             "\u2713; small groups but no strong skewness and no outliers \u2713. <b>Do:</b> treats $\\bar{x}$ = "
             "16.375, $s$ = 2.669; praise $\\bar{x}$ = 12.333, $s$ = 2.000. SE = 1.1555, $t$ = "
             f"{fr('4.042', '1.1555')} = 3.50. Table: df = 7; $t$ = 3.498 is almost exactly 3.499 (tail "
             "0.005), so P-value \u2248 0.005. Calculator: df = 12.92, P-value = <b>0.0020</b>. <b>Conclude:</b> reject $H_0$. "
             "There is convincing evidence that treats cause higher mean scores for puppies like these. (b) Table: "
             "$t^*$ = 2.365, 4.042 \u00b1 2.733 = <b>(1.31, 6.77)</b>. Calculator: $t^*$ = 2.161, <b>(1.54, 6.54)</b>.")

    # ---------------- Checkpoint 8
    s.extend(ah("Checkpoint 8"))
    A("8.1", "(a) One-sample t-interval (or test) for $\\mu$. (b) One-sample z procedure for $p$. (c) Paired t "
             "procedure for $\\mu_{\\mathrm{diff}}$. (d) Two-sample t procedure for $\\mu_1 - \\mu_2$. (e) Two-sample "
             "z-test for $p_1 - p_2$.")
    A("8.2", "Paired: on each car, put one new-design tire and one old-design tire, choosing at random which side "
             "gets the new one; after some months compare the wear on the two tires of each car (12 differences). "
             "Independent: randomly assign 6 cars to new tires and 6 to old tires and compare the two groups. The "
             "paired design is better: cars, drivers and roads differ a lot, and pairing removes that "
             "variation, so a real difference is easier to detect.")
    A("8.3", "The same 15 people were measured twice, so the data are paired; the student should use a paired "
             "t-test on the 15 differences. The two-sample test treats the groups as independent and includes the "
             "large person-to-person differences in pulse in its standard error. That makes $t$ smaller and the "
             "P-value larger, so it could miss a real increase.")
    A("8.4", "(a) Paired t-test on right \u2212 left: differences 3, 3, 2, 4, 2, 4; $\\bar{x}_{\\mathrm{diff}}$ = "
             f"3.0, $s_{{\\mathrm{{diff}}}}$ = 0.894, SE = 0.3651, $t$ = {fr('3.0', '0.3651')} = <b>8.22</b>, df = 5, "
             "P-value < 0.0005 (calculator <b>0.0002</b>). Reject $H_0$: convincing evidence that the right hand is "
             "stronger on average (for students like these). (b) Right $\\bar{x}$ = 79.33, $s$ = 10.27; left "
             f"$\\bar{{x}}$ = 76.33, $s$ = 9.893; SE = 5.8214, $t$ = {fr('3.0', '5.8214')} = <b>0.52</b>. Table "
             "(df = 5): 0.52 < 0.727, so P-value > 0.25. Calculator: df = 9.99, P-value = <b>0.3088</b>. Fail to "
             "reject. (c) Grip strength varies a lot from student to student (64 to 94 kg). The two-sample SE "
             "(5.8214) includes this variation; the paired SE (0.3651) removes it, so the same mean difference of "
             "3.0 kg gives a much larger $t$.")

    # ---------------- Checkpoint 9
    s.extend(ah("Checkpoint 9"))
    A("9.1", "(a) Type I: concluding that the true mean life is less than 20 hours when it really is 20 hours. A "
             "good batch is thrown away, which wastes money. (b) Type II: not finding convincing evidence that the "
             "mean life is less than 20 hours when it really is less. A bad batch is sold, and customers get "
             "short-lived batteries.")
    A("9.2", "(a) Increase. (b) Decrease. (c) Increase. (d) Decrease.")
    A("9.3", "(a) No. $n$ = 8 < 30 and 41 is a clear outlier. (b) With 41: $\\bar{x}$ = 16.75, $s$ = 9.852. "
             "Without 41: $\\bar{x}$ = 13.29, $s$ = 1.113. One value moves the mean by about 3.5 and makes $s$ almost "
             "9 times as large. The $t$ procedures are not robust against outliers; first check whether 41 is a "
             "mistake.")
    A("9.4", "Use $\\alpha$ = 0.01. A Type I error (selling a drug that does not work) is serious, so its "
             "probability should be small. The trade-off: a smaller $\\alpha$ lowers the power, so there is a "
             "larger chance of a Type II error (missing a drug that really works).")

    # ---------------- Mixed
    s.extend(ah("Mixed Practice"))
    sp = "&nbsp;" * 6
    s.append(RP("<b>M1</b>&nbsp;&nbsp;<b>(D)</b> df = 19, 95%: $t^*$ = 2.093." + sp + "<b>M2</b>&nbsp;&nbsp;<b>(B)</b>"
                + sp + "<b>M3</b>&nbsp;&nbsp;<b>(C)</b> Each typist gives two speeds, so the data are paired.",
                ans_st))
    s.append(RP("<b>M4</b>&nbsp;&nbsp;<b>(A)</b> 16 is not a plausible value of $\\mu$ at 95% confidence, so reject "
                "at $\\alpha$ = 0.05." + sp + f"<b>M5</b>&nbsp;&nbsp;<b>(C)</b> {se2(6, 36, 8, 64)} = "
                "$\\sqrt{1 + 1}$ = 1.414." + sp + "<b>M6</b>&nbsp;&nbsp;<b>(E)</b>", ans_st))
    AS("M7", "(a) The dotplot (Figure [[f_wa]]) is roughly symmetric with no outliers. Random sample \u2713; 15 is "
             "less than 10% of all customers \u2713; $n$ = 15 < 30 but no strong skewness and no outliers \u2713. "
             "(b) $\\bar{x}$ = 5.513, $s$ = 1.321, SE = 0.3411, df = 14, $t^*$ = 2.145: 5.513 \u00b1 0.732 = "
             "<b>(4.78, 6.24) minutes</b>. We are 95% confident that this interval captures the true mean waiting "
             "time of all customers at the branch. (c) No. The interval contains 5 (and values below 5), so 5 "
             "minutes is a plausible mean. The data do not give convincing evidence that the mean wait is more "
             "than 5 minutes.",
      figure(F("wait_ans"), "Waiting times of the 15 customers (Problem M7).", width=TEXT_W * 0.39, key="f_wa"))
    A("M8", "(a) <b>State:</b> $H_0$: $\\mu$ = 25, $H_a$: $\\mu$ > 25, where $\\mu$ = the true mean one-way commute "
             "(minutes) of all 1,200 teachers; $\\alpha$ = 0.05. <b>Plan:</b> one-sample t-test; random \u2713; 45 "
             "\u2264 0.10(1,200) = 120 \u2713; $n$ = 45 \u2265 30 \u2713. <b>Do:</b> SE = $7.2/\\sqrt{45}$ = "
             f"1.0733, $t$ = {fr('27.3 - 25', '1.0733')} = 2.14, df = 44. Table (df = 40): 2.14 is between 2.123 "
             "(0.02) and 2.423 (0.01): 0.01 < P < 0.02. Calculator: <b>0.0188</b>. <b>Conclude:</b> 0.0188 < 0.05, "
             "so we reject $H_0$. There is convincing evidence that the true mean commute of the district's teachers "
             "is longer than 25 minutes. (b) Assuming the true mean commute is 25 minutes, there is about a 0.019 "
             "probability of getting a sample mean of 27.3 minutes or more in a random sample of 45 teachers, just "
             "by chance. (c) Type I error: concluding that the mean commute is longer than 25 minutes when it really "
             "is 25 minutes.")
    A("M9", "(a) <b>State:</b> $\\mu_{\\mathrm{diff}}$ = the true mean increase (after \u2212 before) in reading "
             "speed for students at the school; $H_0$: $\\mu_{\\mathrm{diff}}$ = 0, $H_a$: $\\mu_{\\mathrm{diff}}$ > 0; "
             "$\\alpha$ = 0.01. <b>Plan:</b> paired t-test; random sample \u2713; 10 is less than 10% of a large "
             "school \u2713; the differences 14, 9, 17, 6, 18, 8, 15, 12, 7, 11 have no strong skewness and no "
             "outliers \u2713. <b>Do:</b> $\\bar{x}_{\\mathrm{diff}}$ = 11.7, $s_{\\mathrm{diff}}$ = 4.218, SE = "
             f"1.3337, $t$ = {fr('11.7', '1.3337')} = 8.77, df = 9. Table: beyond 4.781, so P-value < 0.0005. "
             "Calculator: P-value \u2248 0.000005. <b>Conclude:</b> reject $H_0$. There is convincing evidence that "
             "mean reading speed is higher after the program. (b) $t^*$ = 3.250: 11.7 \u00b1 3.250(1.3337) = "
             "11.7 \u00b1 4.33 = <b>(7.37, 16.03) words per minute</b>. (c) Not justified. There was no control "
             "group and no random assignment. Students might read faster after 6 weeks anyway (practice, growing "
             "older, other classes), so we cannot say the program caused the increase.")
    A("M10", "(a) Random assignment \u2713; $n$ = 24 in each group, no strong skewness or outliers \u2713. SE = "
             f"{se2('5.1', 24, '4.6', 24)} = 1.4019. Table: df = 23, $t^*$ = 2.069; 3.6 \u00b1 2.900 = "
             "<b>(0.70, 6.50) kg</b>. Calculator: df = 45.52, $t^*$ = 2.013; <b>(0.78, 6.42) kg</b>. (b) Yes. The "
             "interval is entirely above 0, and the diets were randomly assigned, so Diet A <b>causes</b> a greater "
             "mean weight loss for people like these. (c) Only to people like these 48 volunteers, because they "
             "were not a random sample of a larger population.")
    A("M11", "(a) <b>State:</b> $H_0$: $\\mu_N - \\mu_S$ = 0, $H_a$: $\\mu_N - \\mu_S \\neq$ 0, where $\\mu_N$, "
             "$\\mu_S$ = the true mean monthly rents of all one-bedroom apartments in the north and the south; "
             "$\\alpha$ = 0.05. <b>Plan:</b> two-sample t-test; independent random samples \u2713; less than 10% of "
             "the apartments in each part \u2713; small samples, but dotplots of both show no strong skewness and "
             "no outliers \u2713. <b>Do:</b> North $\\bar{x}$ = 1,501, $s$ = 71.68; South $\\bar{x}$ = 1,418.75, "
             f"$s$ = 45.38. SE = 26.18, $t$ = {fr('82.25', '26.18')} = 3.14. Table: df = 9; 3.14 is between 2.821 "
             "(0.01) and 3.250 (0.005); two-sided: 0.01 < P < 0.02. Calculator: df = 14.68, P-value = <b>0.0069</b>. "
             "<b>Conclude:</b> reject $H_0$. There is convincing evidence that the mean rents differ; north rents "
             "appear higher. (b) The two samples are separate apartments with no natural pairing, and the sample "
             "sizes are even different. (c) The table uses the conservative df = 9, while the calculator uses "
             "df = 14.68. With small samples this difference in df changes the tail area a lot.")
    AS("M12", "(a) Not safe: $n$ = 9 < 30 and 6.1 is a clear outlier far below the other values (Figure [[f_ph]]). "
             "(b) $\\bar{x}$ = 10.522, $s$ = 1.679, SE = 0.5597, $t$ = \u22120.85, df = 8. Table: 0.85 is between "
             "0.706 (0.25) and 0.889 (0.20): 0.20 < P < 0.25. Calculator: <b>0.209</b>. Fail to reject $H_0$. "
             "(c) Without 6.1: $\\bar{x}$ = 11.075, $s$ = 0.2816, SE = 0.0996, $t$ = 0.75. The sample mean is "
             "<b>above</b> 11, so there is no evidence at all that $\\mu$ < 11 (P-value = 0.762). (d) Find out why "
             "the 6.1 phone was so low (a measurement mistake or a faulty phone?) and report the results with and "
             "without it. With this outlier, the t-test on all 9 values is not reliable.",
      figure(F("phone_ans"), "Battery life of the 9 phones (Problem M12).", width=TEXT_W * 0.39, key="f_ph"))
    return s


# ------------------------------------------------------------------ t table
TAILS = [.25, .20, .15, .10, .05, .025, .02, .01, .005, .0025, .001, .0005]
CONF = ["50%", "60%", "70%", "80%", "90%", "95%", "96%", "98%", "99%", "99.5%", "99.8%", "99.9%"]
DFS = list(range(1, 31)) + [40, 50, 60, 80, 100, 1000, None]


def ttable():
    s = [PageBreak(), Marker("tt"), Paragraph("Table: t Distribution Critical Values", h_part),
         P("Each entry is the value $t^*$ with the given <b>upper-tail probability</b> $p$ to its right, under the "
           "$t$ curve with the given df. The bottom of each column also shows the confidence level $C$ that uses "
           "this $t^*$ (the middle area). If df is not in the table, use the next smaller df. The last row "
           "($\\infty$) gives the $z^*$ values.")]
    hs = ParagraphStyle("tth", fontName="Sans-Bold", fontSize=7.8, leading=9.5, alignment=TA_CENTER,
                        textColor=colors.white)
    cs = ParagraphStyle("ttc", fontName="Serif", fontSize=8.2, leading=9.6, alignment=TA_CENTER)
    csb = ParagraphStyle("ttcb", parent=cs, fontName="Serif-Bold")
    rows = [[Paragraph("df", hs)] + [Paragraph(lab, hs) for lab in (".25", ".20", ".15", ".10", ".05", ".025", ".02", ".01", ".005", ".0025", ".001", ".0005")]]
    for df in DFS:
        lab = "\u221e" if df is None else str(df)
        vals = [_st.norm.ppf(1 - p) if df is None else _st.t.ppf(1 - p, df) for p in TAILS]
        rows.append([Paragraph(lab, csb)] + [Paragraph(f"{v:.3f}", cs) for v in vals])
    rows.append([Paragraph("C", hs)] + [Paragraph(c, hs) for c in CONF])
    cw = (TEXT_W - 30) / 12.6
    t = Table(rows, colWidths=[cw * 1.5] + [cw] * 12, hAlign="CENTER", repeatRows=1)
    cmds = [("GRID", (0, 0), (-1, -1), 0.4, GRID), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 1.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
            ("LEFTPADDING", (0, 0), (-1, -1), 1), ("RIGHTPADDING", (0, 0), (-1, -1), 1),
            ("BACKGROUND", (0, 0), (-1, 0), NAVY), ("BACKGROUND", (0, -1), (-1, -1), NAVY),
            ("BACKGROUND", (0, 1), (0, -2), LIGHTBLUE)]
    for i in range(1, len(rows) - 1):
        if (i - 1) % 5 == 4:
            cmds.append(("LINEBELOW", (0, i), (-1, i), 1.0, NAVY))
    t.setStyle(TableStyle(cmds))
    s += [Spacer(1, 2), t, Spacer(1, 6),
          P("<b>Example.</b> For 95% confidence with df = 14, go to the row df = 14 and the column with $p$ = 0.025 "
            "(C = 95%): $t^*$ = 2.145. For a P-value, find where your $t$ falls in the row for df; the P-value is "
            "between the two $p$ values at the top of those columns (double them for a two-sided test).", small)]
    return s
