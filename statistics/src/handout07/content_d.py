"""Mixed practice, summary and answers for Statistics Handout 7."""
from content_c import *
from reportlab.platypus import KeepTogether, Indenter, Table, TableStyle, Spacer


def mcq(opts, cols=1):
    st = ParagraphStyle("mcq", parent=part, spaceAfter=1.5)
    if cols == 1:
        return [RP(f"({l})&nbsp;&nbsp;{o}", st) for l, o in zip("ABCDE", opts)]
    # short options: lay them out in a grid, read across (A B C / D E)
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


# ------------------------------------------------------------------ Mixed practice
def mixed():
    s = [CondPageBreak(200), Marker("mx"), Paragraph("Mixed Practice", h_part),
         P("These problems mix the ideas of the whole handout and go from easier to harder. M1 to M6 are "
           "multiple-choice questions like those on an exam. M7 to M12 are written like free-response questions: "
           "name the statistic, check the conditions, give the mean and standard deviation, show your work and "
           "answer in context.")]
    probs = [
        ("M1", "A random sample of 50 students at a college found that 18% of them walk to class. In this setting, "
               "the number 0.18 is", (),
         mcq(["a parameter, $p$", "a statistic, $\\hat{p}$", "a parameter, $\\mu$", "a statistic, $\\bar{x}$",
              "the population proportion"], cols=3)),
        ("M2", "In a large population, 20% of people have a certain blood type. For random samples of 400 people, "
               "what are the mean and standard deviation of the sampling distribution of $\\hat{p}$?", (),
         mcq(["Mean 0.20, standard deviation 0.0004", "Mean 0.20, standard deviation 0.0100",
              "Mean 80, standard deviation 8", "Mean 0.20, standard deviation 0.0200",
              "Mean 0.80, standard deviation 0.0200"], cols=2)),
        ("M3", "The sample size of a random sample is increased from 25 to 100. What happens to the standard "
               "deviation of the sampling distribution of $\\bar{x}$?", (),
         mcq(["It is cut in half.", "It is cut to one-fourth.", "It doubles.", "It stays the same.",
              "It is multiplied by 4."], cols=3)),
        ("M4", "A population is strongly skewed to the right, with mean 20 and standard deviation 10. Which best "
               "describes the sampling distribution of $\\bar{x}$ for random samples of size 64?", (),
         mcq(["Skewed right, mean 20, standard deviation 10",
              "Approximately normal, mean 20, standard deviation 10",
              "Approximately normal, mean 20, standard deviation 1.25",
              "Skewed right, mean 20, standard deviation 1.25",
              "Approximately normal, mean 20, standard deviation 0.156"])),
        ("M5", "For which sample size $n$ and population proportion $p$ is the sampling distribution of $\\hat{p}$ "
               "approximately normal?", (),
         mcq(["$n$ = 20, $p$ = 0.4", "$n$ = 50, $p$ = 0.1", "$n$ = 200, $p$ = 0.03", "$n$ = 1,000, $p$ = 0.005",
              "$n$ = 80, $p$ = 0.85"], cols=3)),
        ("M6", "Which statement about increasing the size of a random sample is true?", (),
         mcq(["It reduces the bias of the statistic.",
              "It makes the population distribution closer to normal.",
              "It decreases the variability of the statistic.",
              "It makes the statistic equal to the parameter.",
              "It increases the standard deviation of the sampling distribution."])),
        ("M7", "In a large city of 150,000 adults, 28% have a library card. A random sample of 300 adults is chosen. "
               "Let $\\hat{p}$ = the proportion of the sample with a library card.",
         ["Find the mean and standard deviation of $\\hat{p}$. Check the 10% condition.",
          "Justify that the sampling distribution of $\\hat{p}$ is approximately normal.",
          "Find the probability that more than 33% of the sample have a library card.",
          "Find the probability that between 25% and 31% of the sample have a library card."]),
        ("M8", "Waiting times at a bank are skewed right with mean 6 minutes and standard deviation 5 minutes. A "
               "manager records the waiting times of a random sample of 40 customers.",
         ["Explain why we should not use a normal distribution to find the probability that one customer waits "
          "more than 8 minutes.",
          "Describe the shape, center and spread of the sampling distribution of $\\bar{x}$.",
          "Find the probability that the mean waiting time of the 40 customers is more than 7 minutes.",
          "Could you do the calculation in (c) for a sample of only 10 customers? Explain."]),
        ("M9", "A tiny population has four values: 1, 2, 4 and 9. Take a random sample of 2 values without "
               "replacement.",
         ["Find the population mean $\\mu$.",
          "List all 6 samples and find $\\bar{x}$ for each. Show that $\\bar{x}$ is an unbiased estimator of $\\mu$.",
          "Find the probability that $\\bar{x}$ is within 1 of $\\mu$.",
          "Now use the <b>sample minimum</b> to estimate the population minimum, 1. Find the mean of its sampling "
          "distribution. Is it unbiased? Explain."]),
        ("M10", "At High School A, 30% of students walk to school; at High School B, 20% do. Both schools are large. "
                "Independent random samples of 150 students from A and 120 students from B are taken.",
         ["Find the mean and standard deviation of the sampling distribution of $\\hat{p}_A - \\hat{p}_B$.",
          "Check that the shape is approximately normal.",
          "Find the probability that the sample from B has a <b>higher</b> proportion of walkers than the sample "
          "from A."]),
        ("M11", "Plants grown with Fertilizer A have heights that are normal with mean 24 cm and standard deviation "
                "4 cm. Plants grown with Fertilizer B are normal with mean 21 cm and standard deviation 3 cm. A "
                "gardener grows independent random samples of 20 plants with each fertilizer.",
         ["Find the mean and standard deviation of $\\bar{x}_A - \\bar{x}_B$.",
          "Explain why the shape of the sampling distribution is normal even though the samples are smaller "
          "than 30.",
          "Find the probability that $\\bar{x}_A$ is at most 1 cm larger than $\\bar{x}_B$.",
          "Find the probability that $\\bar{x}_B$ is larger than $\\bar{x}_A$."]),
        ("M12", "A factory says that at most 4% of its light bulbs are defective. An inspector takes a random sample "
                "of 500 bulbs from a batch of 20,000 and finds 30 defective bulbs.",
         ["Find $\\hat{p}$ and check all the conditions for a normal calculation, assuming $p$ = 0.04.",
          "Assuming $p$ = 0.04, find the mean and standard deviation of $\\hat{p}$.",
          "Find the probability of getting a sample proportion as large as or larger than the inspector\u2019s.",
          "Does the sample give convincing evidence that more than 4% of the bulbs are defective? Explain.",
          "Suppose the inspector had tested only 125 bulbs. What would happen to the standard deviation of "
          "$\\hat{p}$, and could you still use a normal distribution? Explain."]),
    ]
    for p in probs:
        s += problem_flow(*p)
    return s


# ------------------------------------------------------------------ Summary
def summary():
    s = [CondPageBreak(200), Marker("sm"), Paragraph("Summary of Key Ideas", h_part)]
    rows = [["Idea", "What to remember"],
            ["Parameter and statistic", "Parameter: a fixed number for the population ($p$, $\\mu$, $\\sigma$). "
                                        "Statistic: from a sample ($\\hat{p}$, $\\bar{x}$, $s$)."],
            ["Sampling distribution", "The distribution of a statistic over all samples of the same size. "
                                      "List the samples or simulate."],
            ["Bias and variability", "Unbiased: centered at the parameter. Larger samples give less "
                                     "variability but do not fix bias."],
            ["Sample proportion", "$\\mu_{\\hat{p}} = p$ and $\\sigma_{\\hat{p}} = \\sqrt{\\dfrac{p(1-p)}{n}}$ "
                                  "(10% condition)."],
            ["Large Counts", "$np \\geq 10$ and $n(1-p) \\geq 10$: then $\\hat{p}$ is approximately normal."],
            ["Sample mean", "$\\mu_{\\bar{x}} = \\mu$ and $\\sigma_{\\bar{x}} = \\dfrac{\\sigma}{\\sqrt{n}}$ "
                            "(10% condition). Exactly normal if the population is normal."],
            ["Central limit theorem", "If $n \\geq 30$, $\\bar{x}$ is approximately normal for any population "
                                      "shape. The data do not become normal."],
            ["10% condition", "$n \\leq 0.10N$ when sampling without replacement, so the standard deviation "
                              "formulas are correct."],
            ["Difference of proportions", "Mean $p_1 - p_2$; SD $\\sqrt{\\dfrac{p_1(1-p_1)}{n_1} + "
                                          "\\dfrac{p_2(1-p_2)}{n_2}}$; normal if all four counts \u2265 10."],
            ["Difference of means", "Mean $\\mu_1 - \\mu_2$; SD $\\sqrt{\\dfrac{\\sigma_1^2}{n_1} + "
                                    "\\dfrac{\\sigma_2^2}{n_2}}$; normal if both populations are normal or both "
                                    "$n \\geq 30$."],
            ["Normal calculation", "$z = \\dfrac{\\mathrm{statistic} - \\mathrm{mean}}{\\mathrm{SD}}$, then the "
                                   "z-table, or normalcdf. Totals: divide by $n$ and use $\\bar{x}$."]]
    kt = table(rows, col_widths=[112, TEXT_W - 122], align_left_cols=(0, 1), caption_text=None, font_size=9)
    for f in kt._content:
        if isinstance(f, Table):
            f.repeatRows = 1
            # tighter rows; rows with tall math keep their own top padding
            cmds = [("BOTTOMPADDING", (0, 1), (-1, -1), 3.5)]
            for r in (1, 2, 3, 5, 7, 8):
                cmds.append(("TOPPADDING", (0, r), (-1, r), 3))
            f.setStyle(TableStyle(cmds))
    s += list(kt._content)
    return s


# ------------------------------------------------------------------ Answers
def ah(t):
    return [CondPageBreak(80), Paragraph(t, h_sec)]


def answers():
    s = [CondPageBreak(250), Marker("an"), Paragraph("Answers with Steps", h_part),
         P("Standard deviations are rounded to 4 decimal places (a very small one, like 0.00876 in M12, to 3 "
           "significant digits) and then used in $z$ and in the calculator. "
           "\u201cTable\u201d answers round $z$ to 2 decimal places and use the z-table; \u201ccalculator\u201d "
           "answers use normalcdf or invNorm. Where they differ a little, both are given; either is correct.")]
    ans_st = ParagraphStyle("ans", parent=prob, leading=14.2, spaceAfter=2.5)
    ans_cont = ParagraphStyle("ans_cont", parent=ans_st, firstLineIndent=0)

    def A(num, text, *extra):
        items = answer(num, text, extra)
        items[0] = RP(f"<b>{num}</b>&nbsp;&nbsp;{text}", ans_st)
        s.extend(items)

    def AS(num, text, fig, lw, *extra):
        s.append(side([RP(f"<b>{num}</b>&nbsp;&nbsp;{text}", ans_st)] + list(extra), [fig], lw))

    # ---------------- Checkpoint 1
    s.extend(ah("Checkpoint 1"))
    A("1.1", "(a) Parameter, $\\mu$ = 2.53 (the whole population was counted). (b) Statistic, $\\hat{p}$ = 0.23. "
             "(c) Statistic, $s$ = 4.1 grams. (d) Parameter, $p$ = 0.37 (all 412 seniors).")
    A("1.2", "(a) All workers in the city. (b) The mean commute time of all workers in the city, $\\mu$. "
             "(c) $\\bar{x}$ = 27.4 minutes.")
    A("1.3", "No. The proportion of all voters, $p$, is a parameter, and it is fixed. The values 0.54 and 0.49 are "
             "values of the statistic $\\hat{p}$. They are different because of sampling variability: different random "
             "samples contain different people.")
    A("1.4", "The 0.31 is a statistic from a sample of 150 students, not the proportion of all 2,400 students (a "
             "parameter we do not know). Correct: \u201cIn a random sample of 150 students, the proportion who own "
             "a bike is $\\hat{p}$ = 0.31.\u201d")

    # ---------------- Checkpoint 2
    s.extend(ah("Checkpoint 2"))
    A("2.1", "(a) Population distribution. (b) Distribution of sample data. (c) A simulated sampling "
             "distribution of $\\bar{x}$.")
    AS("2.2", f"(a) $\\mu$ = {fr('1 + 3 + 5 + 7', 4)} = <b>4</b>. (b) {{1, 3}}: 2; {{1, 5}}: 3; {{1, 7}}: 4; "
              "{3, 5}: 4; {3, 7}: 5; {5, 7}: 6. (c) See the dotplot. Mean = "
              f"{fr('2 + 3 + 4 + 4 + 5 + 6', 6)} = {fr(24, 6)} = <b>4</b>, which equals $\\mu$. (d) $\\bar{{x}}$ = 4 "
              f"in 2 of the 6 samples, so $P(\\bar{{x}} = \\mu)$ = {fr(2, 6)} \u2248 <b>0.3333</b>.",
       figure(F("ans_cards"), "Answer to Problem 2.2(c).", width=TEXT_W * 0.34), TEXT_W * 0.62)
    A("2.3", "(a) Roughly symmetric and mound-shaped, centered near 0.5 (the group from 0.475 to 0.525 has the "
             "most samples, 37). (b) (1 + 6)/100 = <b>0.07</b>. (c) 14/40 = 0.35. In the simulation, 7 of 100 "
             "samples had $\\hat{p}$ \u2264 0.35, so a result like this happens about 7% of the time with a fair "
             "coin. That is not very unusual, so it is <b>not</b> strong evidence that the coin is unfair.")
    A("2.4", "Label the integers 1 to 100: 1 to 60 = has a job, 61 to 100 = no job. (The school is large, so "
             "repeats are allowed.) Generate 25 random integers from 1 to 100, count how many are from 1 to 60, "
             "and divide by 25 to get $\\hat{p}$. Repeat this many times (for example, 200 times). The proportion "
             "of the simulated samples with $\\hat{p}$ \u2264 0.48 estimates $P(\\hat{p} \\leq 0.48)$.")

    # ---------------- Checkpoint 3
    s.extend(ah("Checkpoint 3"))
    A("3.1", "(a) Yes, it is usually too high: its 1,000 values have mean 11.87, well above 9. (b) Unbiased means that "
             "sample means are centered at 9 over many samples. One sample mean can miss: here they go from about 4 "
             "to 16. (c) The longest call in a sample is usually much farther above 9 than the shortest is below 9.")
    A("3.2", "(a) True: larger random samples give less spread in the sampling distribution. (b) False: bias "
             "comes from the method (people choose themselves); more responses do not remove it. (c) True: both "
             "populations are more than 10 times the sample size, so the spread depends on $n$ = 1,000, not on the "
             "population size.")
    A("3.3", "(a) 200 is 4 times 50, so the spread is about half: <b>0.035</b>. (b) 0.0175 is one-fourth of "
             "0.07, so we need 4 \u00d7 4 = 16 times the sample: 16 \u00d7 50 = <b>800</b>.")
    A("3.4", "The online vote is a voluntary response sample, so it is <b>biased</b> (people with strong opinions "
             "choose to vote). Its large size gives low variability, but around the wrong value. The random sample "
             "of 500 is unbiased; it has more variability than a sample of 5,000 would, but its result is "
             "<b>more trustworthy</b>.")
    A("3.5", f"(a) Samples and maximums: {{1, 3}}: 3; {{1, 5}}: 5; {{1, 7}}: 7; {{3, 5}}: 5; {{3, 7}}: 7; "
             f"{{5, 7}}: 7. So the maximum is 3 with probability {fr(1, 6)}, 5 with probability {fr(2, 6)} and 7 "
             f"with probability {fr(3, 6)}. (b) Mean = {fr('3 + 5 + 5 + 7 + 7 + 7', 6)} = {fr(34, 6)} \u2248 "
             "<b>5.667</b>. This is less than 7, so the sample maximum is <b>biased</b>: it tends to underestimate "
             "the population maximum.")
    # ---------------- Checkpoint 4
    s.extend(ah("Checkpoint 4"))
    A("4.1", "(a) $\\mu_{\\hat{p}}$ = <b>0.70</b>. (b) 50 \u2264 0.10(3,000) = 300 \u2713. "
             "$\\sigma_{\\hat{p}} = \\sqrt{0.70(0.30)/50} = \\sqrt{0.0042}$ \u2248 <b>0.0648</b>. (c) $np$ = 35 and "
             "$n(1-p)$ = 15, both \u2265 10, so the sampling distribution is <b>approximately normal</b>.")
    A("4.2", "(a) $np$ = 8 < 10: <b>not</b> normal. (b) 15 and 85: <b>normal</b>. (c) $np$ = 5 < 10: <b>not</b> "
             "normal. (d) 15 and 15: <b>normal</b>.")
    A("4.3", "No. 150 > 0.10(1,200) = 120, so the 10% condition fails. The sample is a large part of the "
             "population, so the true standard deviation is <b>smaller</b> than the formula gives.")
    A("4.4", f"$\\sqrt{{0.25/n}}$ = 0.02, so 0.25/$n$ = 0.0004 and $n$ = {fr('0.25', '0.0004')} = <b>625</b>.")
    A("4.5", "(a) $p$ = 0.5: $\\sqrt{0.25/100}$ = <b>0.05</b>. $p$ = 0.1: $\\sqrt{0.09/100}$ = <b>0.03</b>. "
             "(b) $p$ = 0.5. The product $p(1-p)$ is largest there: 0.5(0.5) = 0.25, while for example 0.4(0.6) = "
             "0.24, 0.3(0.7) = 0.21 and 0.1(0.9) = 0.09.")

    # ---------------- Checkpoint 5
    s.extend(ah("Checkpoint 5"))
    A("5.1", "Large Counts: 100(0.5) = 50 and 100(0.5) = 50 \u2713. $\\sigma_{\\hat{p}} = \\sqrt{0.25/100}$ = "
             f"0.05. $z$ = {fr('0.60 - 0.50', '0.05')} = 2.00. $P(Z \\geq 2.00)$ = 1 \u2212 0.9772 = <b>0.0228</b>. "
             f"Calculator: {zcalc('0.6', '1E99', '0.5', '0.05')} = 0.0228.")
    A("5.2", f"Normal with mean 0.70 and SD 0.0648 (Problem 4.1). $z$ = {fr('0.60 - 0.70', '0.0648')} \u2248 "
             "\u22121.54. Table: <b>0.0618</b>. Calculator: "
             f"{zcalc('-1E99', '0.6', '0.7', '0.0648')} = <b>0.0614</b>.")
    A("5.3", "10%: 400 is far less than 10% of a large city \u2713. Large Counts: 48 and 352 \u2713. "
             "$\\sigma_{\\hat{p}} = \\sqrt{0.12(0.88)/400}$ \u2248 0.0162. "
             f"$z$ = {fr('0.10 - 0.12', '0.0162')} \u2248 \u22121.23 and $z$ \u2248 1.23. Table: 0.8907 \u2212 "
             f"0.1093 = <b>0.7814</b>. Calculator: {zcalc('0.10', '0.14', '0.12', '0.0162')} = <b>0.7830</b>.")
    A("5.4", f"(a) $\\hat{{p}}$ = {fr(94, 120)} \u2248 0.7833. 10%: the district is large (at least 1,200 "
             "students) \u2713. Large Counts: 120(0.85) = 102 and 120(0.15) = 18 \u2713. "
             "(b) $\\sigma_{\\hat{p}} = \\sqrt{0.85(0.15)/120}$ \u2248 0.0326. "
             f"$z$ = {fr('0.7833 - 0.85', '0.0326')} \u2248 \u22122.05. Table: <b>0.0202</b>. Calculator: "
             f"{zcalc('-1E99', '0.7833', '0.85', '0.0326')} = <b>0.0204</b>. (c) Yes. If 85% really graduated on "
             "time, a sample result this low would happen only about 2% of the time, so there is good reason to "
             "doubt the claim.")
    A("5.5", "We need the $z$ with area 0.90 to its left: $z$ \u2248 1.28 (table). "
             "$\\hat{p}$ = 0.35 + 1.28(0.0337) \u2248 <b>0.3931</b>. Calculator: "
             f"{C('invNorm(0.90, 0.35, 0.0337)')} = <b>0.3932</b>.")

    # ---------------- Checkpoint 6
    s.extend(ah("Checkpoint 6"))
    A("6.1", f"$\\mu_{{\\bar{{x}}}}$ = <b>80</b> and $\\sigma_{{\\bar{{x}}}}$ = {fr(12, '\\sqrt{36}')} = "
             f"{fr(12, 6)} = <b>2</b> (assuming the population is at least 10 \u00d7 36 = 360).")
    A("6.2", f"(a) {fr(20, '\\sqrt{n}')} = 5 gives $\\sqrt{{n}}$ = 4, so $n$ = <b>16</b>. (b) To halve the "
             "standard deviation, use 4 times the sample: $n$ = <b>64</b> (check: 20/8 = 2.5).")
    A("6.3", f"$\\sigma_{{\\bar{{x}}}}$ = {fr(100, '\\sqrt{25}')} = 20. $z$ = {fr('530 - 500', 20)} = 1.50. "
             "$P(Z > 1.50)$ = 1 \u2212 0.9332 = <b>0.0668</b>.")
    A("6.4", f"(a) $z$ = {fr('38 - 40', 5)} = \u22120.40. $P(Z < {{-}}0.40)$ = <b>0.3446</b>. (b) The population is "
             f"normal, so $\\bar{{x}}$ is normal with $\\sigma_{{\\bar{{x}}}}$ = {fr(5, '\\sqrt{8}')} \u2248 1.7678. "
             f"$z$ = {fr('38 - 40', '1.7678')} \u2248 \u22121.13. Table: <b>0.1292</b>. Calculator: "
             f"{zcalc('-1E99', '38', '40', '1.7678')} = <b>0.1290</b>. (c) The mean of 8 batteries is less variable "
             "than one battery (SD 1.77 instead of 5), so it is less likely to be as far as 2 hours below 40.")
    A("6.5", f"$\\sigma_{{\\bar{{x}}}}$ = {fr(4, '\\sqrt{9}')} \u2248 1.3333. The $z$ with area 0.05 to its left is "
             "about \u22121.645 (halfway between \u22121.64 and \u22121.65 in the table). "
             "$c$ = 250 \u2212 1.645(1.3333) \u2248 <b>247.81 ml</b>. Calculator: "
             f"{C('invNorm(0.05, 250, 1.3333)')} = 247.81.")

    # ---------------- Checkpoint 7
    s.extend(ah("Checkpoint 7"))
    A("7.1", "(a) Yes: the population is normal, so $\\bar{x}$ is normal for any $n$. (b) No: the population is "
             "not normal and $n$ = 8 is small. (c) Yes: $n$ = 60 \u2265 30, so the CLT applies. (d) No: $n$ = 12 is "
             "small and the sample suggests the population is skewed.")
    A("7.2", "$n$ = 100 \u2265 30, so by the CLT the shape is <b>approximately normal</b>. Center: "
             "$\\mu_{\\bar{x}}$ = <b>2.6 people</b>. Spread: $\\sigma_{\\bar{x}}$ = 1.4/$\\sqrt{100}$ = "
             "<b>0.14 people</b> (the city has far more than 1,000 households).")
    A("7.3", "The CLT is about the sampling distribution of the <b>sample mean</b>, not about the data. The 100 "
             "incomes in the sample look like the population of incomes, which is skewed right. It is the mean "
             "income $\\bar{x}$ (over many samples) that is approximately normal.")
    A("7.4", f"$n$ = 45 \u2265 30, CLT. $\\sigma_{{\\bar{{x}}}}$ = {fr(18, '\\sqrt{45}')} \u2248 2.6833. "
             f"$z$ = {fr('35 - 32', '2.6833')} \u2248 1.12. Table: 1 \u2212 0.8686 = <b>0.1314</b>. Calculator: "
             f"{zcalc('35', '1E99', '32', '2.6833')} = <b>0.1318</b>.")
    A("7.5", f"Total > 7,000 means $\\bar{{x}}$ > {fr('7{,}000', 160)} = 43.75. $n$ = 160 \u2265 30, CLT. "
             f"$\\sigma_{{\\bar{{x}}}}$ = {fr(10, '\\sqrt{160}')} \u2248 0.7906. "
             f"$z$ = {fr('43.75 - 42', '0.7906')} \u2248 2.21. Table: 1 \u2212 0.9864 = <b>0.0136</b>. "
             f"Calculator: {zcalc('43.75', '1E99', '42', '0.7906')} = <b>0.0134</b>.")

    # ---------------- Checkpoint 8
    s.extend(ah("Checkpoint 8"))
    A("8.1", "Mean = 0.6 \u2212 0.5 = <b>0.1</b>. SD = $\\sqrt{0.6(0.4)/100 + 0.5(0.5)/100} = "
             "\\sqrt{0.0024 + 0.0025} = \\sqrt{0.0049}$ = <b>0.07</b>. Counts 60, 40, 50, 50 are all \u2265 10, "
             "so the shape is approximately normal.")
    A("8.2", "No. $n_1(1-p_1)$ = 50(0.1) = 5 < 10, so the Large Counts condition fails for sample 1.")
    A("8.3", "Mean = 0.05 \u2212 0.03 = 0.02. SD = $\\sqrt{0.05(0.95)/400 + 0.03(0.97)/400} = "
             "\\sqrt{0.00011875 + 0.00007275}$ \u2248 0.0138. Counts 20, 380, 12, 388 \u2713; large outputs, 10% "
             f"\u2713. \u201cNo larger\u201d means $\\hat{{p}}_1 - \\hat{{p}}_2 \\leq 0$: "
             f"$z$ = {fr('0 - 0.02', '0.0138')} \u2248 \u22121.45. Table: <b>0.0735</b>. Calculator: "
             f"{zcalc('-1E99', '0', '0.02', '0.0138')} = <b>0.0736</b>.")
    A("8.4", "(a) Mean = 0.4 \u2212 0.4 = <b>0</b>. SD = $\\sqrt{0.4(0.6)/150 + 0.4(0.6)/150} = \\sqrt{0.0032}$ "
             f"\u2248 <b>0.0566</b>. (b) Counts 60 and 90 for each school \u2713. $z$ = {fr('0.12 - 0', '0.0566')} "
             "\u2248 2.12. Table: 1 \u2212 0.9830 = <b>0.0170</b>. Calculator: "
             f"{zcalc('0.12', '1E99', '0', '0.0566')} = 0.0170. (c) Yes. If the schools really had the same "
             "proportion, a difference of 0.12 or more would happen only about 1.7% of the time, so it suggests a "
             "real difference.")

    # ---------------- Checkpoint 9
    s.extend(ah("Checkpoint 9"))
    A("9.1", "Both populations are normal, so the shape is <b>normal</b>. Mean = 50 \u2212 45 = <b>5</b>. "
             "SD = $\\sqrt{8^2/16 + 6^2/9} = \\sqrt{4 + 4} = \\sqrt{8}$ \u2248 <b>2.8284</b>.")
    A("9.2", "No. The population shapes are unknown, so both samples must be at least 30, but $n_2$ = 20.")
    A("9.3", "Both samples are at least 30, so the shape is approximately normal (CLT). Mean = 30 \u2212 26 = 4. "
             "SD = $\\sqrt{12^2/50 + 10^2/60} = \\sqrt{2.88 + 1.6667}$ \u2248 2.1323. "
             f"$z$ = {fr('6 - 4', '2.1323')} \u2248 0.94. Table: 1 \u2212 0.8264 = <b>0.1736</b>. Calculator: "
             f"{zcalc('6', '1E99', '4', '2.1323')} = <b>0.1741</b>.")
    A("9.4", "Mean = 0. SD = $\\sqrt{10^2/40 + 10^2/40} = \\sqrt{5}$ \u2248 2.2361. Both $n$ = 40 \u2265 30, "
             "so approximately normal. \u201cDiffer by 5 or more\u201d means the difference is \u2265 5 or "
             f"\u2264 \u22125. $z$ = {fr(5, '2.2361')} \u2248 2.24, so the answer is 2(1 \u2212 0.9875) = "
             f"<b>0.0250</b>. Calculator: 2 \u00d7 {zcalc('5', '1E99', '0', '2.2361')} = <b>0.0253</b>.")

    # ---------------- Mixed
    s.extend(ah("Mixed Practice"))
    A("M1", "<b>B</b>. It comes from the sample of 50 students.")
    A("M2", "<b>D</b>. Mean $p$ = 0.20; SD = $\\sqrt{0.20(0.80)/400} = \\sqrt{0.0004}$ = 0.02.")
    A("M3", "<b>A</b>. $\\sigma/\\sqrt{100} = \\sigma/10$ is half of $\\sigma/\\sqrt{25} = \\sigma/5$.")
    A("M4", "<b>C</b>. $n$ = 64 \u2265 30, so by the CLT the shape is approximately normal; SD = "
            "10/$\\sqrt{64}$ = 10/8 = 1.25.")
    A("M5", "<b>E</b>. 80(0.85) = 68 and 80(0.15) = 12 are both \u2265 10. The others have an expected count "
            "below 10: 8, 5, 6 and 5.")
    A("M6", "<b>C</b>. Larger random samples reduce variability; they do not change bias or the population.")
    A("M7", "(a) Mean = <b>0.28</b>. 10%: 300 \u2264 15,000 \u2713. SD = $\\sqrt{0.28(0.72)/300}$ \u2248 "
            "<b>0.0259</b>. (b) 300(0.28) = 84 and 300(0.72) = 216 are both \u2265 10. "
            f"(c) $z$ = {fr('0.33 - 0.28', '0.0259')} \u2248 1.93. Table: 1 \u2212 0.9732 = <b>0.0268</b>. "
            f"Calculator: {zcalc('0.33', '1E99', '0.28', '0.0259')} = 0.0268. (d) $z$ \u2248 \u22121.16 and "
            "1.16. Table: 0.8770 \u2212 0.1230 = <b>0.7540</b>. Calculator: "
            f"{zcalc('0.25', '0.31', '0.28', '0.0259')} = <b>0.7533</b>.")
    A("M8", "(a) Waiting times are skewed right, not normal, so a normal model for one customer is wrong. "
            "(b) $n$ = 40 \u2265 30, so by the CLT $\\bar{x}$ is <b>approximately normal</b> with mean <b>6</b> "
            "and SD 5/$\\sqrt{40}$ \u2248 <b>0.7906</b> minutes (the bank has far more than 400 customers). "
            f"(c) $z$ = {fr('7 - 6', '0.7906')} \u2248 1.26. Table: 1 \u2212 0.8962 = <b>0.1038</b>. Calculator: "
            f"{zcalc('7', '1E99', '6', '0.7906')} = <b>0.1030</b>. (d) No. With $n$ = 10 < 30 and a skewed "
            "population, the sampling distribution of $\\bar{x}$ is still skewed, so a normal calculation is not "
            "justified.")
    A("M9", f"(a) $\\mu$ = {fr('1 + 2 + 4 + 9', 4)} = <b>4</b>. (b) {{1, 2}}: 1.5; {{1, 4}}: 2.5; {{1, 9}}: 5; "
            f"{{2, 4}}: 3; {{2, 9}}: 5.5; {{4, 9}}: 6.5. Mean of $\\bar{{x}}$ = {fr('1.5 + 2.5 + 5 + 3 + 5.5 + 6.5', 6)}"
            f" = {fr(24, 6)} = 4 = $\\mu$, so $\\bar{{x}}$ is unbiased. (c) Within 1 of 4 means 3 \u2264 "
            f"$\\bar{{x}}$ \u2264 5: the values 5 and 3, so {fr(2, 6)} \u2248 <b>0.3333</b>. (d) Minimums: 1, 1, 1, "
            f"2, 2, 4. Mean = {fr(11, 6)} \u2248 <b>1.833</b>, which is greater than 1. The sample minimum is "
            "<b>biased</b>: it tends to overestimate the population minimum.")
    A("M10", "(a) Mean = 0.30 \u2212 0.20 = <b>0.10</b>. SD = $\\sqrt{0.30(0.70)/150 + 0.20(0.80)/120} = "
             "\\sqrt{0.0014 + 0.0013333}$ \u2248 <b>0.0523</b>. (b) Counts 45, 105, 24, 96 are all \u2265 10; both "
             "schools are large (10%). (c) B higher means $\\hat{p}_A - \\hat{p}_B < 0$. "
             f"$z$ = {fr('0 - 0.10', '0.0523')} \u2248 \u22121.91. Table: <b>0.0281</b>. Calculator: "
             f"{zcalc('-1E99', '0', '0.10', '0.0523')} = <b>0.0279</b>.")
    A("M11", "(a) Mean = 24 \u2212 21 = <b>3 cm</b>. SD = $\\sqrt{4^2/20 + 3^2/20} = \\sqrt{0.8 + 0.45} = "
             "\\sqrt{1.25}$ \u2248 <b>1.1180 cm</b>. (b) Both populations are normal, so the difference of the "
             f"sample means is normal for any sample sizes. (c) $P(\\bar{{x}}_A - \\bar{{x}}_B \\leq 1)$: "
             f"$z$ = {fr('1 - 3', '1.1180')} \u2248 \u22121.79. Table: <b>0.0367</b>. Calculator: "
             f"{zcalc('-1E99', '1', '3', '1.1180')} = <b>0.0368</b>. (d) $P(\\bar{{x}}_A - \\bar{{x}}_B < 0)$: "
             f"$z$ = {fr('0 - 3', '1.1180')} \u2248 \u22122.68. Table: <b>0.0037</b>. Calculator: "
             f"{zcalc('-1E99', '0', '3', '1.1180')} = <b>0.0036</b>.")
    A("M12", f"(a) $\\hat{{p}}$ = {fr(30, 500)} = <b>0.06</b>. Random sample \u2713; 10%: 500 \u2264 0.10(20,000) "
             "= 2,000 \u2713; Large Counts: 500(0.04) = 20 and 500(0.96) = 480 \u2713. (b) Mean = <b>0.04</b>; "
             "SD = $\\sqrt{0.04(0.96)/500} = \\sqrt{0.0000768}$ \u2248 <b>0.00876</b>.")
    s.append(RP(f"(c) $z$ = {fr('0.06 - 0.04', '0.00876')} \u2248 2.28. Table: 1 \u2212 0.9887 = <b>0.0113</b>. "
             f"Calculator: {zcalc('0.06', '1E99', '0.04', '0.00876')} = <b>0.0112</b>. (d) Yes. If only 4% were "
             "defective, a sample proportion of 0.06 or more would happen only about 1% of the time, so this is "
             "convincing evidence that more than 4% are defective. (e) With $n$ = 125 the SD doubles to "
             "$\\sqrt{0.04(0.96)/125}$ \u2248 0.0175 (one-fourth the sample, twice the spread). But 125(0.04) = 5 "
             "< 10, so the Large Counts condition fails and a normal distribution should not be used.", ans_cont))
    s[-2:] = [KeepTogether(s[-2:])]
    return s
