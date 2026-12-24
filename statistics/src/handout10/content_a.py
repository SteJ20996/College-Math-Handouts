"""Front matter and Parts 1-3 of Statistics Handout 10 (Chi-Square Tests and Inference for Slope)."""
import os
from lib import *
import data10 as D

F = lambda n: os.path.join(FIGDIR, n + ".png")


def C(s):
    """Calculator command in monospace."""
    return f'<font name="Mono" size="9.5">{s}</font>'


def part_head(key, title, need=160):
    return [CondPageBreak(need), Marker(key), Paragraph(title, h_part)]


def sec(t):
    return Paragraph(rich(t, 12.5), h_sec)


def fr(a, b):
    """Stacked fraction."""
    return f"$\\dfrac{{{a}}}{{{b}}}$"


def sq(a, b):
    """Square root of a stacked fraction, with a full root bar."""
    return f"$\\sqrt{{\\dfrac{{{a}}}{{{b}}}}}$"


X2 = "$\\chi^2$"
CHI = "\u03c7\u00b2"          # for calculator command names


def comp(o, e):
    """One chi-square component written as a stacked fraction."""
    return f"$\\dfrac{{({o} - {e})^2}}{{{e}}}$"


def four_steps():
    return box("The four-step process (the same as in Handouts 8 and 9)", [
        "* <b>State:</b> the hypotheses, the significance level $\\alpha$, and what the parameters mean in context. "
        "For an interval, the parameter and the confidence level.",
        "* <b>Plan:</b> name the procedure (for example, \u201cchi-square test for goodness of fit\u201d) and check "
        "its conditions with numbers.",
        "* <b>Do:</b> the calculations: the test statistic, degrees of freedom and P-value, or the interval.",
        "* <b>Conclude:</b> compare the P-value with $\\alpha$ and answer the question in context."], "green")


def obs_table(rows, cols, data, col_w=None, first_w=None, caption_text=None, totals=True, key=None, exp=None):
    """Two-way table of counts, with totals. If exp is given, expected counts are shown in parentheses."""
    hdr = [""] + list(cols) + (["Total"] if totals else [])
    out = [hdr]
    for i, (r, vals) in enumerate(zip(rows, data)):
        line = [f"<b>{r}</b>"]
        for j, v in enumerate(vals):
            if exp is not None:
                line.append(f"{v} ({exp[i][j]:.2f})")
            else:
                line.append(str(v))
        if totals:
            line.append(str(sum(vals)))
        out.append(line)
    if totals:
        ct = [sum(data[i][j] for i in range(len(data))) for j in range(len(cols))]
        out.append(["<b>Total</b>"] + [str(c) for c in ct] + [str(sum(ct))])
    n = len(hdr)
    first_w = first_w or 110
    col_w = col_w or min(80, (TEXT_W - first_w - 20) / (n - 1))
    return table(out, col_widths=[first_w] + [col_w] * (n - 1), caption_text=caption_text,
                 align_left_cols=(0,), key=key)


# ------------------------------------------------------------------ front
def front(m):
    title_st = ParagraphStyle("t", fontName="Sans-Bold", fontSize=24, leading=30, textColor=NAVY, alignment=TA_CENTER)
    pre_st = ParagraphStyle("pre", fontName="Sans", fontSize=12, leading=16, textColor=BLUE, alignment=TA_CENTER)
    sub_st = ParagraphStyle("sub", fontName="Sans", fontSize=11.5, leading=15, textColor=BLUE, alignment=TA_CENTER)
    s = [Spacer(1, 6), Paragraph("Statistics Handout 10", pre_st), Spacer(1, 6),
         Paragraph("Chi-Square Tests and Inference for Slope", title_st), Spacer(1, 4),
         Paragraph("Tests for categorical data, and t procedures for the slope of a regression line", sub_st),
         Spacer(1, 8)]
    s.append(box("What you will learn", [
        "* How to compare observed counts with expected counts, and how to use the chi-square statistic and the "
        "chi-square distributions",
        "* The chi-square test for goodness of fit (one categorical variable)",
        "* Expected counts in a two-way table, and the chi-square tests for homogeneity and for independence",
        "* How to choose the right chi-square test, and how to do a follow-up analysis with the components",
        "* The regression model, the sampling distribution of the slope $b$, and the conditions for inference",
        "* A t-interval and a t-test for the slope $\\beta$ of the population regression line, using computer "
        "output"], "key"))
    s.append(box("How to use this handout", [
        "Read each part in order. After each new idea there is a <b>Worked Example</b> with every step shown, "
        "followed by a <b>Checkpoint</b> of practice problems that go from easy to hard. Try every problem before you "
        "look at the answers.",
        "Parts 1 to 6 use counts and two-way tables (Handouts 1 and 3) and the logic of significance tests (Handout "
        "8). Parts 7 to 9 use the least-squares line and computer regression output (Handout 3) and the $t$ "
        "procedures (Handout 9). Expected counts are rounded to 2 decimal places, and $\\chi^2$ and $t$ statistics "
        "to 2 decimal places. A <b>chi-square table</b> and a <b>t table</b> are at the end of the handout. "
        f"Calculator commands are shown like this: {C(CHI + 'GOF-Test')}. At the end there is a <b>Mixed "
        "Practice</b> set with exam-style multiple-choice and free-response questions, a <b>Summary</b>, and full "
        "<b>Answers</b>."], "green"))
    head = Paragraph("Contents", ParagraphStyle("ch", fontName="Sans-Bold", fontSize=13, textColor=BLUE,
                                                spaceBefore=4, spaceAfter=6))
    s.append(head)
    toc = [("p1", "Part 1. Observed and Expected Counts"),
           ("p2", "Part 2. The Chi-Square Distributions"),
           ("p3", "Part 3. The Chi-Square Test for Goodness of Fit"),
           ("p4", "Part 4. Two-Way Tables and Expected Counts"),
           ("p5", "Part 5. The Chi-Square Test for Homogeneity"),
           ("p6", "Part 6. The Chi-Square Test for Independence"),
           ("p7", "Part 7. The Regression Model and Its Conditions"),
           ("p8", "Part 8. A Confidence Interval for the Slope"),
           ("p9", "Part 9. A Significance Test for the Slope"),
           ("mx", "Mixed Practice"), ("sm", "Summary of Key Ideas"), ("an", "Answers with Steps"),
           ("ct", "Table: Chi-Square Distribution Critical Values"),
           ("tt", "Table: t Distribution Critical Values")]
    for k, t in toc:
        s.append(TOCLine(t, m.get(k, 0)))
    s.append(PageBreak())
    return s


# ------------------------------------------------------------------ Part 1
def part1():
    s = part_head("p1", "Part 1. Observed and Expected Counts")
    s += [sec("1.1 A claim about one categorical variable"),
          P("In Handout 8 we tested a claim about <b>one</b> proportion, such as \u201c40% of the voters support the "
            "plan\u201d. Often a categorical variable has more than two categories, and a claim gives a proportion "
            "for <b>each</b> category. For example, a candy company says that its bags of fruit chews contain"),
          table([["Color", "Red", "Orange", "Yellow", "Green", "Purple"],
                 ["Claimed proportion", "0.25", "0.20", "0.20", "0.15", "0.20"]],
                col_widths=[120, 62, 62, 62, 62, 62], align_left_cols=(0,),
                caption_text="The company\u2019s claim about the color distribution.", key="t_chew"),
          P("To check a claim like this, we take a random sample and count how many items fall in each category. These "
            "are the <b>observed counts</b>. Then we work out how many items we would <b>expect</b> in each category "
            "if the claim were true."),
          box("Expected counts for one categorical variable", [
              disp("\\mathrm{expected\\ count} = n \\times p_i", size=12, space=2),
              "Here $n$ is the sample size and $p_i$ is the claimed proportion for category $i$. Expected counts do "
              "<b>not</b> have to be whole numbers. They always add up to $n$, just like the observed counts."],
              "key")]
    s += example("1.1", "Expected counts", [
        "A random sample of 200 fruit chews is taken from a large batch. Find the expected count of each color if "
        "the company\u2019s claim (Table [[t_chew]]) is true."], [
        P("Multiply the sample size by each claimed proportion:", step),
        table([["Color", "Red", "Orange", "Yellow", "Green", "Purple", "Total"],
               ["Expected count", "200(0.25) = 50", "200(0.20) = 40", "40", "200(0.15) = 30", "40", "200"]],
              col_widths=[90, 70, 70, 44, 70, 44, 44], align_left_cols=(0,), font_size=9),
        P("The expected counts add up to 200, the sample size. This is a good check of your work.", step)])
    s += [sec("1.2 The chi-square statistic"),
          P("The observed counts will almost never equal the expected counts, even when the claim is true, because "
            "random samples vary. The question is whether the differences are <b>larger than chance alone</b> "
            "would usually make. To measure the total difference we use one number, the <b>chi-square "
            "statistic</b> (\u03c7 is the Greek letter chi, said \u201ckye\u201d)."),
          box("The chi-square statistic", [
              disp("\\chi^2 = \\sum \\dfrac{(\\mathrm{Observed} - \\mathrm{Expected})^2}{\\mathrm{Expected}}",
                   size=12.5, space=2),
              "* Add one term, called a <b>component</b>, for every category (or every cell of a table).",
              "* Always use <b>counts</b>, never proportions or percents.",
              "* $\\chi^2$ is never negative. $\\chi^2$ = 0 only when every observed count equals its expected count.",
              "* A <b>larger</b> $\\chi^2$ means the observed counts are <b>farther</b> from the expected counts, so "
              "the data give more evidence against the claim."], "key"),
          P("Why this formula? Squaring makes every difference positive, so differences above and below the expected "
            "count do not cancel out. Dividing by the expected count measures each difference <b>relative</b> to the "
            "size of the expected count: a difference of 8 is large when we expect 30, but small when we expect "
            "3,000.")]
    s += example("1.2", "Computing chi-square", [
        side([P("The random sample of 200 fruit chews gave these observed counts: red 42, orange 48, yellow 35, green "
                "38, purple 37. Compute the chi-square statistic. Which color contributes the most?", step)],
             [figure(F("chew"), "Observed and expected counts of the 200 chews.", width=TEXT_W * 0.47,
                     key="f_chew")], TEXT_W * 0.5)], [
        table([["Color", "Observed", "Expected", "Component (O \u2212 E)$^2$/E"],
               ["Red", "42", "50", comp(42, 50) + " = 1.280"],
               ["Orange", "48", "40", comp(48, 40) + " = 1.600"],
               ["Yellow", "35", "40", comp(35, 40) + " = 0.625"],
               ["Green", "38", "30", comp(38, 30) + " = 2.133"],
               ["Purple", "37", "40", comp(37, 40) + " = 0.225"],
               ["Total", "200", "200", "$\\chi^2$ = 5.86"]],
              col_widths=[70, 70, 70, 200], caption_text="Components of the chi-square statistic for the chews.",
              key="t_chewc"),
        P("$\\chi^2$ = 1.280 + 1.600 + 0.625 + 2.133 + 0.225 = <b>5.86</b>. <b>Green</b> contributes the most "
          "(2.133): there were 38 green chews, but only 30 were expected. Is 5.86 a large value? To answer that, "
          "we need the distribution of $\\chi^2$ when the claim is true (Part 2).", step)])
    s += checkpoint(1, [
        ("1.1", "A spinner has four colors. The maker says the spinner lands on blue 40% of the time, red 30%, green "
                "20% and yellow 10%. A student spins it 150 times. Find the expected count for each color."),
        ("1.2", "Compute the chi-square statistic for these counts.", [], [
            table([["Category", "A", "B", "C"], ["Observed", "30", "45", "25"], ["Expected", "25", "50", "25"]],
                  col_widths=[80, 60, 60, 60], align_left_cols=(0,))]),
        ("1.3", "True or false? Explain each answer.",
         ["The chi-square statistic can be negative when the observed counts are smaller than the expected counts.",
          "If every observed count equals its expected count, then $\\chi^2$ = 0.",
          "We can compute $\\chi^2$ with the sample proportions instead of the counts.",
          "The expected counts must be whole numbers."]),
        ("1.4", "A six-sided die is rolled 90 times. If the die is fair, each face has probability 1/6. The counts "
                "of faces 1 to 6 are 12, 16, 20, 11, 14 and 17.",
         ["Find the expected count for each face if the die is fair.",
          "Compute the chi-square statistic. Which face contributes the most?"]),
        ("1.5", "For a sample of 100 people in three categories, the claimed proportions are 0.5, 0.3 and 0.2. The "
                "observed counts are 50, 30 and 20.",
         ["Find $\\chi^2$ without a calculator. Explain your answer.",
          "Another sample has observed counts 40, 36 and 24. Find $\\chi^2$.",
          "A third sample of <b>200</b> people has observed counts 80, 72 and 48: the same proportions as in (b). "
          "Find $\\chi^2$ and compare it with (b). What does this tell you about using proportions instead of "
          "counts?"])])
    return s


# ------------------------------------------------------------------ Part 2
def part2():
    s = part_head("p2", "Part 2. The Chi-Square Distributions", need=140)
    s += [sec("2.1 The shape of a chi-square distribution"),
          P("If the claim is true and the sample is random, the values of $\\chi^2$ from many samples follow "
            "(approximately) a <b>chi-square distribution</b>. Like the $t$ distributions, there is a different "
            "chi-square distribution for each number of <b>degrees of freedom</b> (df)."),
          box("The chi-square distributions", [
              "* A chi-square curve starts at 0 and takes only <b>positive</b> values.",
              "* It is <b>skewed to the right</b>. As df increases, it becomes less skewed and more spread out.",
              "* The mean of a chi-square distribution is equal to its df. For df > 2, the peak is at df \u2212 2.",
              "* For a test about one categorical variable with $k$ categories, df = $k$ \u2212 1. (The counts must "
              "add up to $n$, so once $k$ \u2212 1 counts are known, the last one is fixed.)"], "key"),
          figure(F("chidists"), "Four chi-square distributions. The dots mark the peaks at df \u2212 2.",
                 width=TEXT_W * 0.8, key="f_cd"),
          sec("2.2 P-values from the chi-square table and the calculator"),
          P("A large $\\chi^2$ is evidence against the claim, so the P-value is always the area to the <b>right</b> "
            "of the observed $\\chi^2$ under the chi-square curve with the right df. There is no \u201ctwo-sided\u201d "
            "chi-square test."),
          box("Finding a chi-square P-value", [
              "* <b>Table</b> (at the end of the handout): go to the row for df. Find the two entries that bracket your "
              "$\\chi^2$. The P-value is between the tail probabilities $p$ at the top of those two columns. If "
              "$\\chi^2$ is smaller than every entry in the row, P-value > 0.25; if it is larger than every entry, "
              "P-value < 0.0005.",
              f"* <b>Calculator:</b> {C(CHI + 'cdf(lower, upper, df)')} with lower = $\\chi^2$ and upper = 1E99."],
              "key")]
    s += example("2.1", "The P-value for the fruit chews", [
        side([P("In Example 1.2, $\\chi^2$ = 5.86 with 5 categories. Find the P-value with the table and with a "
                "calculator, and interpret it.", step),
              labeled("Solution.", "df = 5 \u2212 1 = 4. In the row df = 4, 5.86 is between 5.39 ($p$ = 0.25) and 5.99 "
                      "($p$ = 0.20), so <b>0.20 < P-value < 0.25</b>. Calculator: "
                      f"{C(CHI + 'cdf(5.86, 1E99, 4)')} = <b>0.2099</b>. With the unrounded $\\chi^2$ = 5.8633 "
                      "the P-value is 0.2096.")],
             [figure(F("chew_p"), "The P-value is the area to the right of 5.86.", width=TEXT_W * 0.42,
                     key="f_chp")], TEXT_W * 0.56)], [
        labeled("Interpret.", "If the company\u2019s claim is true, there is about a 0.21 probability of getting a "
                "$\\chi^2$ of 5.86 or larger in a random sample of 200 chews, just by chance. This is not unusual, "
                "so these data do not give convincing evidence against the claim.")])
    s += example("2.2", "Table ranges and critical values", [
        "(a) Find the P-value for $\\chi^2$ = 14.2 with df = 5. (b) Find the value $\\chi^{2*}$ that a "
        "chi-square statistic with df = 3 must pass to give a P-value below $\\alpha$ = 0.05."], [
        labeled("(a)", "In the row df = 5, 14.2 is between 13.39 ($p$ = 0.02) and 15.09 ($p$ = 0.01), so "
                f"<b>0.01 < P-value < 0.02</b>. Calculator: {C(CHI + 'cdf(14.2, 1E99, 5)')} = <b>0.0144</b>."),
        side([labeled("(b)", "In the row df = 3 and the column $p$ = 0.05: $\\chi^{2*}$ = <b>7.81</b> (calculator: "
                      "7.815). Any $\\chi^2$ larger than 7.815 has a P-value less than 0.05 (Figure [[f_cs]]). Notice that "
                      "7.815 is much larger than the mean of the distribution, df = 3.")],
             [figure(F("chistar"), "5% of the area is to the right of 7.815.", width=TEXT_W * 0.4, key="f_cs")],
             TEXT_W * 0.58)])
    s += checkpoint(2, [
        ("2.1", "True or false? Explain each answer.",
         ["Chi-square distributions are skewed to the left.",
          "The mean of the chi-square distribution with df = 6 is 6.",
          "As df increases, a chi-square curve moves to the right and spreads out.",
          "A chi-square P-value is the area to the left of the observed $\\chi^2$."]),
        ("2.2", "Give a range for each P-value from the chi-square table, then find it with a calculator.",
         ["$\\chi^2$ = 7.2, df = 2", "$\\chi^2$ = 3.1, df = 4", "$\\chi^2$ = 19.8, df = 8",
          "$\\chi^2$ = 30.5, df = 10"]),
        ("2.3", "Find the critical value $\\chi^{2*}$ for each case: (a) df = 1, $\\alpha$ = 0.05; (b) df = 4, "
                "$\\alpha$ = 0.01; (c) df = 6, $\\alpha$ = 0.10."),
        ("2.4", "A test has 6 categories, and $\\chi^2$ = 4.5. Without using the table, explain why the P-value "
                "must be large. (Hint: compare $\\chi^2$ with the mean of its distribution.) Then find the P-value."),
        ("2.5", "Two tests both give $\\chi^2$ = 9.0. One has df = 2 and the other has df = 8.",
         ["Find both P-values.",
          "Explain why the same $\\chi^2$ is strong evidence in one test and weak evidence in the other."])])
    return s


# ------------------------------------------------------------------ Part 3
def part3():
    s = part_head("p3", "Part 3. The Chi-Square Test for Goodness of Fit", need=140)
    s += [sec("3.1 The test"),
          P("We now put Parts 1 and 2 together. A <b>chi-square test for goodness of fit</b> uses data from one "
            "random sample to test a claim about the distribution of <b>one categorical variable</b> in a "
            "population."),
          box("Chi-square test for goodness of fit", [
              "<b>Hypotheses.</b> $H_0$: the claimed distribution is correct ($p_1$ = \u2026, $p_2$ = \u2026, "
              "\u2026, with the claimed values). $H_a$: the claimed distribution is not correct (at least two of "
              "the $p_i$ are different from the claim).",
              "<b>Conditions.</b>",
              "* <b>Random:</b> the data come from a random sample (or a randomized experiment).",
              "* <b>10%:</b> when sampling without replacement, $n \\leq 0.10N$.",
              "* <b>Large Counts:</b> <b>all expected counts are at least 5</b>. (Check the expected counts, not "
              "the observed counts.)",
              disp("\\chi^2 = \\sum \\dfrac{(\\mathrm{O} - \\mathrm{E})^2}{\\mathrm{E}}, \\qquad "
                   "\\mathrm{df} = \\mathrm{number\\ of\\ categories} - 1", size=12, space=2),
              f"<b>Calculator:</b> put the observed counts in L1 and the expected counts in L2, then "
              f"{C('STAT, TESTS, ' + CHI + 'GOF-Test')} with Observed: L1, Expected: L2 and df. The calculator "
              "also gives the list of components (CNTRB)."], "key"),
          P("Why at least two? The proportions must add up to 1, so if one $p_i$ is different from its claimed "
            "value, at least one other must be different too. Like the other tests in this course, we never "
            "\u201caccept\u201d $H_0$: a large P-value only means the data are consistent with the claim.")]
    s += example("3.1", "A genetic model for flower color", [
        side([P("A genetic model says that, in one kind of flower, a certain cross gives red, pink and white flowers "
                "in the ratio 1 : 2 : 1, so $p_{\\mathrm{red}}$ = 0.25, $p_{\\mathrm{pink}}$ = 0.50 and "
                "$p_{\\mathrm{white}}$ = 0.25. A plant breeder grows a large crop from this cross and checks a random "
                "sample of 200 seedlings: 38 red, 88 pink and 74 white. Do the data give convincing evidence at the "
                "$\\alpha$ = 0.05 level that the model is not correct?", step)],
             [figure(F("flower"), "Observed and expected counts.", width=TEXT_W * 0.33, key="f_fl")], TEXT_W * 0.64)], [
        labeled("State.", "$H_0$: $p_{\\mathrm{red}}$ = 0.25, $p_{\\mathrm{pink}}$ = 0.50, $p_{\\mathrm{white}}$ = "
                "0.25. $H_a$: at least two of these proportions are different from the model. Here $p$ is the true "
                "proportion of all seedlings from this cross with each color. $\\alpha$ = 0.05."),
        labeled("Plan.", "Chi-square test for goodness of fit. Random: random sample \u2713. 10%: 200 is less than 10% "
                "of the seedlings in a large crop \u2713. Large Counts: the expected counts are 200(0.25) = 50, "
                "200(0.50) = 100 and 50, all at least 5 \u2713."),
        labeled("Do.", ""),
        disp("\\chi^2 = \\dfrac{(38 - 50)^2}{50} + \\dfrac{(88 - 100)^2}{100} + \\dfrac{(74 - 50)^2}{50} "
             "= 2.88 + 1.44 + 11.52 = 15.84", size=11.5),
        P("df = 3 \u2212 1 = 2. In the row df = 2, 15.84 is larger than every entry (the last is 15.20 for $p$ = "
          f"0.0005), so P-value < 0.0005. Calculator: {C(CHI + 'GOF-Test')} gives $\\chi^2$ = 15.84 and P-value = "
          "<b>0.00036</b>.", step),
        labeled("Conclude.", "Because the P-value of 0.00036 is less than $\\alpha$ = 0.05, we reject $H_0$. There is "
                "convincing evidence that the 1 : 2 : 1 model is not correct for the seedlings from this cross.")])
    s += [four_steps(),
          sec("3.2 Follow-up analysis"),
          P("When we reject $H_0$, we want to know <b>where</b> the data differ most from the claim. Look at the "
            "components: the categories with the <b>largest components</b> account for most of $\\chi^2$. Then say "
            "whether the observed count there is larger or smaller than expected."),
          P("In Example 3.1 the components are 2.88 (red), 1.44 (pink) and <b>11.52</b> (white). The white component "
            "is by far the largest: the breeder saw 74 white seedlings but expected only 50. So the biggest "
            "difference from the model is that there are <b>more white</b> seedlings than the model predicts."),
          sec("3.3 When the Large Counts condition fails")]
    s += example("3.2", "Checking the Large Counts condition", [
        "In one country, blood types are claimed to be O 45%, A 40%, B 11% and AB 4%. A hospital wants to test this "
        "claim with a random sample of blood donors. (a) Is the Large Counts condition met for a sample of 100 "
        "donors? (b) For a sample of 125 donors? (c) What could the hospital do with only 100 donors?"], [
        labeled("(a)", "Expected counts: 100(0.45) = 45, 100(0.40) = 40, 100(0.11) = 11 and 100(0.04) = <b>4</b>. "
                "The expected count for AB is less than 5, so the condition is <b>not met</b>."),
        labeled("(b)", "Expected counts: 56.25, 50, 13.75 and 125(0.04) = <b>5</b>. All are at least 5, so the "
                "condition <b>is met</b>. (It does not matter if an <b>observed</b> count is below 5.)"),
        labeled("(c)", "Combine two categories so that every expected count is at least 5, for example B and AB "
                "together (11 + 4 = 15 expected), and test the claim O 45%, A 40%, B or AB 15% with df = 2. "
                "Decide how to combine categories <b>before</b> looking at the results, not by trying several ways and keeping the one with the smallest P-value.")])
    s += [box("Common mistakes in a goodness-of-fit test", [
        "* Using percents or proportions instead of counts in the formula for $\\chi^2$.",
        "* Using df = $n$ \u2212 1. The df is (number of <b>categories</b>) \u2212 1.",
        "* Checking the Large Counts condition with the observed counts instead of the expected counts.",
        "* Writing $H_0$ with sample results. $H_0$ is about the <b>population</b> proportions."], "note")]
    s += checkpoint(3, [
        ("3.1", "A store manager thinks that customers are equally likely to shop on each of the 7 days of the week. "
                "Write the hypotheses for a goodness-of-fit test, and give the df."),
        ("3.2", "A claim says a population has the distribution 50% / 30% / 15% / 5% in four categories. Is the "
                "Large Counts condition met for a random sample of size (a) 80? (b) 100? (c) 60?"),
        ("3.3", "A student wants to know whether a die is fair. She rolls it 120 times and gets these counts:", [], [
            table([["Face", "1", "2", "3", "4", "5", "6"], ["Count", "16", "25", "18", "22", "14", "25"]],
                  col_widths=[60] + [44] * 6, align_left_cols=(0,)),
            RP("Use the four steps to test, at $\\alpha$ = 0.05, whether the die is not fair. (Treat the 120 rolls as "
               "a random sample of all possible rolls.)", ParagraphStyle("pi", parent=body, leftIndent=25))]),
        ("3.4", "A college help desk records the weekday of a random sample of 180 visits from the past year:", [], [
            table([["Day", "Mon", "Tue", "Wed", "Thu", "Fri"], ["Visits", "38", "27", "30", "35", "50"]],
                  col_widths=[60] + [48] * 5, align_left_cols=(0,)),
            RP("(a)&nbsp;&nbsp;Do the data give convincing evidence at $\\alpha$ = 0.05 that visits are not equally "
               "likely on the five weekdays? Use the four steps.", part),
            RP("(b)&nbsp;&nbsp;Which day contributes the most to $\\chi^2$? What would you conclude at "
               "$\\alpha$ = 0.10?", part)]),
        ("3.5", "A student tests a claim of 25% / 25% / 50% for three categories with a random sample of 40. Her "
                "observed counts are 14, 6 and 20. She computes",
         ["Explain her mistake and find the correct $\\chi^2$.",
          "Find the correct P-value. Is there convincing evidence against the claim at $\\alpha$ = 0.05?",
          "Suppose a sample of 400 gave counts 140, 60 and 200 (the same percents). Find $\\chi^2$ and the "
          "P-value. Why is the evidence so much stronger?"],
         [], [disp("\\dfrac{(35 - 25)^2}{25} + \\dfrac{(15 - 25)^2}{25} + \\dfrac{(50 - 50)^2}{50} = 8.0", size=11)])])
    return s
