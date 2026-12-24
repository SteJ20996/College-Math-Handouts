"""Parts 4-6 of Statistics Handout 8."""
from content_a import *


# ------------------------------------------------------------------ Part 4
def part4():
    s = part_head("p4", "Part 4. The Logic of Significance Tests")
    s += [sec("4.1 Is a claim believable?"),
          P("In Handout 7 (Example 5.2) a politician said that 60% of the voters in a large state support a new law. "
            "In a random sample of 500 voters, only $\\hat{p}$ = 0.55 supported it. We asked: <b>if the claim is "
            "true, how likely is a sample result this low?</b>"),
          P("If $p$ = 0.60, then $\\hat{p}$ is approximately normal with mean 0.60 and standard deviation "
            f"{sq('0.60(0.40)', 500)} \u2248 0.0219. Then $z$ = {fr('0.55 - 0.60', '0.0219')} \u2248 \u22122.28 and "
            "$P(\\hat{p} \\leq 0.55)$ \u2248 0.0113 (Figure [[f_null]]). A result this low would happen in only about "
            "1 sample in 100 if the claim were true. So either we were very unlucky, or the claim is wrong. Since "
            "such bad luck is rare, the sample gives <b>convincing evidence</b> against the claim. This is the logic "
            "of a <b>significance test</b>."),
          figure(F("null_dist"), "If $H_0$: $p$ = 0.60 is true, a sample proportion of 0.55 or less is very unlikely. "
                 "The shaded area is the P-value.", width=TEXT_W * 0.8, key="f_null"),
          sec("4.2 Hypotheses"),
          box("Null and alternative hypotheses", [
              "The <b>null hypothesis</b> $H_0$ is the claim we test, usually \u201cno change\u201d or \u201cno "
              "effect\u201d. For a proportion: $H_0$: $p$ = $p_0$, where $p_0$ is a number.",
              "The <b>alternative hypothesis</b> $H_a$ is the claim we are looking for evidence for. It is one of",
              disp("H_a: p < p_0 \\qquad H_a: p > p_0 \\qquad H_a: p \\neq p_0", size=11.5, space=1),
              "The first two are <b>one-sided</b>; $p \\neq p_0$ is <b>two-sided</b> (a difference in either "
              "direction).",
              "* Hypotheses are always about a <b>parameter</b> ($p$), never a statistic ($\\hat{p}$). Define $p$ "
              "in context.",
              "* Choose $H_a$ from the question, <b>before</b> looking at the data."], "key"),]
    s += example("4.1", "Writing hypotheses", [
        "Write the hypotheses for each question. Define the parameter.",
        "(a) A company says that 20% of its candies are red. A student thinks the proportion is lower.",
        "(b) Last year 65% of a school\u2019s graduates went to college. The principal wants to know whether this "
        "year\u2019s proportion is different.",
        "(c) A shop owner hopes that more than 10% of customers will use a new coupon."], [
        labeled("(a)", "$p$ = the proportion of all the company\u2019s candies that are red. $H_0$: $p$ = 0.20, "
                "$H_a$: $p$ < 0.20."),
        labeled("(b)", "$p$ = the proportion of this year\u2019s graduates who go to college. $H_0$: $p$ = 0.65, "
                "$H_a$: $p \\neq$ 0.65 (\u201cdifferent\u201d means either direction)."),
        labeled("(c)", "$p$ = the proportion of all customers who would use the coupon. $H_0$: $p$ = 0.10, "
                "$H_a$: $p$ > 0.10.")])
    s += [sec("4.3 P-values and conclusions"),
          box("P-value and significance level", [
              "The <b>P-value</b> is the probability, <b>assuming $H_0$ is true</b>, of getting a statistic as "
              "extreme as or more extreme than the one observed, in the direction of $H_a$ (Figure [[f_alt]]).",
              "A small P-value means the data would rarely happen if $H_0$ were true: evidence against $H_0$ and "
              "for $H_a$.",
              "The <b>significance level</b> $\\alpha$ (often 0.05) is chosen before the study. It is the cut-off "
              "for \u201csmall\u201d."], "key"),
          figure(F("alt_types"), "The P-value is the area in the direction of $H_a$: left tail, right tail, or both "
                 "tails.", width=TEXT_W * 0.78, key="f_alt"),
          box("Making a decision", [
              "* If P-value < $\\alpha$: <b>reject $H_0$</b>. We have <b>convincing evidence</b> for $H_a$ (in "
              "context).",
              "* If P-value \u2265 $\\alpha$: <b>fail to reject $H_0$</b>. We do <b>not</b> have convincing evidence "
              "for $H_a$ (in context).",
              "Never say \u201caccept $H_0$\u201d or \u201cwe proved $H_0$\u201d. Failing to find evidence against "
              "a claim does not show that the claim is true. The P-value is <b>not</b> the probability that $H_0$ "
              "is true."], "note")]
    s += example("4.2", "Interpreting a P-value", [
        "A food company tests $H_0$: $p$ = 0.5 against $H_a$: $p$ > 0.5, where $p$ is the proportion of all "
        "customers who prefer its new recipe to the old one. In a random sample of 100 customers, 57 prefer the new "
        "recipe ($\\hat{p}$ = 0.57). The P-value is 0.0808.",
        "(a) Interpret the P-value. (b) What is the conclusion at $\\alpha$ = 0.05? (c) At $\\alpha$ = 0.10?"], [
        labeled("(a)", "Assuming that 50% of all customers prefer the new recipe, there is a 0.0808 probability of "
                "getting a sample proportion of 0.57 or higher in a random sample of 100 customers, just by chance."),
        labeled("(b)", "0.0808 > 0.05, so we <b>fail to reject $H_0$</b>. We do not have convincing evidence that "
                "more than half of all customers prefer the new recipe."),
        labeled("(c)", "0.0808 < 0.10, so we <b>reject $H_0$</b>. At this level we have convincing evidence that "
                "more than half of all customers prefer the new recipe. The conclusion depends on $\\alpha$, which is "
                "why $\\alpha$ must be chosen <b>before</b> the data are seen.")])
    s += checkpoint(4, [
        ("4.1", "Write the hypotheses for each question. Define the parameter.",
         ["A website says that 30% of teens read for fun every day. A librarian thinks the true proportion is "
          "higher.",
          "A machine is supposed to make no more than 4% defective parts. An inspector suspects it makes more.",
          "A coin is supposed to land heads 50% of the time when spun. A student wants to know whether spinning "
          "changes this."]),
        ("4.2", "Explain what is wrong with each pair of hypotheses.",
         ["$H_0$: $\\hat{p}$ = 0.4, $H_a$: $\\hat{p}$ > 0.4",
          "$H_0$: $p$ > 0.6, $H_a$: $p$ = 0.6",
          "$H_0$: $p$ = 0.45, $H_a$: $p \\neq$ 0.55"]),
        ("4.3", "A test of $H_0$: $p$ = 0.5 against $H_a$: $p \\neq$ 0.5, where $p$ is the proportion of all students "
                "at a large school who prefer a later start time, uses a random sample of 80 students. The sample "
                "gives $\\hat{p}$ = 0.45 and a P-value of 0.371. Interpret the P-value in context."),
        ("4.4", "For each P-value, give the decision at $\\alpha$ = 0.05 and at $\\alpha$ = 0.01.",
         ["P-value = 0.003", "P-value = 0.04", "P-value = 0.07"]),
        ("4.5", "In Problem 4.3, a student writes: \u201cThe P-value is 0.371, so there is a 37.1% chance that "
                "$H_0$ is true. So we accept $H_0$: exactly half of the students prefer a later start.\u201d "
                "Explain the two mistakes and write a correct conclusion at $\\alpha$ = 0.05.")])
    return s


# ------------------------------------------------------------------ Part 5
def part5():
    s = part_head("p5", "Part 5. A Significance Test for a Proportion")
    s += [box("One-sample z-test for a proportion", [
              "Hypotheses: $H_0$: $p$ = $p_0$ against $H_a$: $p$ < $p_0$, $p$ > $p_0$ or $p \\neq p_0$.",
              "Conditions:",
              "* <b>Random:</b> a random sample from the population of interest.",
              "* <b>10%:</b> $n \\leq 0.10N$ when sampling without replacement.",
              "* <b>Large Counts:</b> $np_0 \\geq 10$ and $n(1-p_0) \\geq 10$. (Use $p_0$, not $\\hat{p}$: the test "
              "assumes $H_0$ is true.)",
              "Test statistic (the <b>standardized test statistic</b>):",
              disp("z = \\dfrac{\\hat{p} - p_0}{\\sqrt{\\dfrac{p_0(1-p_0)}{n}}}", size=12.5, space=2),
              "The P-value is the area under the standard normal curve beyond $z$ in the direction of $H_a$ "
              "(doubled for a two-sided test).",
              f"Calculator: {C('STAT, TESTS, 1-PropZTest')}, enter $p_0$, $x$, $n$ and the direction of $H_a$."],
              "key"),
          P("The test statistic says how many standard deviations $\\hat{p}$ is from $p_0$. Notice the "
            "difference from the interval: the interval uses $\\hat{p}$ in the standard error, because it does not "
            "assume any value of $p$. The test uses $p_0$, because it asks what would happen if $H_0$ were true.")]
    s += example("5.1", "A new cafeteria menu (one-sided test)", [
        "Last year, 30% of the students at a large school ate breakfast in the cafeteria. After a new menu started, "
        "a random sample of 150 students found that 57 eat breakfast there. Do the data give convincing evidence "
        "at the $\\alpha$ = 0.05 level that the proportion has increased?"], [
        labeled("State.", "$H_0$: $p$ = 0.30, $H_a$: $p$ > 0.30, where $p$ = the proportion of all students at the "
                "school who now eat breakfast in the cafeteria. $\\alpha$ = 0.05."),
        labeled("Plan.", "One-sample z-test for $p$. Random: random sample. \u2713 10%: the school is large, so "
                "150 is less than 10% of all students. \u2713 Large Counts: 150(0.30) = 45 and 150(0.70) = 105, "
                "both \u2265 10. \u2713"),
        side([labeled("Do.", f"$\\hat{{p}}$ = {fr(57, 150)} = 0.38."),
              disp("z = \\dfrac{0.38 - 0.30}{\\sqrt{\\dfrac{0.30(0.70)}{150}}} = \\dfrac{0.08}{0.0374} \\approx 2.14",
                   size=11.5),
              P("P-value = $P(Z \\geq 2.14)$ = 1 \u2212 0.9838 = <b>0.0162</b> (Figure [[f_ex51]]). Calculator: "
                f"{C('1-PropZTest')} gives $z$ = 2.138, P-value = <b>0.0163</b>.", step)],
             [figure(F("ex51"), "The P-value: the area above $\\hat{p}$ = 0.38 if $p$ = 0.30.", width=TEXT_W * 0.38,
                     key="f_ex51")], TEXT_W * 0.6),
        labeled("Conclude.", "The P-value 0.0162 < $\\alpha$ = 0.05, so we reject $H_0$. We have convincing "
                "evidence that more than 30% of all students at the school now eat breakfast in the cafeteria.")])
    s += example("5.2", "Reading the news on a phone (two-sided test)", [
        "A news website claims that half of all adults in a large country prefer to read the news on a phone. A "
        "researcher asks a random sample of 400 adults, and 182 prefer a phone. Is there convincing evidence at the "
        "$\\alpha$ = 0.05 level that the true proportion is different from one half?"], [
        labeled("State.", "$H_0$: $p$ = 0.5, $H_a$: $p \\neq$ 0.5, where $p$ = the proportion of all adults in the "
                "country who prefer to read the news on a phone. $\\alpha$ = 0.05."),
        labeled("Plan.", "One-sample z-test for $p$. Random: random sample. \u2713 10%: 400 is far less than 10% "
                "of all adults. \u2713 Large Counts: 400(0.5) = 200 and 400(0.5) = 200. \u2713"),
        side([labeled("Do.", f"$\\hat{{p}}$ = {fr(182, 400)} = 0.455."),
              disp("z = \\dfrac{0.455 - 0.5}{\\sqrt{\\dfrac{0.5(0.5)}{400}}} = \\dfrac{-0.045}{0.025} = -1.80",
                   size=11.5),
              P("Two-sided, so use both tails (Figure [[f_ex52]]): P-value = 2$P(Z \\leq {-}1.80)$ = 2(0.0359) = "
                "<b>0.0718</b>. Calculator: P-value = <b>0.0719</b>.", step)],
             [figure(F("ex52"), "Two-sided P-value: both tails beyond 0.045 from 0.5.", width=TEXT_W * 0.38,
                     key="f_ex52")], TEXT_W * 0.6),
        labeled("Conclude.", "0.0718 > 0.05, so we fail to reject $H_0$. We do <b>not</b> have convincing evidence "
                "that the proportion of all adults who prefer to read the news on a phone is different from one "
                "half. (This does not prove that it <b>is</b> one half.)")])
    s += checkpoint(5, [
        ("5.1", "A random sample of 200 people is used to test $H_0$: $p$ = 0.6 against $H_a$: $p$ > 0.6. In the "
                "sample, 132 people have the trait. Check the Large Counts condition, then find the test statistic "
                "and the P-value."),
        ("5.2", "Can a one-sample z-test be used? If not, name the condition that fails.",
         ["A random sample of 60 from a large population; $H_0$: $p$ = 0.10.",
          "A random sample of 60 from a large population; $H_0$: $p$ = 0.25.",
          "A random sample of 50 of the 300 employees at a company; $H_0$: $p$ = 0.5."]),
        ("5.3", "A delivery company says that 92% of its packages arrive on time. A consumer group takes a random "
                "sample of 500 of the company\u2019s packages and finds that 445 arrived on time. Do the data give "
                "convincing evidence at the $\\alpha$ = 0.01 level that fewer than 92% of the packages arrive on "
                "time? Use the four steps."),
        ("5.4", "A game spinner is supposed to land on red one-fourth of the time. A student spins it 300 times "
                "(the spins are independent) and gets red 90 times. Is there convincing evidence at the "
                "$\\alpha$ = 0.05 level that the spinner does not land on red one-fourth of the time? Use the four "
                "steps."),
        ("5.5", "A test of $H_0$: $p$ = 0.5 against $H_a$: $p$ > 0.5 uses a random sample of $n$ = 100 at "
                "$\\alpha$ = 0.05.",
         ["How large must $z$ be to reject $H_0$? (Hint: find the $z$ with right-tail area 0.05.)",
          "What is the smallest number of successes in the sample that leads to rejecting $H_0$? Check your answer "
          "by finding the P-value for that number and for one fewer."])])
    return s


# ------------------------------------------------------------------ Part 6
def part6():
    s = part_head("p6", "Part 6. Type I and Type II Errors and Power", need=200)
    s += [P("A test decision is based on a sample, so it can be wrong. There are two kinds of mistakes "
            "(Table [[t_err]])."),
          table([["", "$H_0$ is true", "$H_a$ is true"],
                 ["Reject $H_0$", "<b>Type I error</b>", "Correct decision"],
                 ["Fail to reject $H_0$", "Correct decision", "<b>Type II error</b>"]],
                col_widths=[130, 140, 140], caption_text="The two types of error.", key="t_err"),
          box("Errors and power", [
              "* A <b>Type I error</b> is rejecting $H_0$ when $H_0$ is true (a \u201cfalse alarm\u201d). "
              "$P(\\mathrm{Type\\ I}) = \\alpha$.",
              "* A <b>Type II error</b> is failing to reject $H_0$ when $H_a$ is true (a \u201cmissed "
              "finding\u201d). Its probability depends on the true value of $p$.",
              "* The <b>power</b> of a test against a particular alternative value of $p$ is the probability that "
              "the test correctly rejects $H_0$ when that value is true. Power = 1 \u2212 $P(\\mathrm{Type\\ II})$.",
              "Power goes <b>up</b> when (1) the sample size $n$ is larger, (2) $\\alpha$ is larger, or (3) the true "
              "value of $p$ is farther from $p_0$. A smaller $\\alpha$ means fewer Type I errors but more Type II "
              "errors."], "key"),
          P("When you describe an error in context, say what the test concludes and what is actually true. Then "
            "think about the <b>consequences</b>: which error is worse in this setting? If a Type I error is very "
            "costly, use a small $\\alpha$ such as 0.01. If a Type II error is more costly, use a larger $\\alpha$ such "
            "as 0.10.")]
    s += example("6.1", "Errors for the cafeteria test", [
        "In Example 5.1 the school tested $H_0$: $p$ = 0.30 against $H_a$: $p$ > 0.30. (a) Describe a Type I error "
        "and a Type II error in context. (b) Which error could the school have made, given its decision?"], [
        labeled("(a)", "<b>Type I:</b> the school finds convincing evidence that more than 30% of students now eat "
                "breakfast in the cafeteria, when really the proportion is still 30%. It might buy extra food that "
                "is wasted. <b>Type II:</b> the school does not find convincing evidence of an increase, when the "
                "proportion really has gone above 30%. It might not prepare enough food."),
        labeled("(b)", "The school rejected $H_0$, so only a <b>Type I error</b> is possible. (A Type II error can "
                "only happen when we fail to reject $H_0$.)")])
    s += example("6.2", "Finding the power of a test", [
        "Use the test in Example 5.1 ($H_0$: $p$ = 0.30, $H_a$: $p$ > 0.30, $n$ = 150, $\\alpha$ = 0.05). Find the "
        "power of the test if the true proportion is $p$ = 0.38."], [
        labeled("Step 1. When do we reject?", "We reject $H_0$ when $z \\geq$ 1.645 (right-tail area 0.05). In "
                "terms of $\\hat{p}$: $\\hat{p} \\geq$ 0.30 + 1.645(0.0374) = <b>0.3615</b>."),
        labeled("Step 2. Use the true $p$.", "If $p$ = 0.38, then $\\hat{p}$ is approximately normal with mean "
                "0.38 and standard deviation $\\sqrt{0.38(0.62)/150}$ \u2248 0.0396 (Large Counts: 57 and 93 "
                "\u2713)."),
        labeled("Step 3. Find the probability.", f"$z$ = {fr('0.3615 - 0.38', '0.0396')} \u2248 \u22120.47. Power "
                "= $P(Z \\geq {-}0.47)$ = 1 \u2212 0.3192 = <b>0.6808</b>. Calculator: "
                f"{zcalc('0.3615', '1E99', '0.38', '0.0396')} = 0.6798. So power \u2248 <b>0.68</b>."),
        labeled("Meaning.", "If the true proportion is 0.38, there is about a 68% chance that the test will find "
                "convincing evidence that $p$ > 0.30, and about a 32% chance of a Type II error (Figure [[f_pow]])."),
        figure(F("power"), "Blue curve: $\\hat{p}$ if $H_0$ is true; the dark area beyond the cut-off is $\\alpha$. "
               "Green curve: $\\hat{p}$ if $p$ = 0.38; the green area beyond the cut-off is the power.",
               width=TEXT_W * 0.82, key="f_pow")])
    s += checkpoint(6, [
        ("6.1", "In Problem 5.3 the consumer group tested $H_0$: $p$ = 0.92 against $H_a$: $p$ < 0.92, where $p$ is "
                "the proportion of the company\u2019s packages that arrive on time. Describe a Type I error and a "
                "Type II error in context."),
        ("6.2", "A factory tests $H_0$: $p$ = 0.02 against $H_a$: $p$ > 0.02, where $p$ is the proportion of "
                "defective parts. If it rejects $H_0$, it stops the production line for repairs, which is very "
                "expensive.",
         ["Describe a Type I error and its consequence.", "Describe a Type II error and its consequence.",
          "If the parts are used in car brakes, would you choose $\\alpha$ = 0.01 or $\\alpha$ = 0.10? Explain."]),
        ("6.3", "Does each change increase or decrease the power of a test? Assume everything else stays the same.",
         ["Increase the sample size from 150 to 300.", "Change $\\alpha$ from 0.05 to 0.01.",
          "The true proportion is 0.42 instead of 0.38 (with $H_0$: $p$ = 0.30, $H_a$: $p$ > 0.30).",
          "Change $\\alpha$ from 0.05 to 0.10."]),
        ("6.4", "A report says: \u201cThe power of the test against $p$ = 0.38 is 0.68.\u201d Interpret this "
                "number in the setting of Example 6.2, and find the probability of a Type II error for this "
                "alternative."),
        ("6.5", "Use the test in Problem 5.5 ($H_0$: $p$ = 0.5, $H_a$: $p$ > 0.5, $n$ = 100, $\\alpha$ = 0.05).",
         ["Find the cut-off: the values of $\\hat{p}$ that lead to rejecting $H_0$. (Use the normal model; do not "
          "round to a whole number of successes.)",
          "Find the power of the test if the true proportion is $p$ = 0.6.",
          "Find the probability of a Type II error for this alternative."])])
    return s
