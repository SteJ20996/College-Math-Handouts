"""Front matter and Parts 1-3 of Statistics Handout 8 (Inference for Proportions)."""
import os
from lib import *
import data8 as D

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


def zcalc(lo, hi, mu, sd):
    return C(f"normalcdf({lo}, {hi}, {mu}, {sd})")


def four_steps():
    return box("The four-step process for inference", [
        "* <b>State:</b> say what parameter you want to estimate or test, in context. For a test, also give the "
        "hypotheses and the significance level $\\alpha$.",
        "* <b>Plan:</b> name the procedure (for example, \u201cone-sample z-interval for $p$\u201d) and check its "
        "conditions.",
        "* <b>Do:</b> do the calculations: the interval, or the test statistic and P-value.",
        "* <b>Conclude:</b> answer the question in context."], "green")


# ------------------------------------------------------------------ front
def front(m):
    title_st = ParagraphStyle("t", fontName="Sans-Bold", fontSize=24, leading=30, textColor=NAVY, alignment=TA_CENTER)
    pre_st = ParagraphStyle("pre", fontName="Sans", fontSize=12, leading=16, textColor=BLUE, alignment=TA_CENTER)
    sub_st = ParagraphStyle("sub", fontName="Sans", fontSize=11.5, leading=15, textColor=BLUE, alignment=TA_CENTER)
    s = [Spacer(1, 6), Paragraph("Statistics Handout 8", pre_st), Spacer(1, 6),
         Paragraph("Inference for Proportions", title_st), Spacer(1, 4),
         Paragraph("Confidence intervals and significance tests for one proportion and for the difference of two "
                   "proportions", sub_st),
         Spacer(1, 8)]
    s.append(box("What you will learn", [
        "* What a confidence interval is, and how to interpret the interval and the confidence level correctly",
        "* How to build a one-sample z-interval for a proportion $p$, and how to choose a sample size",
        "* The logic of a significance test: hypotheses, P-values, the significance level and conclusions",
        "* How to carry out a one-sample z-test for a proportion",
        "* Type I and Type II errors, and the power of a test",
        "* How intervals and two-sided tests agree",
        "* Confidence intervals and significance tests for the difference of two proportions $p_1 - p_2$"], "key"))
    s.append(box("How to use this handout", [
        "Read each part in order. After each new idea there is a <b>Worked Example</b> with every step shown, "
        "followed by a <b>Checkpoint</b> of practice problems that go from easy to hard. Try every problem before you "
        "look at the answers.",
        "This handout builds on the normal distribution (Handout 2), random sampling and experiments (Handout 4) and "
        "the sampling distribution of $\\hat{p}$ (Handout 7). Standard errors are rounded to 4 decimal places and "
        "interval endpoints usually to 3. Calculator commands are shown like this: "
        f"{C('1-PropZInt')}. At the end there is a <b>Mixed Practice</b> set with exam-style multiple-choice and "
        "free-response questions, a <b>Summary</b>, and full <b>Answers</b>."], "green"))
    head = Paragraph("Contents", ParagraphStyle("ch", fontName="Sans-Bold", fontSize=13, textColor=BLUE,
                                                spaceBefore=4, spaceAfter=6))
    s.append(head)
    toc = [("p1", "Part 1. The Idea of a Confidence Interval"),
           ("p2", "Part 2. A Confidence Interval for a Proportion"),
           ("p3", "Part 3. Margin of Error and Sample Size"),
           ("p4", "Part 4. The Logic of Significance Tests"),
           ("p5", "Part 5. A Significance Test for a Proportion"),
           ("p6", "Part 6. Type I and Type II Errors and Power"),
           ("p7", "Part 7. Confidence Intervals and Tests Together"),
           ("p8", "Part 8. A Confidence Interval for a Difference of Proportions"),
           ("p9", "Part 9. A Significance Test for a Difference of Proportions"),
           ("mx", "Mixed Practice"), ("sm", "Summary of Key Ideas"), ("an", "Answers with Steps")]
    for k, t in toc:
        s.append(TOCLine(t, m.get(k, 0)))
    s.append(PageBreak())
    return s


# ------------------------------------------------------------------ Part 1
def part1():
    s = part_head("p1", "Part 1. The Idea of a Confidence Interval")
    s += [sec("1.1 From a sample to the population"),
          P("In Handout 7 we started from a known population proportion $p$ and asked how the sample proportion "
            "$\\hat{p}$ behaves. In real life it is the other way around: we know $\\hat{p}$ from one sample, and we "
            "want to know the unknown $p$. Using sample data to draw conclusions about a population is called "
            "<b>statistical inference</b>. This handout gives two tools: <b>confidence intervals</b> (to estimate $p$) "
            "and <b>significance tests</b> (to check a claim about $p$)."),
          P("The value of $\\hat{p}$ is our best single guess for $p$. It is called a <b>point estimate</b>. But "
            "$\\hat{p}$ is almost never exactly equal to $p$, because of sampling variability. So instead of one "
            "number, we give a range of plausible values."),
          box("Confidence interval", [
              "A <b>confidence interval</b> for a parameter has the form",
              disp("\\mathrm{point\\ estimate} \\pm \\mathrm{margin\\ of\\ error}", size=11.5, space=2),
              "The <b>margin of error</b> says how far the estimate could be from the parameter because of sampling "
              "variability. The <b>confidence level</b> $C$ (for example 95%) says how often the method captures "
              "the parameter in repeated samples."], "key"),
          sec("1.2 Why the method works"),
          P("Figure [[f_idea]] shows the idea. When the conditions of Handout 7 hold, $\\hat{p}$ is approximately "
            "normal with mean $p$. In 95% of all samples, $\\hat{p}$ lands within 1.96 standard deviations of $p$. "
            "Whenever that happens, the interval $\\hat{p} \\pm 1.96$ SD reaches back to $p$ and <b>captures</b> it "
            "(Samples 1 and 2). In the other 5% of samples, $\\hat{p}$ is too far out and the interval misses $p$ "
            "(Sample 3)."),
          figure(F("ci_idea"), "Top: 95% of all values of $\\hat{p}$ are within 1.96 standard deviations of $p$. "
                 "Bottom: an interval of half-width 1.96 SD captures $p$ exactly when its $\\hat{p}$ is in that "
                 "middle 95%.", width=TEXT_W * 0.84, key="f_idea"),
          P(f"Figure [[f_sim]] shows a simulation. We took 50 random samples of size 100 from a population with "
            f"$p$ = 0.60 and made a 95% interval from each one. {D.SIM_CAP} of the 50 intervals (blue) capture "
            f"$p$ = 0.60, and {50 - D.SIM_CAP} (orange) miss it. In the long run, about 95% of such intervals "
            "capture $p$."),
          figure(F("ci_sim"), "Fifty 95% confidence intervals from 50 random samples ($n$ = 100, $p$ = 0.60). "
                 f"{D.SIM_CAP} capture $p$; {50 - D.SIM_CAP} (orange) miss it.", width=TEXT_W * 0.84, key="f_sim"),
          box("How to interpret", [
              "<b>The interval</b> (template): \u201cWe are 95% confident that the interval from ___ to ___ captures "
              "the true proportion of [population] who [context].\u201d",
              "<b>The confidence level</b>: \u201cIf we take many random samples of the same size and build a 95% "
              "interval from each one, about 95% of these intervals will capture the true proportion "
              "$p$.\u201d",
              "The confidence level is about the <b>method</b>, not about one interval. A single interval either "
              "captures $p$ or it does not; we just do not know which. So do <b>not</b> say \u201cthere is a 95% "
              "probability that $p$ is in this interval\u201d."], "note")]
    s += example("1.1", "Reading a confidence interval", [
        "A random sample of adults in a town was asked whether they own a dog. A 95% confidence interval for the "
        "proportion of all adults in the town who own a dog is 0.312 to 0.388.",
        "(a) Find the point estimate and the margin of error. (b) Interpret the interval. (c) Is it plausible that "
        "30% of the adults own a dog? Is 35% plausible?"], [
        labeled("(a)", f"The point estimate is the midpoint: $\\hat{{p}}$ = {fr('0.312 + 0.388', 2)} = <b>0.350</b>. "
                f"The margin of error is half the width: {fr('0.388 - 0.312', 2)} = <b>0.038</b>. So the interval is "
                "0.350 \u00b1 0.038."),
        labeled("(b)", "We are 95% confident that the interval from 0.312 to 0.388 captures the true proportion of "
                "all adults in the town who own a dog."),
        labeled("(c)", "0.30 is <b>below</b> the interval, so 30% is <b>not</b> a plausible value. 0.35 is inside "
                "the interval, so 35% <b>is</b> plausible. (Values inside a confidence interval are plausible values "
                "of the parameter.)")])
    s += example("1.2", "Right and wrong interpretations", [
        "A student builds a 90% confidence interval for $p$, the proportion of all students at her school who walk "
        "to school, and gets 0.21 to 0.29. Which statements are correct?",
        "(a) There is a 90% probability that $p$ is between 0.21 and 0.29.",
        "(b) If many students took random samples of the same size and each built a 90% interval, about 90% of "
        "their intervals would capture $p$.",
        "(c) 90% of all students at the school walk between 0.21 and 0.29 miles.",
        "(d) We are 90% confident that the interval from 0.21 to 0.29 captures the proportion of all students at "
        "the school who walk to school."], [
        labeled("(a)", "<b>Wrong.</b> $p$ is a fixed number. Once the interval is made, $p$ is either in it or not; "
                "the 90% is about the method."),
        labeled("(b)", "<b>Correct.</b> This is the meaning of the confidence level."),
        labeled("(c)", "<b>Wrong.</b> The interval is about a proportion of students, not about distances."),
        labeled("(d)", "<b>Correct.</b> This is the interpretation of the interval.")])
    s += checkpoint(1, [
        ("1.1", "A 95% confidence interval for the proportion of students at a college who live on campus is 0.38 "
                "to 0.46.",
         ["Find the point estimate and the margin of error.",
          "Is 0.40 a plausible value of the proportion? Is 0.50?"]),
        ("1.2", "Interpret the interval in Problem 1.1 in context."),
        ("1.3", "A news report says: \u201c52% of voters support Measure B. The poll has a margin of error of 3 "
                "percentage points at 95% confidence.\u201d",
         ["Give the confidence interval.",
          "Can we be confident that a majority (more than half) of voters support Measure B? Explain."]),
        ("1.4", "Use Problem 1.1. Which statement correctly interprets the confidence level of 95%? Explain what is "
                "wrong with each of the others.",
         ["95% of all students at the college live on campus.",
          "There is a 95% probability that the true proportion is between 0.38 and 0.46.",
          "If we took many random samples of the same size and made a 95% interval from each, about 95% of the "
          "intervals would capture the true proportion.",
          "95% of all samples give a sample proportion between 0.38 and 0.46."]),
        ("1.5", "A researcher makes 40 different 90% confidence intervals from 40 independent random samples.",
         ["How many of the intervals should she expect to capture their parameters?",
          "Find the probability that all 40 intervals capture their parameters. (Hint: binomial, Handout 6.)"])])
    return s


# ------------------------------------------------------------------ Part 2
def part2():
    s = part_head("p2", "Part 2. A Confidence Interval for a Proportion", need=140)
    s += [sec("2.1 Critical values $z^*$"),
          side([P("For a confidence level $C$, the <b>critical value</b> $z^*$ is the number such that the middle "
                  "area $C$ under the standard normal curve lies between $-z^*$ and $z^*$ (Figure [[f_zs]]). The two "
                  "tails then have area (1 \u2212 $C$)/2 each. Table [[t_zs]] lists the most common values."),
                P("To find $z^*$ for any $C$: the area to the <b>left</b> of $z^*$ is $C$ + (1 \u2212 $C$)/2. Look "
                  f"it up in the body of the z-table, or use {C('invNorm')} with that area.")],
               [figure(F("zstar"), "Critical values: the middle area is $C$ and each tail has area "
                       "(1 \u2212 $C$)/2.", width=TEXT_W * 0.55, key="f_zs")], TEXT_W * 0.44),
          table([["Confidence level", "80%", "90%", "95%", "98%", "99%"],
                 ["Critical value $z^*$", "1.282", "1.645", "1.960", "2.326", "2.576"]],
                col_widths=[130, 58, 58, 58, 58, 58], caption_text="Common critical values. To find any other: "
                f"{C('invNorm(area to the left)')}.", key="t_zs")]
    s += example("2.1", "A critical value for 92% confidence", [
        "Find $z^*$ for a 92% confidence interval."], [
        labeled("Area.", "Each tail has area (1 \u2212 0.92)/2 = 0.04, so the area to the left of $z^*$ is "
                "0.92 + 0.04 = 0.96 (Figure [[f_zs]](b))."),
        labeled("Table.", "The closest area in the z-table is 0.9599, at $z$ = 1.75. So $z^*$ \u2248 1.75."),
        labeled("Calculator.", f"{C('invNorm(0.96)')} = 1.7507, so $z^*$ \u2248 <b>1.751</b>.")])
    s += [sec("2.2 The one-sample z-interval for $p$"),
          P("From Handout 7, the standard deviation of $\\hat{p}$ is $\\sqrt{p(1-p)/n}$. We do not know $p$, so we "
            "replace it by $\\hat{p}$. The result is called the <b>standard error</b> (SE) of $\\hat{p}$: an "
            "estimate of the standard deviation from the data."),
          box("One-sample z-interval for a proportion", [
              disp("\\hat{p} \\pm z^* \\sqrt{\\dfrac{\\hat{p}(1-\\hat{p})}{n}}", size=12.5, space=2),
              "Here $z^*\\sqrt{\\hat{p}(1-\\hat{p})/n}$ is the margin of error. Conditions:",
              "* <b>Random:</b> the data come from a random sample from the population of interest.",
              "* <b>10%:</b> when sampling without replacement, $n \\leq 0.10N$ (the sample is at most 10% of the "
              "population).",
              "* <b>Large Counts:</b> $n\\hat{p} \\geq 10$ and $n(1-\\hat{p}) \\geq 10$; that is, at least 10 "
              "successes and at least 10 failures in the sample.",
              f"Calculator: {C('STAT, TESTS, 1-PropZInt')}, enter $x$ (number of successes), $n$ and the "
              "confidence level."], "key"),
          four_steps()]
    s += example("2.2", "Support for a bike lane", [
        "In a random sample of 500 adults from a city of 200,000 adults, 315 said they support a new bike lane. "
        "Construct and interpret a 95% confidence interval for the proportion of all adults in the city who support "
        "the bike lane."], [
        labeled("State.", "We want to estimate $p$ = the proportion of all adults in the city who support the bike "
                "lane, with 95% confidence."),
        labeled("Plan.", "One-sample z-interval for $p$. Random: random sample of adults. \u2713 10%: 500 \u2264 "
                "0.10(200,000) = 20,000. \u2713 Large Counts: 315 successes and 500 \u2212 315 = 185 failures, both "
                "\u2265 10. \u2713"),
        labeled("Do.", f"$\\hat{{p}}$ = {fr(315, 500)} = 0.63."),
        disp("\\mathrm{SE} = \\sqrt{\\dfrac{0.63(0.37)}{500}} = \\sqrt{0.0004662} \\approx 0.0216", size=11.5),
        disp("0.63 \\pm 1.96(0.0216) = 0.63 \\pm 0.0423 = (0.588,\\ 0.672)", size=11.5),
        P(f"Calculator: {C('1-PropZInt(x: 315, n: 500, C-Level: 0.95)')} gives (0.588, 0.672).", step),
        labeled("Conclude.", "We are 95% confident that the interval from 0.588 to 0.672 captures the true "
                "proportion of all adults in the city who support the bike lane. All the values are above 0.5, so "
                "the data give convincing evidence that a majority supports it.")])
    s += example("2.3", "When can we not use the interval?", [
        "Explain whether the conditions for a one-sample z-interval for $p$ are met.",
        "(a) A teacher asks the 30 students in her first-period class whether they ate breakfast; 21 did.",
        "(b) A random sample of 80 cars in a city with 50,000 cars finds 6 with a broken light.",
        "(c) A random sample of 150 students from a school of 900 finds 48 who play an instrument."], [
        labeled("(a)", "<b>Not met.</b> The class is not a random sample of any larger population (Random fails). "
                "The interval would describe nothing useful."),
        labeled("(b)", "<b>Not met.</b> Only 6 successes, which is less than 10 (Large Counts fails). The "
                "sampling distribution of $\\hat{p}$ is not close enough to normal."),
        labeled("(c)", "<b>Not met.</b> 150 > 0.10(900) = 90, so the 10% condition fails. (Large Counts is fine: "
                "48 and 102.)")])
    s += checkpoint(2, [
        ("2.1", "Find the critical value $z^*$ for each confidence level.", ["90%", "98%", "85%"]),
        ("2.2", "Check the conditions for a one-sample z-interval for $p$. If a condition fails, name it.",
         ["A random sample of 80 students from a school of 600; 12 are left-handed.",
          "A website asks visitors to vote; 2,000 visitors vote and 1,240 say yes.",
          "A random sample of 150 adults from a large city; 9 have been to Antarctica.",
          "A random sample of 1,200 adults from a large state; 540 own a pet."]),
        ("2.3", "In a random sample of 250 drivers in a large city, 70 said they had used a phone while driving in "
                "the past week. Find a 90% confidence interval for the proportion of all drivers in the city who did "
                "this. Show the formula and check the conditions."),
        ("2.4", "In a random sample of 1,000 adults in a country, 610 said they cook dinner at home at least five "
                "nights a week. Use the four-step process to construct and interpret a 99% confidence interval for "
                "the proportion of all adults in the country who do this."),
        ("2.5", "A 95% confidence interval for a proportion, based on a random sample, is 0.444 to 0.556.",
         ["Find $\\hat{p}$ and the margin of error.",
          "About how large was the sample? (Hint: solve the margin-of-error formula for $n$.)"])])
    return s


# ------------------------------------------------------------------ Part 3
def part3():
    s = part_head("p3", "Part 3. Margin of Error and Sample Size", need=140)
    s += [sec("3.1 What makes the margin of error smaller?"),
          P("The margin of error is $z^*\\sqrt{\\hat{p}(1-\\hat{p})/n}$. It has two parts we can control:"),
          box("What changes the margin of error", [
              "* <b>Confidence level.</b> A higher confidence level means a larger $z^*$, so a <b>wider</b> interval. "
              "To be more sure of capturing $p$, we must give a wider range.",
              "* <b>Sample size.</b> A larger $n$ gives a <b>narrower</b> interval. Because $n$ is under a square root, "
              "we need <b>4 times</b> the sample size to cut the margin of error <b>in half</b>.",
              "* The size of the population does not matter, as long as the 10% condition holds.",
              "The margin of error covers only <b>sampling variability</b> (chance). It does <b>not</b> cover bias "
              "from undercoverage, nonresponse, response bias or badly worded questions (Handout 4)."], "key")]
    s += example("3.1", "Three confidence levels", [
        "Use the bike-lane data from Example 2.2 ($\\hat{p}$ = 0.63, $n$ = 500, SE = 0.0216). Find the 90%, 95% "
        "and 99% confidence intervals and compare them."], [
        table([["Confidence level", "$z^*$", "Margin of error", "Interval (4 decimal places)"],
               ["90%", "1.645", "1.645(0.0216) = 0.0355", "(0.5945, 0.6655)"],
               ["95%", "1.960", "1.960(0.0216) = 0.0423", "(0.5877, 0.6723)"],
               ["99%", "2.576", "2.576(0.0216) = 0.0556", "(0.5744, 0.6856)"]],
              col_widths=[100, 50, 150, 150], caption_text="The same data at three confidence levels.",
              key="t_widths"),
        P("The higher the confidence level, the wider the interval (Figure [[f_wid]](a)). Figure [[f_wid]](b) shows "
          "the other way to get a narrower interval: with the same $\\hat{p}$ but 4 times the sample size "
          "($n$ = 2,000), the 95% margin of error is cut in half, from 0.0423 to about 0.0212.", step),
        figure(F("widths"), "(a) Higher confidence gives a wider interval. (b) Four times the sample size gives half "
               "the margin of error.", width=TEXT_W * 0.88, key="f_wid")])
    s += [sec("3.2 Choosing the sample size"),
          P("Before collecting data, we can choose $n$ so that the margin of error is at most some value $M$. We need "
            "a guess $p^*$ for $\\hat{p}$."),
          box("Sample size for a desired margin of error", [
              disp("z^* \\sqrt{\\dfrac{p^*(1-p^*)}{n}} \\leq M \\quad\\Longrightarrow\\quad "
                   "n \\geq \\left(\\dfrac{z^*}{M}\\right)^2 p^*(1-p^*)", size=12, space=2),
              "* Use a guess $p^*$ from an earlier study if there is one.",
              "* If there is no guess, use $p^*$ = 0.5. This gives the largest value of $p^*(1-p^*)$, so the margin "
              "of error will be at most $M$ whatever $\\hat{p}$ turns out to be.",
              "* Always round $n$ <b>up</b> to the next whole number."], "key")]
    s += example("3.2", "How many people to ask?", [
        "A school wants to estimate the proportion of its students who would use a new study room, with a margin of "
        "error of at most 0.03 at 95% confidence. (a) How many students should they ask if they have no guess for "
        "the proportion? (b) How many if an earlier survey found about 20%?"], [
        labeled("(a)", "Use $p^*$ = 0.5:"),
        disp("n \\geq \\left(\\dfrac{1.96}{0.03}\\right)^2 (0.5)(0.5) = 1067.11", size=11.5),
        P("Round up: they need at least <b>1,068</b> students.", step),
        labeled("(b)", "Use $p^*$ = 0.2:"),
        disp("n \\geq \\left(\\dfrac{1.96}{0.03}\\right)^2 (0.2)(0.8) = 682.95", size=11.5),
        P("Round up: at least <b>683</b> students. A good guess far from 0.5 saves a lot of work. (If the school "
          "has fewer than 10 times this many students, the 10% condition fails, and the margin of error would "
          "actually be a little smaller.)", step)])
    s += checkpoint(3, [
        ("3.1", "A 95% confidence interval for $p$ is made from a random sample of 400 people. Does each change make "
                "the interval wider, narrower, or about the same? Assume $\\hat{p}$ stays about the same.",
         ["Use 99% confidence instead of 95%.", "Use a sample of 1,600 people instead of 400.",
          "Use a sample of 100 people instead of 400.",
          "The population is twice as large (the sample is still far less than 10% of it)."]),
        ("3.2", "A polling group wants a margin of error of at most 0.04 at 90% confidence. It has no guess for the "
                "proportion. How large a sample does it need?"),
        ("3.3", "A doctor wants to estimate the proportion of patients who have a side effect from a medicine, with "
                "a margin of error of at most 0.02 at 99% confidence. Earlier studies found about 10%. How many "
                "patients should be in the sample?"),
        ("3.4", "A random sample of $n$ people gave a 95% margin of error of 0.05.",
         ["About how large a sample would give a margin of error of 0.025 at 95% confidence?",
          "What would the margin of error be with 9 times the sample size?"]),
        ("3.5", "A phone survey of a random sample of 1,500 households reports that 41% plan to buy a new car this "
                "year, with a margin of error of 2.5 percentage points. Only 30% of the households called agreed "
                "to answer.",
         ["What kind of error does the margin of error account for?",
          "Name a source of error that the margin of error does <b>not</b> account for, and explain how it could "
          "affect the result."])])
    return s
