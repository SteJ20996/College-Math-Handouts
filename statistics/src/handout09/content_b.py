"""Parts 4-6 of Statistics Handout 9: one-sample t test, paired data, two-sample t interval."""
from content_a import *


# ------------------------------------------------------------------ Part 4
def part4():
    s = part_head("p4", "Part 4. A Significance Test for a Mean", need=140)
    s += [sec("4.1 The one-sample t-test"),
          P("A significance test for a mean works just like the test for a proportion in Handout 8. We start from a "
            "claim about $\\mu$ (the null hypothesis), ask how surprising our sample would be if the claim were "
            "true, and measure the surprise with a P-value. The only new parts are the $t$ statistic and the $t$ "
            "distribution."),
          box("One-sample t-test for a mean", [
              "<b>Hypotheses:</b> $H_0$: $\\mu = \\mu_0$ versus $H_a$: $\\mu > \\mu_0$, or $\\mu < \\mu_0$, or "
              "$\\mu \\neq \\mu_0$.",
              "<b>Conditions:</b> Random, 10%, Normal/Large Sample (the same as for the interval).",
              disp("t = \\dfrac{\\bar{x} - \\mu_0}{s/\\sqrt{n}}, \\qquad \\mathrm{df} = n - 1", size=12.5, space=2),
              "<b>P-value:</b> the probability, computed assuming $H_0$ is true, of a $t$ statistic as extreme as or "
              "more extreme than the observed one, in the direction of $H_a$. For $\\neq$, add both tails.",
              f"<b>Table:</b> find the row for df; the P-value is between the tail areas at the top of the two "
              f"columns that bracket your $t$. For a two-sided test, double these areas. "
              f"<b>Calculator:</b> {C('STAT, TESTS, T-Test')}, or {C('tcdf')} for the tail area."], "key"),
          P("<b>Conclusion.</b> If P-value \u2264 $\\alpha$, reject $H_0$: there is convincing evidence for $H_a$. "
            "If P-value > $\\alpha$, fail to reject $H_0$: there is not convincing evidence for $H_a$. Never say we "
            "\u201caccept\u201d $H_0$ or \u201cprove\u201d it.")]
    s += example("4.1", "Are the bags light?", [
        "A chip maker says its bags contain 28 grams of chips on average. A consumer group weighs a random sample of "
        "36 bags and finds $\\bar{x}$ = 27.6 grams and $s$ = 1.1 grams. Do these data give convincing evidence at "
        "the $\\alpha$ = 0.05 level that the true mean weight is less than 28 grams?"], [
        labeled("State.", "$H_0$: $\\mu$ = 28 versus $H_a$: $\\mu$ < 28, where $\\mu$ is the true mean weight (grams) "
                "of all bags of these chips. $\\alpha$ = 0.05."),
        labeled("Plan.", "One-sample t-test for $\\mu$. Random: random sample \u2713. 10%: 36 is less than 10% of all "
                "bags made \u2713. Normal/Large Sample: $n$ = 36 \u2265 30 \u2713."),
        side([labeled("Do.", f"SE = {se1('1.1', 36)} = 0.1833."),
              disp("t = \\dfrac{27.6 - 28}{0.1833} = -2.18", size=11.5),
              P("df = 35. Table (use df = 30): 2.18 is between 2.147 (tail 0.02) and 2.457 (tail 0.01), so "
                "0.01 < P-value < 0.02.", step),
              P(f"Calculator: {C('tcdf(-1E99, -2.18, 35)')} \u2248 <b>0.018</b>. See Figure [[f_ch]].", step)],
             [figure(F("chips"), "The P-value is the left-tail area beyond $t$ = \u22122.18 (df = 35).",
                     width=TEXT_W * 0.42, key="f_ch")], TEXT_W * 0.57),
        labeled("Conclude.", "Because the P-value of about 0.018 is less than $\\alpha$ = 0.05, we reject $H_0$. "
                "There is convincing evidence that the true mean weight of all bags of these chips is less than 28 "
                "grams.")])
    s += [sec("4.2 One-sided or two-sided?"),
          P("Choose $H_a$ from the question, <b>before</b> you look at the data. \u201cLess than\u201d, \u201cmore "
            "than\u201d or \u201cincrease\u201d give a one-sided $H_a$; \u201cdifferent from\u201d or "
            "\u201cchanged\u201d give a two-sided $H_a$ (count both tails). Never switch to a one-sided $H_a$ "
            "after seeing the data: that makes the P-value look smaller than it is."),
          box("Tests and intervals agree", [
              "A two-sided test at level $\\alpha$ and a C = 1 \u2212 $\\alpha$ confidence interval give the same "
              "decision about $H_0$: $\\mu = \\mu_0$.",
              "* If $\\mu_0$ is <b>outside</b> the interval, reject $H_0$.",
              "* If $\\mu_0$ is <b>inside</b> the interval, fail to reject $H_0$.",
              "The interval also shows <b>which</b> values of $\\mu$ are plausible; a P-value alone does not."],
              "key")]
    s += example("4.2", "A two-sided test with raw data", [
        "A coffee machine is set to pour 250 mL. A worker measures 8 randomly chosen cups:",
        P("247 &nbsp;&nbsp;252 &nbsp;&nbsp;249 &nbsp;&nbsp;246 &nbsp;&nbsp;251 &nbsp;&nbsp;248 &nbsp;&nbsp;245 "
          "&nbsp;&nbsp;250", bodyc),
        "Is there convincing evidence at $\\alpha$ = 0.05 that the machine's true mean amount is different from "
        "250 mL?"], [
        labeled("State.", "$H_0$: $\\mu$ = 250 versus $H_a$: $\\mu \\neq$ 250, where $\\mu$ is the true mean amount "
                "(mL) the machine pours. $\\alpha$ = 0.05."),
        side([labeled("Plan.", "One-sample t-test for $\\mu$. Random: randomly chosen cups \u2713. 10%: 8 is less "
                      "than 10% of all cups the machine pours \u2713. Normal/Large Sample: $n$ = 8 < 30, but the "
                      "dotplot (Figure [[f_co]]) shows no strong skewness and no outliers \u2713."),
              labeled("Do.", f"$\\bar{{x}}$ = 248.5, $s$ = 2.449, SE = {se1('2.449', 8)} = 0.8660.")],
             [figure(F("coffee"), "The 8 cups, and the 95% interval (246.45, 250.55).", width=TEXT_W * 0.42,
                     key="f_co")], TEXT_W * 0.57),
        disp("t = \\dfrac{248.5 - 250}{0.8660} = -1.73, \\qquad \\mathrm{df} = 7", size=11.5),
        side([P("Table, df = 7: 1.73 is between 1.415 (tail 0.10) and 1.895 (tail 0.05). The test is two-sided, "
                "so double: 0.10 < P-value < 0.20.", step),
              P(f"Calculator: {C('T-Test')} gives P-value \u2248 <b>0.127</b> (Figure [[f_cp]]).", step)],
             [figure(F("coffee_p"), "Two-sided P-value: both tails beyond \u00b11.73.", width=TEXT_W * 0.40,
                     key="f_cp")], TEXT_W * 0.59),
        labeled("Conclude.", "Because the P-value of about 0.127 is greater than $\\alpha$ = 0.05, we fail to reject "
                "$H_0$. There is not convincing evidence that the machine's true mean amount is different from 250 "
                "mL."),
        labeled("Interval check.", "A 95% t-interval is 248.5 \u00b1 2.365(0.8660) = (246.45, 250.55). It contains "
                "250, which agrees with the test: 250 is a plausible value of $\\mu$. A two-sided test at $\\alpha$ "
                "and a C = 1 \u2212 $\\alpha$ interval always agree in this way.")])
    s += checkpoint(4, [
        ("4.1", "Write the hypotheses for each situation. Define the parameter.",
         ["A company claims its phone batteries last 20 hours on average. A reviewer suspects they last less.",
          "A city says the mean commute is 24 minutes. A reporter wants to know if the true mean is different.",
          "A teacher thinks a new method raises the mean test score above 75."]),
        ("4.2", "Find the P-value. Give a range from the t table, then the calculator value.",
         ["$t$ = 2.30, df = 15, $H_a$: $\\mu > \\mu_0$", "$t$ = \u22121.20, df = 24, $H_a$: $\\mu < \\mu_0$",
          "$t$ = 2.90, df = 8, $H_a$: $\\mu \\neq \\mu_0$"]),
        ("4.3", "A random sample of 50 adults has mean sleep 6.8 hours. A test of $H_0$: $\\mu$ = 7 versus $H_a$: "
                "$\\mu$ < 7 gives P-value = 0.08.",
         ["Interpret the P-value in context.",
          "What conclusion should we make at $\\alpha$ = 0.05?",
          "A student says, \u201cThis proves that the mean sleep is 7 hours.\u201d Explain the mistake."]),
        ("4.4", "Bottles of water are labeled 500 mL. An inspector measures a random sample of 40 bottles from a "
                "large batch: $\\bar{x}$ = 498.7 mL and $s$ = 3.6 mL. Use the four steps to test at $\\alpha$ = 0.05 "
                "whether the true mean differs from 500 mL."),
        ("4.5", "A lake was stocked with trout that have mean length 30 cm. A biologist catches a random sample of "
                "12 trout. Their lengths (cm) are",
         ["Do the data give convincing evidence at $\\alpha$ = 0.05 that the mean length of trout in the lake is "
          "not 30 cm? Use the four steps.",
          "Construct a 95% confidence interval for the mean length. Explain how it agrees with part (a)."],
         [], [P("28.5 &nbsp;&nbsp;31.0 &nbsp;&nbsp;27.2 &nbsp;&nbsp;29.8 &nbsp;&nbsp;26.9 &nbsp;&nbsp;30.4 "
                "&nbsp;&nbsp;28.1 &nbsp;&nbsp;27.6 &nbsp;&nbsp;29.0 &nbsp;&nbsp;31.5 &nbsp;&nbsp;28.8 "
                "&nbsp;&nbsp;27.4", bodyc),
              P("A dotplot of the data shows no strong skewness and no outliers.",
                ParagraphStyle("pi2", parent=body, leftIndent=25))])])
    return s


# ------------------------------------------------------------------ Part 5
def part5():
    s = part_head("p5", "Part 5. Paired Data", need=140)
    s += [sec("5.1 What are paired data?"),
          P("Data are <b>paired</b> when each value in one group is naturally matched with one value in the other "
            "group. Common cases:"),
          *bullets(["the same person measured twice (before and after, or under two treatments in random order);",
                   "two matched individuals (twins, two halves of a field, the same item at two stores)."]),
          P("With paired data we do <b>not</b> compare two separate groups. Instead we find the <b>difference</b> "
            "in each pair and analyze this one list of differences with the one-sample $t$ procedures. The parameter "
            f"is {MD}, the true mean difference."),
          box("Paired t procedures", [
              f"Find the differences $d$ (same order every time, for example after \u2212 before). {XD} and {SD_} "
              "are their mean and standard deviation; $n$ is the number of <b>pairs</b>, and df = $n$ \u2212 1.",
              disp("\\mathrm{Interval:}\\ \\ \\bar{x}_{\\mathrm{diff}} \\pm t^* \\dfrac{s_{\\mathrm{diff}}}"
                   "{\\sqrt{n}} \\qquad\\quad \\mathrm{Test:}\\ \\ t = \\dfrac{\\bar{x}_{\\mathrm{diff}} - 0}"
                   "{s_{\\mathrm{diff}}/\\sqrt{n}}", size=12, space=1),
              f"<b>Conditions</b> (usually $H_0$: {MD} = 0) apply to the differences: Random (random sample of pairs "
              "or random order of treatments), 10% (when sampling), Normal/Large Sample (graph the <b>differences</b>: "
              f"no strong skewness or outliers, or $n$ \u2265 30). Calculator: {C('T-Test')} or {C('TInterval')} "
              "with the differences in a list."],
              "key")]
    s += example("5.1", "Does caffeine speed up reactions?", [
        "Ten volunteers took a reaction-speed test after a placebo drink and after a caffeine drink, on different "
        "days and in a random order. The scores (in milliseconds; smaller is faster) were:",
        table([["Person", "1", "2", "3", "4", "5", "6", "7", "8", "9", "10"],
               ["Placebo", "252", "240", "265", "230", "248", "270", "238", "255", "262", "244"],
               ["Caffeine", "241", "236", "251", "228", "240", "258", "239", "246", "250", "238"],
               ["Difference", "11", "4", "14", "2", "8", "12", "\u22121", "9", "12", "6"]],
              col_widths=[72] + [36] * 10, caption_text="Reaction times. Difference = placebo \u2212 caffeine.",
              key="t_caf"),
        "At $\\alpha$ = 0.05, do the data give convincing evidence that caffeine makes reaction times faster "
        "on average?"], [
        labeled("State.", f"{MD} = the true mean difference (placebo \u2212 caffeine) in reaction time for people "
                f"like these. $H_0$: {MD} = 0, $H_a$: {MD} > 0; $\\alpha$ = 0.05."),
        labeled("Plan.", "Paired t-test for $\\mu_{\\mathrm{diff}}$. Random: the order of the drinks was "
                "randomly assigned \u2713 (an experiment, so no 10% check). Normal/Large Sample: only 10 "
                "differences, but their dotplot (Figure [[f_caf]], right) has no strong skewness and no outliers \u2713."),
        figure(F("caffeine"), "Left: each person's two scores, joined by a line. Right: the 10 "
               "differences.", width=TEXT_W * 0.95, key="f_caf"),
        labeled("Do.", f"{XD} = 7.7, {SD_} = 4.877, SE = {se1('4.877', 10)} = 1.5424, "
                f"$t$ = {fr('7.7 - 0', '1.5424')} = 4.99, df = 9."),
        P(f"Table, df = 9: 4.99 is beyond 4.781 (tail 0.0005), so P-value < 0.0005. Calculator: "
          f"{C('T-Test')} gives P-value \u2248 <b>0.0004</b>.", step),
        labeled("Conclude.", "The P-value of about 0.0004 is less than $\\alpha$ = 0.05, so we reject $H_0$. "
                "There is convincing evidence that caffeine makes reaction times faster on average. The order was "
                "randomly assigned, so caffeine <b>caused</b> the faster times, for people like these volunteers "
                "(they were not a random sample).")])
    s += example("5.2", "Are books cheaper online?", [
        "A student picked a random sample of 8 textbooks used at the college and found each price at the campus "
        "store and online. Figure [[f_bk]] shows the 8 differences (store \u2212 online), in dollars:",
        P("9.55 &nbsp;&nbsp;15.50 &nbsp;&nbsp;3.25 &nbsp;&nbsp;12.76 &nbsp;&nbsp;6.50 &nbsp;&nbsp;9.50 "
          "&nbsp;&nbsp;8.25 &nbsp;&nbsp;9.25", bodyc),
        "Construct and interpret a 95% confidence interval for the true mean difference in price."], [
        labeled("State.", f"{MD} = the true mean difference in price (store \u2212 online) for all textbooks "
                "used at the college; 95% confidence."),
        labeled("Plan.", "Paired t-interval for $\\mu_{\\mathrm{diff}}$. Random sample of books \u2713. "
                "10%: 8 is less than 10% of all textbooks used \u2713. Normal/Large Sample: the dotplot of "
                "differences (Figure [[f_bk]]) has no strong skewness and no outliers \u2713."),
        figure(F("books"), "Price differences for the 8 books.", width=TEXT_W * 0.62, key="f_bk"),
        labeled("Do.", f"{XD} = 9.32, {SD_} = 3.704, SE = {se1('3.704', 8)} = 1.3097, df = 7, $t^*$ = 2.365."),
        disp("9.32 \\pm 2.365(1.3097) = 9.32 \\pm 3.10 = (6.22,\\ 12.42)", size=11.5),
        labeled("Conclude.", "We are 95% confident that the interval from \\$6.22 to \\$12.42 captures the true mean "
                "amount by which campus store prices exceed online prices for textbooks used at this college. "
                "The whole interval is above 0, so the data give convincing evidence that books cost more at the "
                "store on average.")])
    s += checkpoint(5, [
        ("5.1", "Are the data paired or from two independent samples?",
         ["Each of 20 students takes a test before and after a review class.",
          "30 randomly chosen men and 30 randomly chosen women report their sleep.",
          "Ten pairs of identical twins; one twin in each pair is randomly assigned to a diet.",
          "The price of 15 items at two grocery stores.",
          "One random sample of cars from Dealer A and another from Dealer B."]),
        ("5.2", "Six students measured their grip strength (kg) with the left hand and then the right hand: "
                "left 72, 85, 64, 90, 78, 69; right 75, 88, 66, 94, 80, 73. Find the six differences "
                "(right \u2212 left), their mean and their standard deviation."),
        ("5.3", "A random sample of 30 students took an SAT practice test before and after a summer course. The "
                "mean improvement was 18.5 points with standard deviation 32.0 points. Construct a 95% confidence "
                "interval for the true mean improvement. Check the Normal/Large Sample condition."),
        ("5.4", "Eight runners each ran 200 m in old and in new shoes, in a random order. Use the four steps to "
                "test at $\\alpha$ = 0.05 whether the new shoes give faster mean times (use old \u2212 new; a "
                "dotplot of the differences shows no strong skewness or outliers). Times (seconds):",
         [], [], [table([["Runner", "1", "2", "3", "4", "5", "6", "7", "8"],
                     ["Old", "24.1", "26.5", "22.8", "28.0", "25.3", "23.9", "27.2", "24.6"],
                     ["New", "23.6", "26.0", "22.9", "27.1", "24.8", "23.5", "26.4", "24.5"]],
                    col_widths=[60] + [42] * 8)]),
        ("5.5", "Use the shoe study in Problem 5.4.",
         ["Why is a paired design better here than giving old shoes to 8 runners and new shoes to 8 other "
          "runners?",
          "Why should the order (old first or new first) be randomized for each runner?",
          "The runners were volunteers from one running club. To whom can the result be applied?"])])
    return s


# ------------------------------------------------------------------ Part 6
def part6():
    s = part_head("p6", "Part 6. A Confidence Interval for a Difference of Means", need=140)
    s += [sec("6.1 Two independent samples"),
          P("Now we compare two <b>separate</b> groups: two independent random samples, or two groups in a randomized "
            "experiment. The parameter is $\\mu_1 - \\mu_2$, the difference between the two population (or "
            "treatment) means. From Handout 7, $\\bar{x}_1 - \\bar{x}_2$ has standard deviation "
            "$\\sqrt{\\sigma_1^2/n_1 + \\sigma_2^2/n_2}$. We replace each $\\sigma$ by $s$ to get the standard "
            "error."),
          box("Two-sample t-interval for $\\mu_1 - \\mu_2$", [
              disp("(\\bar{x}_1 - \\bar{x}_2) \\pm t^* \\sqrt{\\dfrac{s_1^2}{n_1} + \\dfrac{s_2^2}{n_2}}",
                   size=12.5, space=2),
              "<b>Conditions:</b> Random (two independent random samples, or random assignment to two groups); "
              "10% (for each sample, when sampling without replacement); Normal/Large Sample (for <b>each</b> "
              "group: population roughly normal or $n$ \u2265 30; for small samples, graph each group).",
              "<b>Degrees of freedom:</b> there are two choices.",
              "* <b>Table (conservative):</b> df = the smaller of $n_1$ \u2212 1 and $n_2$ \u2212 1. This gives a "
              "slightly larger $t^*$ and a slightly wider interval.",
              f"* <b>Calculator:</b> {C('2-SampTInt')} with Pooled: No. It uses a formula that gives a df that is "
              "usually not a whole number, between the smaller $n$ \u2212 1 and $n_1 + n_2$ \u2212 2.",
              "Both are accepted on the AP exam. Do <b>not</b> pool (choose Pooled: No)."], "key")]
    s += [P("<b>Variances add, not standard errors.</b> In Example 6.1 below, the two separate standard errors "
            "are $3.1/\\sqrt{30}$ = 0.566 and $2.7/\\sqrt{35}$ = 0.456. The standard error of the difference is "
            "$\\sqrt{0.566^2 + 0.456^2}$ = 0.727. It is larger than either one (a difference carries the chance "
            "error of both samples), but smaller than their sum, 1.022.")]
    s += example("6.1", "Homework time at two schools", [
        "Random samples of students from two large high schools reported their weekly homework hours:",
        table([["School", "$n$", "$\\bar{x}$ (hours)", "$s$ (hours)"],
               ["A", "30", "8.6", "3.1"], ["B", "35", "6.9", "2.7"]],
              col_widths=[70, 60, 90, 90]),
        "Construct and interpret a 95% confidence interval for $\\mu_A - \\mu_B$."], [
        labeled("State.", "$\\mu_A - \\mu_B$, where $\\mu_A$ and $\\mu_B$ are the true mean weekly homework hours "
                "of all students at School A and School B; 95% confidence."),
        labeled("Plan.", "Two-sample t-interval for $\\mu_A - \\mu_B$. Random: independent random samples "
                "\u2713. 10%: 30 and 35 are less than 10% of the students at each large school \u2713. "
                "Normal/Large Sample: $n_A$ = 30 \u2265 30 and $n_B$ = 35 \u2265 30 \u2713."),
        labeled("Do.", f"SE = {se2('3.1', 30, '2.7', 35)} = 0.7271. Table: df = 29 (the smaller of 29 and 34), "
                "$t^*$ = 2.045."),
        disp("(8.6 - 6.9) \\pm 2.045(0.7271) = 1.7 \\pm 1.487 = (0.21,\\ 3.19)", size=11.5),
        P(f"Calculator: {C('2-SampTInt')} uses df = 58.04 and $t^*$ = 2.002, giving (0.24, 3.16).", step),
        labeled("Conclude.", "We are 95% confident that the interval from 0.21 to 3.19 hours captures the true "
                "difference in mean weekly homework time (School A minus School B). The interval is entirely above "
                "0, so the data give convincing evidence that students at School A spend more time on homework on "
                "average.")])
    s += [sec("6.2 Reading an interval for a difference"),
          P("Look at where 0 is (Figure [[f_dc]]):"),
          *bullets(["the interval contains 0: no difference is plausible, so there is <b>not</b> convincing "
                    "evidence of a difference;",
                    "the interval is all positive: convincing evidence that $\\mu_1 > \\mu_2$;",
                    "the interval is all negative: convincing evidence that $\\mu_1 < \\mu_2$."]),
          figure(F("diff_cases"), "Three intervals for $\\mu_1 - \\mu_2$ and the value 0.",
                 width=TEXT_W * 0.82, key="f_dc")]
    s += checkpoint(6, [
        ("6.1", "For each interval for $\\mu_1 - \\mu_2$, is there convincing evidence of a difference? If so, which "
                "mean is larger?",
         ["(\u22121.8, 6.4)", "(2.1, 9.7)", "(\u221212.0, \u22123.5)"]),
        ("6.2", "Two independent random samples give $n_1$ = 25, $s_1$ = 4.2 and $n_2$ = 30, $s_2$ = 5.0.",
         ["Find the standard error of $\\bar{x}_1 - \\bar{x}_2$.",
          "Find the conservative df and the table $t^*$ for 95% confidence."]),
        ("6.3", "Which is the correct procedure: a two-sample t-interval or a paired t-interval? Explain.",
         ["Heights of 40 randomly chosen 10th graders and 40 randomly chosen 12th graders.",
          "Blood pressure of 25 patients before and after taking a drug for a month."]),
        ("6.4", "A power company compares monthly electric bills in two towns. A random sample of 40 homes in Town X "
                "has mean \\$142 and standard deviation \\$38. A random sample of 45 homes in Town Y has mean \\$121 "
                "and standard deviation \\$31. Construct and interpret a 90% confidence interval for "
                "$\\mu_X - \\mu_Y$. Give the table answer and the calculator answer."),
        ("6.5", "Use Problem 6.4.",
         ["Why is the calculator interval a little narrower than the table interval?",
          "A newspaper writes: \u201cEvery home in Town X pays more than a home in Town Y.\u201d Does the "
          "interval support this? Explain."])])
    return s
