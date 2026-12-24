"""Parts 7-9 of Statistics Handout 10 (inference for the slope)."""
from content_b import *
from stat10 import regout_rows

SE = "$\\mathrm{SE}_b$"


def output_table(x, y, xname, resp, expl):
    """Regression output in the common textbook layout."""
    rows, s_, r2, r2adj = regout_rows(x, y, xname)
    mono = ParagraphStyle("mo", fontName="Mono", fontSize=9, leading=12)
    lines = [f"{'Predictor':<12}{'Coef':>11}{'SE Coef':>11}{'T':>8}{'P':>8}"]
    for name, c, se, t, p in rows:
        lines.append(f"{name:<12}{c:>11}{se:>11}{t:>8}{p:>8}")
    lines.append("")
    lines.append(f"S = {s_}   R-Sq = {r2}   R-Sq(adj) = {r2adj}")
    txt = "<br/>".join(l.replace(" ", "&nbsp;").replace("-", "\u2212") for l in lines)
    t = Table([[Paragraph(txt, mono)]], colWidths=[TEXT_W * 0.66])
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.7, GRID), ("BACKGROUND", (0, 0), (-1, -1), GRAYROW),
                           ("LEFTPADDING", (0, 0), (-1, -1), 10), ("TOPPADDING", (0, 0), (-1, -1), 6),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    t.hAlign = "CENTER"
    cap = Paragraph(f"Regression output: response <i>y</i> = {resp}, explanatory <i>x</i> = {expl}", caption)
    return KeepTogether([Spacer(1, 4), t, cap])


PI = ParagraphStyle("pic", parent=body, leftIndent=25)


# ------------------------------------------------------------------ Part 7
def part7():
    s = part_head("p7", "Part 7. The Regression Model and Its Conditions", need=150)
    s += [P("In Handout 3 we fitted a least-squares line $\\hat{y} = a + bx$ to a set of data and used it to describe "
            "the pattern. Now the data are a <b>random sample</b> (or come from a randomized experiment), and we want to "
            "learn about the relationship in the whole <b>population</b>. The slope $b$ of the sample line is a "
            "<b>statistic</b>. It changes from sample to sample, just as $\\hat{p}$ and $\\bar{x}$ did in Handouts 7 "
            "to 9."),
          sec("7.1 The population regression line"),
          box("The regression model", [
              "For each value of $x$, the responses $y$ in the population vary around a mean $\\mu_y$. The means lie "
              "on a straight line, the <b>population regression line</b>:",
              disp("\\mu_y = \\alpha + \\beta x", size=13, space=2),
              "* $\\beta$ (beta) is the <b>population slope</b>: the change in the mean of $y$ when $x$ goes up by 1.",
              "* $\\alpha$ (alpha) is the population intercept.",
              "* For each $x$, the values of $y$ are Normal with the <b>same</b> standard deviation $\\sigma$.",
              "The sample line $\\hat{y} = a + bx$ estimates the population line: $a$ estimates $\\alpha$, $b$ "
              "estimates $\\beta$, and the standard deviation of the residuals $s$ estimates $\\sigma$."], "key"),
          figure(F("popline"), "For each x, the responses are Normal around the population line.",
                 width=TEXT_W * 0.52, key="f_pop"),
          sec("7.2 The sampling distribution of the slope"),
          P("Suppose that in a population the true slope is $\\beta$ = 2. The figure below shows the slopes $b$ of many "
            "random samples of 12 points from this population. The slopes vary, but their distribution has a clear "
            "shape, center and spread."),
          figure(F("sim_slopes"), "Left: the least-squares lines of 25 random samples of size 12. Right: the "
                 "slopes b of 2,000 such samples, with a Normal curve.", width=TEXT_W * 0.8, key="f_sim"),
          box("Sampling distribution of $b$", [
              "* <b>Shape:</b> approximately Normal when the conditions below are met.",
              "* <b>Center:</b> the mean of $b$ is $\\beta$, so $b$ is an <b>unbiased</b> estimator of $\\beta$.",
              "* <b>Spread:</b> we estimate the standard deviation of $b$ by the <b>standard error of the slope</b>",
              disp("\\mathrm{SE}_b = \\dfrac{s}{s_x\\sqrt{n - 1}}", size=13, space=2),
              "where $s$ is the standard deviation of the residuals and $s_x$ is the standard deviation of the "
              "$x$-values.",
              "Because we use $\\mathrm{SE}_b$ in place of the true standard deviation, the standardized slope has a "
              "$t$ distribution with <b>df = $n$ \u2212 2</b>:",
              disp("t = \\dfrac{b - \\beta}{\\mathrm{SE}_b}, \\qquad \\mathrm{df} = n - 2", size=12.5, space=2)],
              "key"),
          P(f"The df is $n$ \u2212 2 because we estimate two numbers, $a$ and $b$, before we can find the residuals. The "
            f"formula for {SE} shows three facts: {SE} is <b>smaller</b> when the points are close to the line "
            "(small $s$), when the $x$-values are more <b>spread out</b> (large $s_x$), and when the sample is "
            "<b>larger</b> (large $n$)."),
          sec("7.3 Conditions for regression inference: LINER")]
    s += [box("Conditions (LINER)", [
        "* <b>L</b>inear: the true relationship between $x$ and the mean of $y$ is linear. Check: the scatterplot "
        "shows a linear pattern and the <b>residual plot</b> shows no curved pattern.",
        "* <b>I</b>ndependent: individual observations are independent. Check the 10% condition when sampling "
        "without replacement: $n \\leq 0.10N$.",
        "* <b>N</b>ormal: for each $x$, the responses vary Normally around the line. Check: a dotplot, histogram or "
        "Normal probability plot of the <b>residuals</b> shows no strong skewness and no outliers.",
        "* <b>E</b>qual SD: the spread of $y$ around the line is the same for all $x$. Check: the residual plot has "
        "about the same vertical spread everywhere; there is no \u201cfan\u201d shape.",
        "* <b>R</b>andom: the data come from a random sample or a randomized experiment."], "key"),
        figure(F("resid4"), "Four residual plots (residual against x).", width=TEXT_W * 0.96, key="f_r4")]
    s += example("7.1", "Reading residual plots", [
        "Each residual plot in the figure above comes from a different data set. Which LINER conditions, if any, "
        "does each plot show a problem with?"], [
        labeled("(a)", "Random scatter around 0 with the same spread everywhere. The Linear and Equal SD conditions "
                "look fine."),
        labeled("(b)", "A clear curved pattern (residuals positive, then negative, then positive). The "
                "<b>Linear</b> condition fails: a line is not the right model."),
        labeled("(c)", "The spread of the residuals grows as $x$ increases (a fan shape). The <b>Equal SD</b> "
                "condition fails."),
        labeled("(d)", "One residual is far from all the others. This outlier is a problem for the <b>Normal</b> "
                "condition, and it may have a large effect on the line.")])
    s += [sec("7.4 Reading computer output"),
          P("Software gives the slope and its standard error in one table. Here is the output for a random sample of "
            "12 car models, with $x$ = weight (in 1,000 pounds) and $y$ = highway gas mileage (mpg):"),
          output_table(D.CAR_W, D.CAR_MPG, "Weight", "highway mpg", "weight (1,000 lb)"),
          table([["What to read", "Where", "Car example"],
                 ["slope $b$", "Coef in the row of $x$", "\u22126.8029"],
                 ["intercept $a$", "Coef in the row Constant", "53.934"],
                 [f"standard error {SE}", "SE Coef in the row of $x$", "0.37906"],
                 ["$t$ for $H_0$: $\\beta$ = 0", "T in the row of $x$", "\u221217.95"],
                 ["two-sided P-value", "P in the row of $x$", "0.000"],
                 ["$s$", "S", "0.98622"]],
                col_widths=[130, 170, 90], align_left_cols=(0, 1), caption_text="Finding the numbers in the output.",
                key="t_read"),
          P("Check: $t = b/\\mathrm{SE}_b$ = \u22126.8029/0.37906 = \u221217.95. The numbers in the row "
            "<b>Constant</b> are about the intercept; we rarely use them.")]
    s += example("7.2", "Checking the conditions for the car data", [
        "Use the figure to check the conditions for inference about the slope for the 12 car models.",
        figure(F("car3"), "Car data: scatterplot with line, residual plot, and dotplot of the residuals.",
               width=TEXT_W * 0.98, key="f_car3")], [
        labeled("L", "The scatterplot shows a strong linear pattern, and the residual plot shows no curve \u2713."),
        labeled("I", "12 cars is less than 10% of all car models \u2713."),
        labeled("N", "The dotplot of the residuals has no strong skewness and no outliers \u2713."),
        labeled("E", "The residual plot shows about the same spread for all weights \u2713."),
        labeled("R", "The cars are a random sample of car models \u2713."),
        P("All five conditions are met, so we can use $t$ procedures for the slope.", step)])
    s += checkpoint(7, [
        ("7.1", "Match each symbol with its meaning: $b$, $\\beta$, $s$, $\\sigma$, $\\mathrm{SE}_b$.",
         ["slope of the population regression line", "slope of the sample least-squares line",
          "standard deviation of the residuals in the sample", "estimated standard deviation of the sample slope",
          "standard deviation of $y$ around the population line"]),
        ("7.2", "Each plot below is a residual plot from a different regression. For each plot, say which LINER "
                "condition (if any) is not met.", [], [
            figure(F("cp72"), "Residual plots for Problem 7.2.", width=TEXT_W * 0.96)]),
        ("7.3", "A regression of $n$ = 27 points has $s$ = 4.2 and $s_x$ = 3.5.",
         ["Compute $\\mathrm{SE}_b$.", "What is the df for inference about the slope?"]),
        ("7.4", f"Would {SE} get larger, get smaller, or stay about the same? Explain with the formula.",
         ["The sample size is made four times as large.",
          "The points are more scattered around the line.",
          "The researcher chooses $x$-values that are more spread out."]),
        ("7.5", "Use the car output in Section 7.4.",
         ["Interpret $s$ = 0.98622 in context.",
          f"Interpret {SE} = 0.37906 in context.",
          "Show how the value $t$ = \u221217.95 is computed. Which null hypothesis does it test?"])])
    return s


# ------------------------------------------------------------------ Part 8
def part8():
    s = part_head("p8", "Part 8. A Confidence Interval for the Slope", need=240)
    s += [box("t interval for the slope", [
        "When the LINER conditions are met, a C% confidence interval for the population slope $\\beta$ is",
        disp("b \\pm t^* \\, \\mathrm{SE}_b, \\qquad \\mathrm{df} = n - 2", size=13, space=2),
        "where $t^*$ is the critical value for C% confidence from the $t$ table with df = $n$ \u2212 2.",
        "<b>Interpret:</b> \u201cWe are C% confident that the interval from ___ to ___ captures the slope of the "
        "population regression line relating [y] to [x].\u201d Or: \u201c\u2026 that for each 1-unit increase in [x], "
        "the <b>mean</b> [y] increases by between ___ and ___.\u201d",
        f"<b>Calculator:</b> put $x$ in L1 and $y$ in L2, then {C('STAT, TESTS, LinRegTInt')}."], "key"),
        P("This is the same structure as every interval in Handouts 8 and 9: statistic \u00b1 (critical value) "
          "\u00d7 (standard error). Be sure to talk about the <b>mean</b> of $y$ (or the population slope), not about "
          "single individuals.")]
    s += example("8.1", "Weight and gas mileage", [
        "Use the car output and the conditions checked in Example 7.2. Construct and interpret a 95% confidence "
        "interval for the slope of the population regression line of highway mpg on weight."], [
        labeled("State.", "We want to estimate $\\beta$, the slope of the population regression line relating "
                "highway mpg to weight (in 1,000 lb) for all car models, with 95% confidence."),
        labeled("Plan.", "t interval for the slope. The LINER conditions were checked in Example 7.2 \u2713."),
        labeled("Do.", "df = 12 \u2212 2 = 10, so $t^*$ = 2.228."),
        disp("-6.8029 \\pm 2.228(0.37906) = -6.8029 \\pm 0.8445 = (-7.647, -5.958)", size=11.5),
        labeled("Conclude.", "We are 95% confident that the interval from \u22127.647 to \u22125.958 captures the "
                "slope of the population regression line. That is, for each extra 1,000 pounds of weight, the mean "
                "highway mileage goes <b>down</b> by between about 5.96 and 7.65 mpg."),
        P("The whole interval is below 0, so the data give convincing evidence of a negative linear relationship "
          "(a two-sided test of $\\beta$ = 0 at $\\alpha$ = 0.05 would reject $H_0$).", step)])
    s += example("8.2", "An interval from summary numbers", [
        "A random sample of 30 used phones of one model gives a least-squares line for $y$ = price (dollars) "
        "against $x$ = battery health (percent) with slope $b$ = 1.85 and $\\mathrm{SE}_b$ = 0.42. The conditions "
        "are met. Find a 90% confidence interval for $\\beta$."], [
        P("df = 30 \u2212 2 = 28. From the $t$ table, $t^*$ = 1.701 for 90% confidence.", step),
        disp("1.85 \\pm 1.701(0.42) = 1.85 \\pm 0.714 = (1.136, 2.564)", size=11.5),
        P("We are 90% confident that, for each 1 percentage point increase in battery health, the mean price of "
          "phones of this model is between about 1.14 and 2.56 dollars higher.", step)])
    s += checkpoint(8, [
        ("8.1", "Find $t^*$ for a confidence interval for the slope.",
         ["$n$ = 15, 95% confidence", "$n$ = 25, 99% confidence", "$n$ = 40, 90% confidence"]),
        ("8.2", "A student says: \u201cWe are 95% confident that each extra 1,000 lb of weight lowers a car\u2019s mpg "
                "by between 5.96 and 7.65.\u201d Explain what is wrong with this statement."),
        ("8.3", "Use the car output in Section 7.4.",
         ["Find a 90% confidence interval for $\\beta$.", "Find a 99% confidence interval for $\\beta$.",
          "Compare the widths of the 90%, 95% and 99% intervals. Why do they differ?"]),
        ("8.4", "A biology class records the temperature and the number of cricket chirps in 15 seconds at 10 "
                "randomly chosen times on summer evenings.", [], [
            figure(F("cricket3"), "Cricket data.", width=TEXT_W * 0.98, key="f_cr"),
            output_table(D.CRICKET_T, D.CRICKET_C, "Temp", "chirps per 15 s", "temperature (\u00b0F)"),
            RP("(a)&nbsp;&nbsp;Check the conditions for inference about the slope.", part),
            RP("(b)&nbsp;&nbsp;Construct and interpret a 95% confidence interval for the slope of the population "
               "regression line.", part)]),
        ("8.5", "A 95% confidence interval for a population slope, from a sample of $n$ = 20, is (0.12, 0.58).",
         ["Find the slope $b$ of the sample line and the margin of error.",
          "Find $\\mathrm{SE}_b$.",
          "Would a two-sided test of $H_0$: $\\beta$ = 0 at $\\alpha$ = 0.05 reject $H_0$? Explain without "
          "computing a P-value."])])
    return s


# ------------------------------------------------------------------ Part 9
def part9():
    s = part_head("p9", "Part 9. A Significance Test for the Slope", need=150)
    s += [box("t test for the slope", [
        "<b>Hypotheses.</b> $H_0$: $\\beta$ = 0 (no linear relationship between $x$ and $y$ in the population). "
        "$H_a$: $\\beta$ > 0, $\\beta$ < 0 or $\\beta \\neq$ 0.",
        disp("t = \\dfrac{b - 0}{\\mathrm{SE}_b}, \\qquad \\mathrm{df} = n - 2", size=13, space=2),
        "<b>P-value:</b> the area in the tail (or both tails) of the $t$ distribution with df = $n$ \u2212 2, in the "
        "direction of $H_a$.",
        "<b>Output:</b> the P in the row of $x$ is for the <b>two-sided</b> alternative $\\beta \\neq$ 0. For a "
        "one-sided $H_a$ in the direction of the data, <b>halve</b> it.",
        f"<b>Calculator:</b> {C('STAT, TESTS, LinRegTTest')} with Xlist: L1, Ylist: L2 and the direction of $H_a$."],
        "key"),
        P("The conditions are the same LINER conditions as for the interval. A test of $\\beta$ = 0 is also a test "
          "of whether the population correlation is 0: the slope is 0 exactly when the correlation is 0.")]
    s += example("9.1", "Does practice help?", [
        "A teacher takes a random sample of 13 students who use a math practice app. For each student she records "
        "$x$ = minutes of practice in the week before a quiz and $y$ = quiz score.",
        figure(F("app3"), "Practice data.", width=TEXT_W * 0.98, key="f_app3"),
        output_table(D.APP_MIN, D.APP_SCORE, "Minutes", "quiz score", "practice (minutes)"),
        "Do the data give convincing evidence at $\\alpha$ = 0.05 of a positive linear relationship between practice "
        "time and quiz score for students who use the app?"], [
        labeled("State.", "$H_0$: $\\beta$ = 0. $H_a$: $\\beta$ > 0, where $\\beta$ is the slope of the population "
                "regression line relating quiz score to minutes of practice for all students who use the app. "
                "$\\alpha$ = 0.05."),
        labeled("Plan.", "t test for the slope. Linear: no curve in the residual plot \u2713. Independent: 13 is "
                "less than 10% of all students who use the app \u2713. Normal: the dotplot of residuals shows no strong "
                "skewness or outliers \u2713. Equal SD: about the same spread in the residual plot \u2713. Random: "
                "random sample \u2713."),
        labeled("Do.", f"$t$ = {fr('0.21913 - 0', '0.081938')} = 2.67 with df = 13 \u2212 2 = 11. The output P-value "
                "0.022 is two-sided, so the one-sided P-value is about 0.022/2 = <b>0.011</b>. (Table: 2.67 is "
                "between 2.328 and 2.718, so 0.01 < P < 0.02.)"),
        side([labeled("Conclude.", "Because the P-value of 0.011 is less than $\\alpha$ = 0.05, we reject $H_0$. "
                      "There is convincing evidence of a positive linear relationship between minutes of practice "
                      "and quiz score for students who use the app."),
              P("This is an observational study, so we cannot conclude that more practice <b>causes</b> higher "
                "scores. Also note $r^2$ = 39.4%: practice time explains only part of the variation in scores.",
                step)],
             [figure(F("app_t"), "One-sided P-value.", width=TEXT_W * 0.34, key="f_appt")], TEXT_W * 0.63)])
    s += example("9.2", "Water and concentration", [
        side([P("In an experiment, 20 volunteers were randomly assigned to drink a set number of cups of water "
                "(from 6 to 12) each day for a week, and then took a concentration test. The output for "
                "$y$ = score against $x$ = cups per day is:", step)],
             [figure(F("water"), "Water experiment.", width=TEXT_W * 0.36, key="f_water")], TEXT_W * 0.6),
        output_table(D.SHOE_X, D.SHOE_Y, "Water", "concentration score", "cups of water per day"),
        "The residual plot and a dotplot of the residuals (not shown) show no problems. Is there convincing evidence "
        "at $\\alpha$ = 0.05 that the amount of water is linearly related to the concentration score?"], [
        labeled("State.", "$H_0$: $\\beta$ = 0. $H_a$: $\\beta \\neq$ 0, where $\\beta$ is the slope of the "
                "population regression line relating concentration score to cups of water per day. $\\alpha$ = 0.05."),
        labeled("Plan.", "t test for the slope. Random: the amounts were randomly assigned \u2713. The plots show a "
                "roughly linear pattern with equal spread and no strong skewness or outliers \u2713. (The 10% "
                "condition is not needed for a randomized experiment.)"),
        labeled("Do.", f"$t$ = {fr('1.1786', '0.84325')} = 1.40, df = 18, two-sided P-value = 0.179 from the "
                "output."),
        labeled("Conclude.", "Because 0.179 > 0.05, we fail to reject $H_0$. The experiment does not give "
                "convincing evidence of a linear relationship between water intake and concentration score. (This "
                "does not prove there is no relationship; the sample may be too small to detect it.)")])
    s += [sec("9.3 Choosing a procedure"),
          P("You now know all the inference procedures of this course. To choose one, ask three questions: Is the "
            "variable <b>categorical</b> or <b>quantitative</b>? How many samples or groups are there? Do we want a "
            "<b>confidence interval</b> or a <b>test</b>?"),
          table([["Data and question", "Procedure", "Handout"],
                 ["one proportion", "one-sample z interval or test for <i>p</i>", "8"],
                 ["two proportions (two groups)", "two-sample z interval or test for <i>p</i><sub>1</sub> \u2212 <i>p</i><sub>2</sub>", "8"],
                 ["one mean", "one-sample t interval or test for <i>\u03bc</i>", "9"],
                 ["paired data (two values per individual)", "paired t interval or test for <i>\u03bc</i><sub>diff</sub>", "9"],
                 ["two means (two independent groups)", "two-sample t interval or test for <i>\u03bc</i><sub>1</sub> \u2212 <i>\u03bc</i><sub>2</sub>",
                  "9"],
                 ["one categorical variable, claimed distribution", "chi-square test for goodness of fit", "10"],
                 ["one categorical variable, several groups", "chi-square test for homogeneity", "10"],
                 ["two categorical variables, one sample", "chi-square test for independence", "10"],
                 ["two quantitative variables, linear relationship", "t interval or test for the slope <i>\u03b2</i>", "10"]],
                col_widths=[205, 215, 50], align_left_cols=(0, 1), font_size=9,
                caption_text="Inference procedures in this course.", key="t_proc")]
    s += checkpoint(9, [
        ("9.1", "A random sample of 22 households gives a regression of $y$ = weekly grocery spending on "
                "$x$ = distance to the nearest supermarket with $b$ = \u22120.48 and $\\mathrm{SE}_b$ = 0.20. The "
                "conditions are met.",
         ["Write the hypotheses to test whether households farther away spend less.",
          "Find $t$, the df and the P-value. What do you conclude at $\\alpha$ = 0.05?"]),
        ("9.2", "Regression output gives a slope of 2.31 with $t$ = 1.81 and P = 0.084 in the row of $x$.",
         ["What is the P-value for $H_a$: $\\beta$ > 0?",
          "What is the P-value for $H_a$: $\\beta$ < 0?",
          "Which of the three alternatives gives a significant result at $\\alpha$ = 0.05?"]),
        ("9.3", "A 99% confidence interval for $\\beta$ is (\u22120.20, 1.40). Explain why a two-sided test of "
                "$H_0$: $\\beta$ = 0 at $\\alpha$ = 0.01 would not reject $H_0$. What can you say about the "
                "P-value?"),
        ("9.4", "Name the inference procedure for each question.",
         ["Is there a linear relationship between the age of a tree and its height, using a random sample of 40 "
          "trees?",
          "Do the colors of a random sample of 300 candies match the company\u2019s stated percents?",
          "Is the mean time to finish a puzzle different for two randomly assigned groups of 25 people?",
          "Is the proportion of left-handed people different for men and women, using two random samples?",
          "Is there an association between favorite subject and grade level in one random sample of 500 "
          "students?"]),
        ("9.5", "A random sample of 18 college students reported their hours of TV per week ($x$) and their GPA "
                "($y$).", [], [
            figure(F("tv3"), "TV and GPA.", width=TEXT_W * 0.98, key="f_tv3"),
            output_table(D.TV_X, D.TV_Y, "TV", "GPA", "TV hours per week"),
            RP("(a)&nbsp;&nbsp;Do the data give convincing evidence at $\\alpha$ = 0.01 of a negative linear "
               "relationship between TV time and GPA for students at this college? Use the four steps.", part),
            RP("(b)&nbsp;&nbsp;Construct a 95% confidence interval for $\\beta$ and interpret it.", part),
            RP("(c)&nbsp;&nbsp;Can we conclude that watching more TV causes lower grades? Explain.", part)])])
    return s
