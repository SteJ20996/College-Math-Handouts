"""Parts 7-9 of Statistics Handout 9: two-sample t test, choosing a procedure, errors and power."""
from content_a import *


# ------------------------------------------------------------------ Part 7
def part7():
    s = part_head("p7", "Part 7. A Significance Test for a Difference of Means", need=140)
    s += [sec("7.1 The two-sample t-test"), box("Two-sample t-test for $\\mu_1 - \\mu_2$", [
        "<b>Hypotheses:</b> $H_0$: $\\mu_1 - \\mu_2 = 0$ (or $\\mu_1 = \\mu_2$) versus $H_a$: "
        "$\\mu_1 - \\mu_2 > 0$, $< 0$, or $\\neq 0$.",
        "<b>Conditions:</b> the same as for the two-sample interval.",
        disp("t = \\dfrac{(\\bar{x}_1 - \\bar{x}_2) - 0}{\\sqrt{\\dfrac{s_1^2}{n_1} + \\dfrac{s_2^2}{n_2}}}",
             size=12.5, space=2),
        f"<b>df:</b> table, the smaller of $n_1$ \u2212 1 and $n_2$ \u2212 1; calculator, {C('2-SampTTest')} "
        "with Pooled: No.",
        "In an experiment, a significant result lets us conclude that the treatment <b>caused</b> the difference. "
        "With random samples, we can generalize to the populations."], "key")]
    s += example("7.1", "Does the new fertilizer help?", [
        "A gardener randomly assigned 40 tomato plants to two groups of 20. One group got a new fertilizer and the "
        "other the regular one. The yields (kg per plant) were: new $\\bar{x}_1$ = 5.3, $s_1$ = 1.0; regular "
        "$\\bar{x}_2$ = 4.6, $s_2$ = 1.1. Dotplots of both groups show no strong skewness and no outliers. Is "
        "there convincing evidence at $\\alpha$ = 0.05 that the new fertilizer gives a larger mean yield?"], [
        labeled("State.", "$H_0$: $\\mu_1 - \\mu_2$ = 0, $H_a$: $\\mu_1 - \\mu_2$ > 0, where $\\mu_1$ and $\\mu_2$ "
                "are the true mean yields of plants like these with the new and the regular fertilizer. $\\alpha$ "
                "= 0.05."),
        labeled("Plan.", "Two-sample t-test for $\\mu_1 - \\mu_2$. Random: plants randomly assigned to the two "
                "treatments \u2713. Normal/Large Sample: $n$ = 20 in each group, but both dotplots show no strong "
                "skewness and no outliers \u2713."),
        side([labeled("Do.", f"SE = {se2('1.0', 20, '1.1', 20)} = 0.3324."),
              disp("t = \\dfrac{5.3 - 4.6}{0.3324} = 2.11", size=11.5),
              P("Table: df = 19; 2.11 is between 2.093 (tail 0.025) and 2.205 (tail 0.02), so 0.02 < P-value "
                "< 0.025.", step),
              P(f"Calculator: {C('2-SampTTest')} gives $t$ = 2.11, df = 37.66, P-value \u2248 <b>0.021</b> "
                "(Figure [[f_fe]]).", step)],
             [figure(F("fert"), "The P-value: area to the right of $t$ = 2.11.", width=TEXT_W * 0.42,
                     key="f_fe")], TEXT_W * 0.57),
        labeled("Conclude.", "Because the P-value of about 0.021 is less than $\\alpha$ = 0.05, we reject $H_0$. "
                "There is convincing evidence that the new fertilizer <b>causes</b> a larger mean yield for plants "
                "like these, because the treatments were randomly assigned.")])
    s += [sec("7.2 Pooled or unpooled?"),
          P("Some books describe a <b>pooled</b> two-sample t procedure. It assumes $\\sigma_1 = \\sigma_2$, which "
            "we can almost never check. The <b>unpooled</b> procedure in this handout works well whether or not the "
            f"standard deviations are equal, so use it ({C('Pooled: No')} on the calculator). Pooling was right for "
            "a test about two proportions (Handout 8) because $H_0$ says $p_1 = p_2$; for means there is no such "
            "reason."),
          sec("7.3 What can we conclude? (Scope of inference)"),
          P("How the data were produced decides what the conclusion may say (Handout 4). Table [[t_scope]] "
            "sums it up for every procedure in this handout."),
          table([["", "Random assignment", "No random assignment"],
                 ["Random sample", "Cause and effect, and generalize to the population",
                  "Generalize to the population, but no cause and effect"],
                 ["No random sample", "Cause and effect, only for units like these",
                  "Only an association, only for these units"]],
                col_widths=[110, 179, 179], align_left_cols=(0,), caption_text="Scope of inference.",
                key="t_scope")]
    s += example("7.2", "Comparing battery brands with raw data", [
        "A tester bought random samples of 8 batteries of Brand A and 8 of Brand B and ran each in the same toy "
        "until it stopped. Lifetimes (hours):",
        table([["Brand A", "41.2", "38.5", "44.0", "40.3", "42.8", "39.6", "43.5", "41.9"],
               ["Brand B", "37.8", "40.1", "36.5", "39.0", "38.2", "41.0", "36.9", "38.7"]],
              col_widths=[70] + [46] * 8, header=False),
        "Do the data give convincing evidence at $\\alpha$ = 0.05 that the mean lifetimes of the two brands "
        "differ?"], [
        labeled("State.", "$H_0$: $\\mu_A - \\mu_B$ = 0, $H_a$: $\\mu_A - \\mu_B \\neq$ 0, where $\\mu_A$ and "
                "$\\mu_B$ are the true mean lifetimes of all batteries of each brand. $\\alpha$ = 0.05."),
        side([labeled("Plan.", "Two-sample t-test for $\\mu_A - \\mu_B$. Random: two independent random samples "
                      "\u2713. 10%: 8 is less than 10% of all batteries of each brand \u2713. Normal/Large Sample: "
                      "both samples are small, but the dotplots (Figure [[f_bt]]) show no strong skewness and no "
                      "outliers \u2713.")],
             [figure(F("batteries"), "Battery lifetimes for the two brands.", width=TEXT_W * 0.43,
                     key="f_bt")], TEXT_W * 0.56),
        labeled("Do.", f"$\\bar{{x}}_A$ = 41.475, $s_A$ = 1.936; $\\bar{{x}}_B$ = 38.525, $s_B$ = 1.523. "
                f"SE = {se2('1.936', 8, '1.523', 8)} = 0.8709."),
        disp("t = \\dfrac{41.475 - 38.525}{0.8709} = 3.39", size=11.5),
        P("Table: df = 7; 3.39 is between 2.998 (tail 0.01) and 3.499 (tail 0.005). Two-sided, so double: "
          f"0.01 < P-value < 0.02. Calculator: {C('2-SampTTest')} gives df = 13.26 and P-value \u2248 "
          "<b>0.0047</b>.", step),
        labeled("Conclude.", "Both P-values are less than $\\alpha$ = 0.05, so we reject $H_0$. There is convincing "
                "evidence that the true mean lifetimes of the two brands are different; Brand A seems to last "
                "longer."),
        P("Notice how much smaller the calculator P-value is. With small samples the conservative df (7) is much "
          "smaller than the calculator df (13.26). The conclusion is the same here, but in a close case the two "
          "methods could disagree. Both methods are correct; say which one you used.", step)])
    s += checkpoint(7, [
        ("7.1", "Write the hypotheses. Define the parameters.",
         ["Do boys and girls at a large school differ in mean weekly screen time?",
          "In an experiment, does a new teaching method raise the mean test score compared with the old method?"]),
        ("7.2", "Two independent random samples give $\\bar{x}_1$ = 52.3, $s_1$ = 7.1, $n_1$ = 22 and $\\bar{x}_2$ "
                "= 48.0, $s_2$ = 8.4, $n_2$ = 25. Both populations are roughly normal. Test $H_0$: $\\mu_1 - \\mu_2$ "
                "= 0 against $H_a$: $\\mu_1 - \\mu_2$ > 0. Find $t$, the conservative df and the P-value range, and "
                "the calculator df and P-value."),
        ("7.3", "A test of whether a new drug lowers mean blood pressure more than a placebo, in a randomized "
                "experiment with 60 volunteers, gives P-value = 0.003.",
         ["What can the researchers conclude at $\\alpha$ = 0.01?",
          "Can they say the drug causes the lower blood pressure? Explain.",
          "Can they apply the result to all adults with high blood pressure? Explain."]),
        ("7.4", "Sixty students were randomly assigned to study a word list in silence or with music (30 each). "
                "Words recalled: silence $\\bar{x}$ = 15.2, $s$ = 3.4; music $\\bar{x}$ = 13.6, $s$ = 3.9. Use the "
                "four steps to test at $\\alpha$ = 0.05 whether music changes the mean number of words "
                "recalled."),
        ("7.5", "A dog trainer randomly assigned 17 puppies to learn a trick with treats (8 puppies) or with praise "
                "only (9 puppies). Number of correct tries out of 25:",
         ["Test at $\\alpha$ = 0.05 whether treats lead to a higher mean score. Dotplots of both groups show no "
          "strong skewness and no outliers.",
          "Construct a 95% confidence interval for the difference in mean scores (treats \u2212 praise). Give the "
          "table and calculator answers."],
         [], [table([["Treats", "15", "18", "12", "20", "17", "14", "19", "16", ""],
                     ["Praise", "11", "14", "13", "9", "15", "12", "10", "13", "14"]],
                    col_widths=[60] + [38] * 9, header=False)])])
    return s


# ------------------------------------------------------------------ Part 8
def part8():
    s = part_head("p8", "Part 8. Choosing the Right Procedure", need=140)
    s += [P("On the exam the hardest step is often choosing the procedure. Ask three questions: Is the data "
            "categorical (proportions, Handout 8) or quantitative (means)? Is there one group, or two? If two, are "
            "the values <b>paired</b> or from <b>independent</b> groups? Then ask whether you want to estimate "
            "(interval) or test a claim (test)."),
          table([["Data and design", "Parameter", "Interval", "Test", "df"],
                 ["One sample, quantitative", "$\\mu$", "One-sample t-interval", "One-sample t-test", "$n - 1$"],
                 ["Paired data (two values for each individual or matched pair)", "$\\mu_{\\mathrm{diff}}$",
                  "Paired t-interval", "Paired t-test", "pairs \u2212 1"],
                 ["Two independent samples or two treatment groups", "$\\mu_1 - \\mu_2$", "Two-sample t-interval",
                  "Two-sample t-test", "smaller $n$ \u2212 1, or calculator"],
                 ["One sample, categorical", "$p$", "One-sample z-interval", "One-sample z-test", "none"],
                 ["Two samples, categorical", "$p_1 - p_2$", "Two-sample z-interval", "Two-sample z-test",
                  "none"]],
                col_widths=[150, 64, 92, 84, 96], align_left_cols=(0,),
                caption_text="Choosing an inference procedure.", key="t_ch")]
    s += example("8.1", "Name the procedure", [
        "(a) A random sample of 60 adults; is the mean amount spent on coffee each week more than \\$15?",
        "(b) 50 students each estimate a line's length with and without a ruler beside it, in random order. "
        "Estimate the mean change.",
        "(c) Random samples of 200 voters in two states; do the proportions who support a law differ?",
        "(d) 24 volunteers randomly assigned to two diets (12 each); compare mean weight loss."], [
        labeled("(a)", "One quantitative sample, a claim: <b>one-sample t-test</b> for $\\mu$."),
        labeled("(b)", "Each student gives two values: <b>paired t-interval</b> for $\\mu_{\\mathrm{diff}}$."),
        labeled("(c)", "Categorical, two independent samples: <b>two-sample z-test</b> for $p_1 - p_2$."),
        labeled("(d)", "Quantitative, two separate groups: <b>two-sample t-test</b> for $\\mu_1 - \\mu_2$.")])
    s += example("8.2", "Why pairing matters", [
        "In Example 5.1 each person had a placebo score and a caffeine score. What happens if we wrongly treat the "
        "two columns of Table [[t_caf]] as two independent samples?"], [
        P("Two-sample (wrong): placebo $\\bar{x}$ = 250.4, $s$ = 12.825; caffeine $\\bar{x}$ = 242.7, $s$ = "
          "8.654.", step),
        disp("t = \\dfrac{250.4 - 242.7}{\\sqrt{\\dfrac{12.825^2}{10} + \\dfrac{8.654^2}{10}}} = "
             "\\dfrac{7.7}{4.8927} = 1.57", size=11.5),
        P("The calculator (df = 15.79) gives a one-sided P-value of about 0.068; the table (df = 9) gives 0.05 < "
          "P-value < 0.10. We would <b>fail</b> to reject $H_0$ at $\\alpha$ = 0.05.", step),
        P("Paired (Example 5.1): $t$ = 4.99, P-value \u2248 0.0004. Strong evidence.", step),
        P("Why so different? People differ a lot from each other (scores from about 230 to 270), and that "
          "spread hides the effect when we compare two groups (Figure [[f_pa]], left). Each person's own "
          "difference removes that person-to-person variation, so the effect of caffeine shows clearly "
          "(right). The mean difference is 7.7 both ways; only the standard error changes: 4.8927 versus "
          "1.5424.", step),
        figure(F("pairing"), "Left: the two groups overlap a lot. Right: the paired differences are "
               "almost all positive.", width=TEXT_W * 0.82, key="f_pa")])
    s += checkpoint(8, [
        ("8.1", "Name the procedure for each study.",
         ["The mean length of 35 randomly chosen fish from a lake.",
          "The proportion of 400 randomly chosen adults who have a library card.",
          "Reading speeds of 30 students using paper and the same students using a tablet (random order).",
          "Mean salaries of random samples of nurses in two cities.",
          "Do a greater proportion of teens than adults text daily? (Random samples of each.)"]),
        ("8.2", "A company wants to know whether a new tire design wears less than the old one. It has 12 cars. "
                "Describe a paired design and an independent-samples design for this study. Which is better? "
                "Explain."),
        ("8.3", "A student compared the mean pulse rates of 15 people before and after climbing stairs, and used a "
                "two-sample t-test. Explain what is wrong, and how it could change the conclusion."),
        ("8.4", "Use the grip strength data in Problem 5.2 (left 72, 85, 64, 90, 78, 69; right 75, 88, 66, 94, 80, "
                "73).",
         ["Carry out the correct test of whether the right hand is stronger on average ($\\alpha$ = 0.05). "
          "Show $t$, df and the P-value.",
          "Now carry out a two-sample t-test on the same data. Find $t$ and the P-value.",
          "Explain why the two answers are so different."])])
    return s


# ------------------------------------------------------------------ Part 9
def part9():
    s = part_head("p9", "Part 9. Errors, Power and Robustness", need=140)
    s += [sec("9.1 Type I and Type II errors"),
          P("The ideas from Handout 8 are the same for means. A <b>Type I error</b> is rejecting $H_0$ when $H_0$ is "
            "true; its probability is $\\alpha$. A <b>Type II error</b> is failing to reject $H_0$ when $H_a$ is "
            "true. The <b>power</b> of a test is the probability of rejecting $H_0$ when a particular value in "
            "$H_a$ is true; power = 1 \u2212 P(Type II error)."),
          box("What increases power?", [
              "* a larger sample size $n$ (smaller standard error);",
              "* a larger significance level $\\alpha$ (but more Type I errors);",
              "* a true mean farther from $\\mu_0$ (a bigger effect);",
              "* less variability in the data (smaller $\\sigma$, for example by pairing or better "
              "measurement)."], "key"),
          figure(F("power"), "If $\\mu_0$ is false and the true mean is $\\mu_a$, power is the shaded area "
                 "beyond the cutoff.", width=TEXT_W * 0.8, key="f_pw")]
    s += example("9.1", "Errors in context", [
        "Use the chip study of Example 4.1: $H_0$: $\\mu$ = 28 grams, $H_a$: $\\mu$ < 28 grams. (a) Describe a "
        "Type I and a Type II error. (b) Which error did the consumer group risk, given its conclusion?"], [
        labeled("(a)", "<b>Type I:</b> concluding that the true mean weight is less than 28 grams when it really "
                "is 28 grams (the company is wrongly accused). <b>Type II:</b> not finding convincing evidence that "
                "the mean is less than 28 grams when it really is less (customers keep getting light bags)."),
        labeled("(b)", "The group rejected $H_0$, so it could have made a Type I error. (A Type II error is only "
                "possible when we fail to reject $H_0$.)")])
    s += example("9.2", "How to raise power", [
        "The coffee test in Example 4.2 did not find a difference from 250 mL, even though the sample mean was "
        "248.5. Suggest two ways to make a new study more likely to detect a true mean of 248.5 mL."], [
        P("Measure more cups: a larger $n$ makes $s/\\sqrt{n}$ smaller, so the same difference gives a larger "
          "$t$. Or use $\\alpha$ = 0.10 instead of 0.05 (at the cost of a higher chance of a Type I error). "
          "Reducing variability, for example with more exact measuring cups, also helps.", step)])
    s += [sec("9.2 Robustness and outliers"),
          P("A procedure is <b>robust</b> if it still works well when a condition is not exactly met. The $t$ "
            "procedures are fairly robust against non-normal shape, especially when $n$ is large. They are "
            "<b>not</b> robust against outliers, because $\\bar{x}$ and $s$ are both strongly pulled by outliers. "
            "If the data have an outlier, check whether it is a mistake. Do not just delete it; you may report "
            "the analysis with and without it."),
          P("The $t$ procedures also cannot fix bad data collection. If the sample is not random (for example a "
            "voluntary response sample), the P-value and the confidence level have no clear meaning.")]
    s += checkpoint(9, [
        ("9.1", "A factory tests $H_0$: $\\mu$ = 20 hours versus $H_a$: $\\mu$ < 20 hours for the mean life of its "
                "batteries. If the test rejects $H_0$, the whole batch is thrown away.",
         ["Describe a Type I error and its consequence.", "Describe a Type II error and its consequence."]),
        ("9.2", "Does each change increase or decrease the power of a t-test (all else the same)?",
         ["Increase $n$ from 25 to 100.", "Use $\\alpha$ = 0.01 instead of 0.05.",
          "The true mean is farther from $\\mu_0$.", "The population standard deviation is larger."]),
        ("9.3", "A random sample of 8 values is 12, 14, 13, 15, 14, 13, 12, 41.",
         ["Is it safe to use a t-interval for $\\mu$? Explain.",
          "Find $\\bar{x}$ and $s$ with and without the value 41. What do you notice?"]),
        ("9.4", "A drug company tests whether a new drug lowers mean cholesterol. A Type I error would mean selling a "
                "drug that does not work. Should it use $\\alpha$ = 0.01 or $\\alpha$ = 0.10? Explain the "
                "trade-off.")])
    return s
