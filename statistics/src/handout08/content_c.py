"""Parts 7-9 of Statistics Handout 8."""
from content_b import *


# ------------------------------------------------------------------ Part 7
def part7():
    s = part_head("p7", "Part 7. Intervals and Tests Together")
    s += [P("A confidence interval and a two-sided test use the same information. A 95% confidence interval gives "
            "the values of $p$ that are <b>plausible</b>. A two-sided test at $\\alpha$ = 0.05 rejects $H_0$: "
            "$p$ = $p_0$ when $p_0$ is <b>not</b> plausible."),
          box("Connecting intervals and two-sided tests", [
              "A two-sided test at significance level $\\alpha$ and a $C$% confidence interval with "
              "$C$ = 100(1 \u2212 $\\alpha$) usually agree:",
              "* If $p_0$ is <b>outside</b> the interval: reject $H_0$ (convincing evidence that $p \\neq p_0$).",
              "* If $p_0$ is <b>inside</b> the interval: fail to reject $H_0$.",
              "For proportions the match is not always exact, because the test uses $p_0$ in the standard deviation "
              "and the interval uses $\\hat{p}$. The interval tells us more than the test: it also gives the size of "
              "the difference."], "key")]
    s += example("7.1", "The news-on-a-phone data again", [
        "In Example 5.2, 182 of 400 randomly chosen adults prefer to read the news on a phone. (a) Construct and "
        "interpret a 95% confidence interval for $p$. (b) Use the interval to decide about $H_0$: $p$ = 0.5 against "
        "$H_a$: $p \\neq$ 0.5. Does this agree with Example 5.2? (c) What else does the interval tell us?"], [
        labeled("(a)", "Conditions were checked in Example 5.2, with 182 and 218 successes and failures. "
                f"SE = {sq('0.455(0.545)', 400)} \u2248 0.0249, ME = 1.96(0.0249) \u2248 0.0488, so the interval is "
                "0.455 \u00b1 0.0488 = <b>(0.406, 0.504)</b>. We are 95% confident that the interval from 0.406 to "
                "0.504 captures the proportion of all adults in the country who prefer to read the news on a "
                "phone."),
        side([labeled("(b)", "0.5 is inside the interval, so 0.5 is a plausible value of $p$: fail to reject $H_0$ "
                "(Figure [[f_cit]]). This agrees with the P-value of 0.0718 > 0.05 in Example 5.2."),
        labeled("(c)", "The test only says that 0.5 is plausible. The interval also says which other values are "
                "plausible: anything from about 41% to about 50%. For example, 0.45 is plausible, but 0.38 and "
                "0.55 are not.")],
             [figure(F("ci_test"), "Values of $p_0$ inside the 95% interval are plausible; values "
                     "outside are rejected by a two-sided test at $\\alpha$ = 0.05.", width=TEXT_W * 0.42,
                     key="f_cit")], TEXT_W * 0.57)])
    s += checkpoint(7, [
        ("7.1", "A 95% confidence interval for the proportion $p$ of all customers who are satisfied with a store "
                "is (0.53, 0.61). For each null value, would a two-sided test at $\\alpha$ = 0.05 reject $H_0$: "
                "$p$ = $p_0$?",
         ["$p_0$ = 0.50", "$p_0$ = 0.55", "$p_0$ = 0.60", "$p_0$ = 0.65"]),
        ("7.2", "A 95% confidence interval for $p$ is (0.48, 0.56). A student says: \u201cThe interval contains "
                "0.5, so we have shown that $p$ = 0.5.\u201d Explain the mistake."),
        ("7.3", "A 99% confidence interval for $p$ is (0.21, 0.29). What can you say about each two-sided test?",
         ["$H_0$: $p$ = 0.30 at $\\alpha$ = 0.01", "$H_0$: $p$ = 0.30 at $\\alpha$ = 0.05",
          "$H_0$: $p$ = 0.28 at $\\alpha$ = 0.01", "$H_0$: $p$ = 0.28 at $\\alpha$ = 0.05"]),
        ("7.4", "A two-sided test of $H_0$: $p$ = 0.5 gives a P-value of 0.02. Would a 95% confidence interval "
                "for $p$ from the same data contain 0.5? Would a 99% confidence interval? Explain.")])
    return s


# ------------------------------------------------------------------ Part 8
def part8():
    s = part_head("p8", "Part 8. Confidence Intervals for a Difference of Proportions")
    s += [P("Many questions compare two groups: teens and adults, a new treatment and an old one. Now there are "
            "two parameters, $p_1$ and $p_2$, and we estimate the difference $p_1 - p_2$ with "
            "$\\hat{p}_1 - \\hat{p}_2$. From Handout 7, the standard deviation of $\\hat{p}_1 - \\hat{p}_2$ is "
            "$\\sqrt{\\dfrac{p_1(1-p_1)}{n_1} + \\dfrac{p_2(1-p_2)}{n_2}}$. We do not know $p_1$ and $p_2$, so we use "
            "$\\hat{p}_1$ and $\\hat{p}_2$."),
          box("Two-sample z-interval for $p_1 - p_2$", [
              disp("(\\hat{p}_1 - \\hat{p}_2) \\pm z^* \\sqrt{\\dfrac{\\hat{p}_1(1-\\hat{p}_1)}{n_1} + "
                   "\\dfrac{\\hat{p}_2(1-\\hat{p}_2)}{n_2}}", size=12.5, space=2),
              "Conditions:",
              "* <b>Random:</b> two independent random samples, or two groups in a randomized experiment.",
              "* <b>10%:</b> when sampling without replacement, $n_1 \\leq 0.10N_1$ and $n_2 \\leq 0.10N_2$. "
              "(Not needed for a randomized experiment.)",
              "* <b>Large Counts:</b> $n_1\\hat{p}_1$, $n_1(1-\\hat{p}_1)$, $n_2\\hat{p}_2$ and $n_2(1-\\hat{p}_2)$ "
              "are all at least 10.",
              f"Calculator: {C('STAT, TESTS, 2-PropZInt')}."], "key")]
    s += example("8.1", "Teens and adults: news from social media", [
        "In a random sample of 300 teens in a large country, 186 say they get most of their news from social media. "
        "In a separate random sample of 400 adults, 196 say the same. Construct and interpret a 95% confidence "
        "interval for the difference in the proportions."], [
        labeled("State.", "$p_T - p_A$, where $p_T$ = the proportion of all teens and $p_A$ = the proportion of "
                "all adults in the country who get most of their news from social media. 95% confidence."),
        labeled("Plan.", "Two-sample z-interval for $p_T - p_A$. Random: independent random samples. \u2713 "
                "10%: 300 and 400 are far less than 10% of all teens and adults. \u2713 Large Counts: 186, 114, 196 "
                "and 204 are all \u2265 10. \u2713"),
        side([labeled("Do.", f"$\\hat{{p}}_T$ = {fr(186, 300)} = 0.62, $\\hat{{p}}_A$ = {fr(196, 400)} = 0.49."),
              disp("\\mathrm{SE} = \\sqrt{\\dfrac{0.62(0.38)}{300} + \\dfrac{0.49(0.51)}{400}} \\approx 0.0376",
                   size=11),
              P("(0.62 \u2212 0.49) \u00b1 1.96(0.0376) = 0.13 \u00b1 0.0737 = <b>(0.056, 0.204)</b>. "
                f"{C('2-PropZInt')} gives the same.", step)],
             [figure(F("ex81"), "The interval is entirely above 0.", width=TEXT_W * 0.36, key="f_ex81")],
             TEXT_W * 0.62),
        labeled("Conclude.", "We are 95% confident that the interval from 0.056 to 0.204 captures the true "
                "difference (teens minus adults) in the proportions who get most of their news from social media. "
                "The interval is entirely above 0, so we have convincing evidence that a higher proportion of teens "
                "do this: about 6 to 20 percentage points higher (Figure [[f_ex81]]).")])
    s += [P("As in Example 8.1, read an interval for $p_1 - p_2$ by looking at <b>zero</b> (Figure [[f_diff]]). If the whole interval is above 0, "
            "the data give convincing evidence that $p_1 > p_2$. If it is all below 0, convincing evidence that "
            "$p_1 < p_2$. If it contains 0, \u201cno difference\u201d is plausible. Always say which group is "
            "group 1."),
          figure(F("diff_cases"), "Three intervals for $p_1 - p_2$. A contains 0; B is all positive; C is all "
                 "negative.", width=TEXT_W * 0.78, key="f_diff")]
    s += example("8.2", "Soaking seeds (an experiment)", [
        "A gardener randomly assigns 240 bean seeds to two groups of 120. One group is soaked in water overnight "
        "before planting. In the soaked group 96 seeds sprout; in the unsoaked group 84 sprout. Construct and "
        "interpret a 90% confidence interval for the difference in the true sprouting rates. What can we "
        "conclude?"], [
        labeled("Plan.", "Two-sample z-interval for $p_S - p_U$ (soaked minus unsoaked). Random: random "
                "assignment. \u2713 (The 10% condition is not needed: the seeds were not sampled from a "
                "population.) Large Counts: 96, 24, 84 and 36 are all \u2265 10. \u2713"),
        labeled("Do.", f"$\\hat{{p}}_S$ = {fr(96, 120)} = 0.80, $\\hat{{p}}_U$ = {fr(84, 120)} = 0.70. "
                f"SE = $\\sqrt{{\\dfrac{{0.80(0.20)}}{{120}} + \\dfrac{{0.70(0.30)}}{{120}}}}$ \u2248 0.0555. "
                "$z^*$ = 1.645, so 0.10 \u00b1 1.645(0.0555) = 0.10 \u00b1 0.0913 = <b>(0.009, 0.191)</b>."),
        labeled("Conclude.", "We are 90% confident that the interval from 0.009 to 0.191 captures the true "
                "difference in sprouting rates (soaked minus unsoaked) for seeds like these. The interval is "
                "entirely above 0, and the seeds were <b>randomly assigned</b>, so we have convincing evidence that "
                "soaking <b>causes</b> a higher sprouting rate. The increase could be small (about 1 percentage "
                "point) or large (about 19 points).")])
    s += checkpoint(8, [
        ("8.1", "Can a two-sample z-interval for $p_1 - p_2$ be used? If not, name the condition that fails.",
         ["Random samples of 40 and 35 people from two large cities; 15 and 8 of them own an electric car.",
          "The same 100 students are asked before and after a class whether they like statistics.",
          "Random samples of 300 and 280 people from two large states; 120 and 95 of them have a passport."]),
        ("8.2", "A random sample of 200 students at a large school A finds that 84 walk to school. A random sample of "
                "250 students at a large school B finds that 80 walk to school. Construct and interpret a 95% "
                "confidence interval for $p_A - p_B$."),
        ("8.3", "What does each 95% confidence interval for $p_1 - p_2$ tell you about the two proportions?",
         ["(\u22120.04, 0.09)", "(0.03, 0.11)", "(\u22120.15, \u22120.02)"]),
        ("8.4", "In a random sample of 800 adults in State A, 520 support a new law. In a random sample of 700 "
                "adults in State B, 287 support it. Use the four steps to construct and interpret a 99% confidence "
                "interval for the difference in the proportions of all adults who support the law."),
        ("8.5", "A company says that its new website design raises the proportion of visitors who buy something by "
                "<b>at least 10 percentage points</b>. In a randomized experiment, a 95% confidence interval for "
                "$p_{\\mathrm{new}} - p_{\\mathrm{old}}$ is (0.02, 0.14). Does the interval give convincing "
                "evidence for the company\u2019s claim? Does it give convincing evidence that the new design "
                "increases buying at all? Explain.")])
    return s


# ------------------------------------------------------------------ Part 9
def part9():
    s = part_head("p9", "Part 9. Significance Tests for a Difference of Proportions")
    s += [P("To test whether two proportions are different, the null hypothesis says there is <b>no "
            "difference</b>: $H_0$: $p_1 - p_2 = 0$ (that is, $p_1 = p_2$). If $H_0$ is true, both groups share one "
            "proportion, so we combine (<b>pool</b>) the two samples to estimate it."),
          box("Two-sample z-test for $p_1 - p_2$", [
              "Hypotheses: $H_0$: $p_1 - p_2 = 0$ against $H_a$: $p_1 - p_2 > 0$, $< 0$ or $\\neq 0$.",
              "Pooled (combined) proportion: $\\hat{p}_C$ = " + fr('x_1 + x_2', 'n_1 + n_2') + " = "
              + fr('\\mathrm{total\\ successes}', '\\mathrm{total\\ sample\\ size}') + ".",
              "Conditions: Random and 10% as for the interval. Large Counts: $n_1\\hat{p}_C$, $n_1(1-\\hat{p}_C)$, "
              "$n_2\\hat{p}_C$ and $n_2(1-\\hat{p}_C)$ are all at least 10.",
              disp("z = \\dfrac{(\\hat{p}_1 - \\hat{p}_2) - 0}{\\sqrt{\\hat{p}_C(1-\\hat{p}_C)"
                   "\\left(\\dfrac{1}{n_1} + \\dfrac{1}{n_2}\\right)}}", size=12.5, space=2),
              f"Calculator: {C('STAT, TESTS, 2-PropZTest')}. (The test uses the pooled $\\hat{{p}}_C$; the interval "
              "does not.)"], "key")]
    s += example("9.1", "Text reminders at a library (one-sided test)", [
        "A library randomly assigns 500 members to two groups of 250. One group gets a text reminder two days "
        "before books are due; the other gets no reminder. In the reminder group 205 members return their books on "
        "time; in the other group 185 do. Do the data give convincing evidence at the $\\alpha$ = 0.05 level that "
        "reminders increase the proportion of on-time returns?"], [
        labeled("State.", "$H_0$: $p_R - p_N = 0$, $H_a$: $p_R - p_N > 0$, where $p_R$ and $p_N$ are the true "
                "proportions of on-time returns for members like these with and without reminders. "
                "$\\alpha$ = 0.05."),
        labeled("Plan.", f"Two-sample z-test for $p_R - p_N$. Random: random assignment. \u2713 Large Counts: "
                f"$\\hat{{p}}_C$ = {fr('205 + 185', '250 + 250')} = 0.78; 250(0.78) = 195 and 250(0.22) = 55 for "
                "each group, all \u2265 10. \u2713"),
        side([labeled("Do.", "$\\hat{p}_R$ = 0.82, $\\hat{p}_N$ = 0.74, difference 0.08."),
              disp("z = \\dfrac{0.08}{\\sqrt{0.78(0.22)\\left(\\dfrac{1}{250} + \\dfrac{1}{250}\\right)}} = "
                   "\\dfrac{0.08}{0.0371} \\approx 2.16", size=11),
              P("P-value = $P(Z \\geq 2.16)$ = 1 \u2212 0.9846 = <b>0.0154</b>. Calculator: "
                f"{C('2-PropZTest')} gives $z$ = 2.159, P-value = <b>0.0154</b>.", step)],
             [figure(F("ex91"), "The P-value if there is no difference.", width=TEXT_W * 0.36, key="f_ex91")],
             TEXT_W * 0.62),
        labeled("Conclude.", "0.0154 < 0.05, so we reject $H_0$. We have convincing evidence that text reminders "
                "increase the proportion of on-time returns. Because the members were <b>randomly assigned</b>, "
                "we can say the reminders <b>caused</b> the increase (for members like these) (Figure "
                "[[f_ex91]]).")])
    s += example("9.2", "Left-handed men and women (two-sided test)", [
        "In a random sample of 120 men in a large city, 15 are left-handed. In a separate random sample of 150 "
        "women, 14 are left-handed. Is there convincing evidence at the $\\alpha$ = 0.05 level that the proportions "
        "of left-handed men and women in the city are different?"], [
        labeled("State.", "$H_0$: $p_M - p_W = 0$, $H_a$: $p_M - p_W \\neq 0$, where $p_M$ and $p_W$ are the "
                "proportions of all men and all women in the city who are left-handed. $\\alpha$ = 0.05."),
        labeled("Plan.", f"Two-sample z-test. Random: independent random samples. \u2713 10%: 120 and 150 are less "
                f"than 10% of the men and women in a large city. \u2713 Large Counts: $\\hat{{p}}_C$ = "
                f"{fr('15 + 14', '120 + 150')} = {fr(29, 270)} \u2248 0.1074; 120(0.1074) \u2248 12.9, "
                "120(0.8926) \u2248 107.1, 150(0.1074) \u2248 16.1, 150(0.8926) \u2248 133.9, all \u2265 10. \u2713"),
        side([labeled("Do.", f"$\\hat{{p}}_M$ = {fr(15, 120)} = 0.125, $\\hat{{p}}_W$ = {fr(14, 150)} \u2248 "
                      "0.0933, difference \u2248 0.0317."),
              disp("z = \\dfrac{0.0317}{\\sqrt{0.1074(0.8926)\\left(\\dfrac{1}{120} + \\dfrac{1}{150}\\right)}} "
                   "= \\dfrac{0.0317}{0.0379} \\approx 0.84", size=11),
              P("Two-sided: P-value = 2(1 \u2212 0.7995) = <b>0.4010</b>. Calculator: $z$ = 0.835, P-value = "
                "<b>0.4037</b>.", step)],
             [figure(F("ex92"), "Two-sided P-value: both tails.", width=TEXT_W * 0.36, key="f_ex92")],
             TEXT_W * 0.62),
        labeled("Conclude.", "0.40 > 0.05, so we fail to reject $H_0$. We do not have convincing evidence that "
                "the proportions of left-handed men and women in the city are different (Figure [[f_ex92]]). A "
                "difference this large would happen in about 40% of samples even if the proportions were equal.")])
    s += [box("Scope of inference: what can we conclude?", [
              "* <b>Random sampling</b> from a population lets us <b>generalize</b> the result to that population.",
              "* <b>Random assignment</b> in an experiment lets us conclude <b>cause and effect</b>.",
              "* An observational study with random samples: generalize, but no cause and effect. An experiment "
              "with volunteers: cause and effect, but only for subjects like these."], "green")]
    s += checkpoint(9, [
        ("9.1", "In a random sample of 120 students at College A, 36 bike to campus. In a random sample of 150 "
                "students at College B, 24 bike to campus. Find the pooled proportion $\\hat{p}_C$ and check the "
                "Large Counts condition for a two-sample z-test."),
        ("9.2", "What kind of conclusion (generalize to a population? cause and effect?) is possible in each study?",
         ["Random samples of drivers in two cities are asked whether they text while driving.",
          "Volunteers are randomly assigned to a new or an old exercise program.",
          "A random sample of a school\u2019s students is split at random into two groups that get different "
          "study guides."]),
        ("9.3", "Use the data in Problem 9.1. Is there convincing evidence at the $\\alpha$ = 0.05 level that the "
                "proportions of all students who bike to campus are different at the two colleges? Use the four "
                "steps."),
        ("9.4", "In an experiment, 300 smokers who want to quit are randomly assigned to wear a nicotine patch or a "
                "placebo patch, 150 in each group. After 3 months, 42 in the nicotine group and 27 in the placebo "
                "group have quit. Do the data give convincing evidence at the $\\alpha$ = 0.05 level that the "
                "nicotine patch increases the proportion who quit? Use the four steps."),
        ("9.5", "Use the data in Problem 9.4.",
         ["Construct a 90% confidence interval for $p_{\\mathrm{nicotine}} - p_{\\mathrm{placebo}}$.",
          "Explain why the standard error in (a) is not the same as the one in the test in Problem 9.4.",
          "Is the interval consistent with the decision in Problem 9.4? (A one-sided test at $\\alpha$ = 0.05 "
          "matches a 90% interval.)"])])
    return s
