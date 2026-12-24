"""Front matter and Parts 1-3 of Statistics Handout 9 (Inference for Means)."""
import os
from lib import *
import data9 as D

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


def se1(s, n):
    """s over root n, stacked."""
    return f"$\\dfrac{{{s}}}{{\\sqrt{{{n}}}}}$"


def se2(s1, n1, s2, n2):
    """Two-sample standard error with a full root bar."""
    return f"$\\sqrt{{\\dfrac{{{s1}^2}}{{{n1}}} + \\dfrac{{{s2}^2}}{{{n2}}}}}$"


XB = "$\\bar{x}$"
MD = "$\\mu_{\\mathrm{diff}}$"
XD = "$\\bar{x}_{\\mathrm{diff}}$"
SD_ = "$s_{\\mathrm{diff}}$"


def four_steps():
    return box("The four-step process for inference (same as Handout 8)", [
        "* <b>State:</b> the parameter in context and the confidence level; for a test, the hypotheses and "
        "$\\alpha$.",
        "* <b>Plan:</b> name the procedure (for example, \u201cone-sample t-interval for $\\mu$\u201d) and check "
        "its conditions with numbers.",
        "* <b>Do:</b> the calculations: the interval, or the test statistic, degrees of freedom and P-value.",
        "* <b>Conclude:</b> answer the question in context."], "green")


# ------------------------------------------------------------------ front
def front(m):
    title_st = ParagraphStyle("t", fontName="Sans-Bold", fontSize=24, leading=30, textColor=NAVY, alignment=TA_CENTER)
    pre_st = ParagraphStyle("pre", fontName="Sans", fontSize=12, leading=16, textColor=BLUE, alignment=TA_CENTER)
    sub_st = ParagraphStyle("sub", fontName="Sans", fontSize=11.5, leading=15, textColor=BLUE, alignment=TA_CENTER)
    s = [Spacer(1, 6), Paragraph("Statistics Handout 9", pre_st), Spacer(1, 6),
         Paragraph("Inference for Means", title_st), Spacer(1, 4),
         Paragraph("t-intervals and t-tests for one mean, for paired data, and for the difference of two means",
                   sub_st),
         Spacer(1, 8)]
    s.append(box("What you will learn", [
        "* Why we use $t$ instead of $z$ for means, and how to use the $t$ distributions and the $t$ table",
        "* How to build and interpret a one-sample t-interval for a mean $\\mu$, and how to choose a sample size",
        "* How to carry out a one-sample t-test for $\\mu$",
        "* How to analyze paired data with a paired t-interval and a paired t-test",
        "* Two-sample t-intervals and t-tests for a difference of means $\\mu_1 - \\mu_2$",
        "* How to choose the right procedure, and Type I errors, Type II errors and power for means"], "key"))
    s.append(box("How to use this handout", [
        "Read each part in order. After each new idea there is a <b>Worked Example</b> with every step shown, "
        "followed by a <b>Checkpoint</b> of practice problems that go from easy to hard. Try every problem before you "
        "look at the answers.",
        "This handout uses the sampling distribution of $\\bar{x}$ (Handout 7) and the logic of confidence "
        "intervals and significance tests (Handout 8). Sample means and standard deviations are rounded to 3 or 4 "
        "significant digits, standard errors to 4, and $t$ statistics to 2 decimal places. A <b>t table</b> is at "
        f"the end of the handout. Calculator commands are shown like this: {C('TInterval')}. At the end there is a "
        "<b>Mixed Practice</b> set with exam-style multiple-choice and free-response questions, a <b>Summary</b>, "
        "and full <b>Answers</b>."], "green"))
    head = Paragraph("Contents", ParagraphStyle("ch", fontName="Sans-Bold", fontSize=13, textColor=BLUE,
                                                spaceBefore=4, spaceAfter=6))
    s.append(head)
    toc = [("p1", "Part 1. From z to t"),
           ("p2", "Part 2. A Confidence Interval for a Mean"),
           ("p3", "Part 3. Margin of Error and Sample Size"),
           ("p4", "Part 4. A Significance Test for a Mean"),
           ("p5", "Part 5. Paired Data"),
           ("p6", "Part 6. A Confidence Interval for a Difference of Means"),
           ("p7", "Part 7. A Significance Test for a Difference of Means"),
           ("p8", "Part 8. Choosing the Right Procedure"),
           ("p9", "Part 9. Errors, Power and Robustness"),
           ("mx", "Mixed Practice"), ("sm", "Summary of Key Ideas"), ("an", "Answers with Steps"),
           ("tt", "Table: t Distribution Critical Values")]
    for k, t in toc:
        s.append(TOCLine(t, m.get(k, 0)))
    s.append(PageBreak())
    return s


# ------------------------------------------------------------------ Part 1
def part1():
    s = part_head("p1", "Part 1. From z to t")
    s += [sec("1.1 The problem with $\\sigma$"),
          P("In Handout 7 we learned that, for random samples of size $n$, the sample mean $\\bar{x}$ has mean $\\mu$ "
            "and standard deviation $\\sigma/\\sqrt{n}$. So the standardized value "
            f"$z$ = {fr('\\bar{x} - \\mu', '\\sigma/\\sqrt{n}')} has a standard normal distribution (when the "
            "sampling distribution of $\\bar{x}$ is normal)."),
          P("There is a problem: we almost never know the population standard deviation $\\sigma$. So we replace "
            "$\\sigma$ by the sample standard deviation $s$. This gives the <b>standard error</b> of $\\bar{x}$:"),
          disp("\\mathrm{SE}_{\\bar{x}} = \\dfrac{s}{\\sqrt{n}}", size=12),
          P("The standard error estimates how far $\\bar{x}$ typically is from $\\mu$ in random samples of size $n$. "
            "When we standardize with SE instead of $\\sigma/\\sqrt{n}$, we get the <b>t statistic</b>"),
          disp("t = \\dfrac{\\bar{x} - \\mu}{s/\\sqrt{n}}", size=12),
          P("The value of $s$ changes from sample to sample, so $t$ varies <b>more</b> than $z$. Its distribution is "
            "not standard normal. It is a <b>t distribution</b>."),
          box("The t distributions", [
              "* There is a different $t$ distribution for each number of <b>degrees of freedom</b> (df). For one "
              "sample, df = $n - 1$.",
              "* Each $t$ distribution is symmetric about 0, single-peaked and bell-shaped.",
              "* A $t$ distribution has <b>more spread</b> than the standard normal: more area in the tails and less "
              "in the center (Figure [[f_td]]).",
              "* As df increases, the $t$ distribution gets closer and closer to the standard normal."], "key"),
          figure(F("tdists"), "Three $t$ distributions and the standard normal curve. With few degrees of freedom the "
                 "tails are much heavier; with df = 20 the $t$ curve is almost the normal curve.",
                 width=TEXT_W * 0.8, key="f_td")]
    s += example("1.1", "The standard error of a mean", [
        "A random sample of 16 batteries of one brand lasted a mean of $\\bar{x}$ = 41.3 hours, with standard "
        "deviation $s$ = 3.6 hours. (a) Find and interpret the standard error of $\\bar{x}$. (b) How many degrees "
        "of freedom does the $t$ statistic have?"], [
        labeled("(a)", f"SE = {se1('3.6', 16)} = {fr('3.6', 4)} = <b>0.9 hours</b>. In random samples of 16 "
                "batteries, the sample mean lifetime typically differs from the true mean lifetime $\\mu$ by about "
                "0.9 hours."),
        labeled("(b)", "df = $n - 1$ = 16 \u2212 1 = <b>15</b>.")])
    s += [sec("1.2 Critical values $t^*$"),
          side([P("For a confidence level $C$, the <b>critical value</b> $t^*$ is the number with area $C$ between "
                  "$-t^*$ and $t^*$ under the $t$ curve with the right df (Figure [[f_ts]])."),
                P(f"<b>Table:</b> use the t table at the end of the handout. Find the row for df and the column for "
                  f"the confidence level. If df is not in the table, use the next <b>smaller</b> df. This gives a "
                  f"slightly larger $t^*$, so the interval is a little wider (safer)."),
                P(f"<b>Calculator:</b> {C('invT(area to the left, df)')}, where the area to the left of $t^*$ is "
                  "$C$ + (1 \u2212 $C$)/2.")],
               [figure(F("tstar"), "For 95% confidence with df = 14, $t^*$ = 2.145.", width=TEXT_W * 0.45,
                       key="f_ts")], TEXT_W * 0.53)]
    s += example("1.2", "Finding critical values", [
        "Find $t^*$ for each confidence interval for a mean. (a) 95% confidence, $n$ = 15. (b) 90% confidence, "
        "$n$ = 25. (c) 99% confidence, $n$ = 48."], [
        labeled("(a)", f"df = 14. In the row df = 14 and the column 95%: $t^*$ = <b>2.145</b> (Figure [[f_ts]]). "
                f"Calculator: {C('invT(0.975, 14)')} = 2.145."),
        labeled("(b)", f"df = 24. Row 24, column 90%: $t^*$ = <b>1.711</b>. Calculator: {C('invT(0.95, 24)')} "
                "= 1.711."),
        labeled("(c)", f"df = 47 is not in the table, so use df = 40: $t^*$ = <b>2.704</b>. Calculator: "
                f"{C('invT(0.995, 47)')} = <b>2.685</b>. Both are larger than $z^*$ = 2.576 for 99% confidence.")])
    s += checkpoint(1, [
        ("1.1", "True or false? Explain each answer.",
         ["Every $t$ distribution is symmetric about 0.",
          "A $t$ distribution has less area in its tails than the standard normal distribution.",
          "As the degrees of freedom increase, the $t$ distribution gets closer to the standard normal.",
          "For a sample of size 12, the $t$ statistic has 12 degrees of freedom."]),
        ("1.2", "Find $t^*$ for each confidence interval for a mean. Give the table value and the calculator value.",
         ["95% confidence, df = 9", "90% confidence, $n$ = 20", "98% confidence, $n$ = 31",
          "95% confidence, $n$ = 75"]),
        ("1.3", "A random sample of 25 adults spent a mean of 5.2 hours per day looking at screens, with standard "
                "deviation 1.5 hours. Find and interpret the standard error of the mean."),
        ("1.4", "For 95% confidence, find $t^*$ with df = 5 and with df = 50, and compare them with $z^*$ = 1.960. "
                "Explain why $t^*$ is larger when df is small."),
        ("1.5", "Use the t table to give a range for each probability, then find it with a calculator "
                f"({C('tcdf(lower, upper, df)')}).",
         ["$P(t \\geq 2.0)$ when df = 10",
          "$P(t \\leq -1.5)$ + $P(t \\geq 1.5)$ when df = 20"])])
    return s


# ------------------------------------------------------------------ Part 2
def part2():
    s = part_head("p2", "Part 2. A Confidence Interval for a Mean", need=140)
    s += [sec("2.1 The one-sample t-interval for $\\mu$"),
          box("One-sample t-interval for a mean", [
              disp("\\bar{x} \\pm t^* \\dfrac{s}{\\sqrt{n}}, \\qquad \\mathrm{df} = n - 1", size=12.5, space=2),
              "Here $t^* s/\\sqrt{n}$ is the margin of error. Conditions:",
              "* <b>Random:</b> the data come from a random sample (or a randomized experiment).",
              "* <b>10%:</b> when sampling without replacement, $n \\leq 0.10N$.",
              "* <b>Normal/Large Sample:</b> the population distribution is approximately normal, <b>or</b> "
              "$n \\geq 30$. If $n$ < 30 and we do not know the shape of the population, graph the sample data "
              "(dotplot, stemplot, boxplot or normal probability plot). The condition is met if the graph shows "
              "<b>no strong skewness and no outliers</b>.",
              f"Calculator: {C('STAT, TESTS, TInterval')}. Choose Data (enter the list) or Stats (enter "
              "$\\bar{x}$, $s$, $n$), and the confidence level."], "key"),
          P("Why the Normal/Large Sample condition? The $t$ procedures assume the sampling distribution of "
            "$\\bar{x}$ is close to normal. That is true when the population is normal, and (by the central limit "
            "theorem, Handout 7) when $n$ is large. With a small sample, strong skewness or an outlier can make the "
            "interval wrong."),
          P("How strict is the check? A common rule of thumb:"),
          *bullets(["$n$ < 15: use $t$ procedures only if the data look close to normal (roughly symmetric, "
                    "no outliers).",
                    "15 \u2264 $n$ < 30: $t$ procedures are fine unless the graph shows strong skewness or outliers.",
                    "$n$ \u2265 30: $t$ procedures are fine even for clearly skewed data, but still look for "
                    "outliers."])]
    s += example("2.1", "Checking the Normal/Large Sample condition", [
        "Figure [[f_nc]] shows the data from three random samples. The shape of each population is unknown. For which "
        "samples is it safe to use a t-interval?",
        figure(F("normcheck"), "Dotplots of three random samples.", width=TEXT_W * 0.96, key="f_nc")], [
        labeled("(a)", "<b>Safe.</b> $n$ = 12 is small, but the dotplot is roughly symmetric with no outliers."),
        labeled("(b)", "<b>Not safe.</b> $n$ = 12 < 30, and the dotplot is strongly skewed to the right with an "
                "outlier near 24."),
        labeled("(c)", "<b>Safe.</b> The data are skewed, but $n$ = 45 \u2265 30, so the sampling distribution of "
                "$\\bar{x}$ is approximately normal.")])
    s += example("2.2", "How much do students sleep?", [
        "A random sample of 12 students from a high school of 1,800 students reported how many hours they slept "
        "on a school night:",
        P("6.5 &nbsp;&nbsp;7.0 &nbsp;&nbsp;5.5 &nbsp;&nbsp;8.0 &nbsp;&nbsp;6.0 &nbsp;&nbsp;7.5 &nbsp;&nbsp;6.5 "
          "&nbsp;&nbsp;7.0 &nbsp;&nbsp;5.0 &nbsp;&nbsp;8.5 &nbsp;&nbsp;6.0 &nbsp;&nbsp;7.0", bodyc),
        "Construct and interpret a 95% confidence interval for the mean amount of sleep for all students at the "
        "school."], [
        side([labeled("State.", "We want to estimate $\\mu$ = the mean hours of sleep on a school night for all "
                      "1,800 students at the school, with 95% confidence."),
              labeled("Plan.", "One-sample t-interval for $\\mu$. Random: random sample \u2713. 10%: 12 \u2264 "
                      "0.10(1,800) = 180 \u2713. Normal/Large Sample: $n$ = 12 < 30, but the dotplot (Figure "
                      "[[f_sl]]) shows no strong skewness and no outliers \u2713.")],
             [figure(F("sleep"), "Hours of sleep of the 12 students.", width=TEXT_W * 0.42, key="f_sl")],
             TEXT_W * 0.57),
        labeled("Do.", "From the data, $\\bar{x}$ = 6.708 and $s$ = 1.010. df = 11, so $t^*$ = 2.201."),
        disp("6.708 \\pm 2.201 \\dfrac{1.010}{\\sqrt{12}} = 6.708 \\pm 2.201(0.2917) = 6.708 \\pm 0.642 "
             "= (6.066,\\ 7.350)", size=11.5),
        P(f"Calculator: {C('TInterval')} with the data in a list gives (6.066, 7.350).", step),
        labeled("Conclude.", "We are 95% confident that the interval from 6.066 to 7.350 hours captures the true "
                "mean amount of sleep on a school night for all students at this school.")])
    s += [four_steps()]
    s += example("2.3", "An interval from summary statistics", [
        "A random sample of 40 commuters in a large city had a mean commute time of $\\bar{x}$ = 27.4 minutes with "
        "$s$ = 9.8 minutes. Construct and interpret a 90% confidence interval for the mean commute time of all "
        "commuters in the city."], [
        labeled("State.", "$\\mu$ = the mean commute time of all commuters in the city; 90% confidence."),
        labeled("Plan.", "One-sample t-interval for $\\mu$. Random sample \u2713. 10%: 40 is far less than 10% of "
                "all commuters in a large city \u2713. Normal/Large Sample: $n$ = 40 \u2265 30 \u2713."),
        labeled("Do.", f"SE = {se1('9.8', 40)} = 1.5495. df = 39 is not in the table, so use df = 30: "
                "$t^*$ = 1.697."),
        disp("27.4 \\pm 1.697(1.5495) = 27.4 \\pm 2.629 = (24.77,\\ 30.03)", size=11.5),
        P(f"Calculator: {C('TInterval')} with Stats uses df = 39 and $t^*$ = 1.685, giving (24.79, 30.01). The two "
          "answers differ a little; both are correct.", step),
        labeled("Conclude.", "We are 90% confident that the interval from 24.77 to 30.03 minutes captures the true "
                "mean commute time of all commuters in the city.")])
    s += [box("Interpreting an interval for a mean", [
        "\u201cWe are C% confident that the interval from ___ to ___ captures the <b>true mean</b> [variable] of "
        "<b>all</b> [population].\u201d",
        "The interval is about the <b>mean</b> of the population. It does <b>not</b> say that C% of individuals "
        "have values in the interval. In Example 2.3 many single commutes are shorter than 24.77 or longer than "
        "30.03 minutes."], "note")]
    s += checkpoint(2, [
        ("2.1", "Is the Normal/Large Sample condition met? Explain.",
         ["A random sample of 50 house prices; the dotplot is strongly skewed to the right.",
          "A random sample of 10 test scores; the dotplot shows one clear outlier.",
          "A random sample of 15 eggs from a farm where egg weights are known to be normally distributed.",
          "A random sample of 18 heights; the boxplot is roughly symmetric with no outliers."]),
        ("2.2", "A 95% confidence interval for the mean number of hours that students at a large college work per "
                "week is 11.2 to 14.6 hours.",
         ["Find the point estimate $\\bar{x}$ and the margin of error.",
          "Is 15 hours a plausible value of the mean? Is 12 hours?",
          "A student says, \u201c95% of the students at this college work between 11.2 and 14.6 hours a "
          "week.\u201d Is this correct? Explain."]),
        ("2.3", "A random sample of 20 bags of apples from a large shipment has mean weight $\\bar{x}$ = 3.08 "
                "pounds and $s$ = 0.12 pounds. A dotplot of the 20 weights shows no strong skewness and no outliers. "
                "Find a 95% confidence interval for the mean weight of all bags in the shipment. Check the "
                "conditions."),
        ("2.4", "A fitness club has 900 members. The resting pulse rates (beats per minute) of a random sample of "
                "10 members are",
         [], [P("68 &nbsp;&nbsp;72 &nbsp;&nbsp;64 &nbsp;&nbsp;75 &nbsp;&nbsp;70 &nbsp;&nbsp;66 &nbsp;&nbsp;80 "
                "&nbsp;&nbsp;71 &nbsp;&nbsp;69 &nbsp;&nbsp;73", bodyc),
              RP("Use the four steps to construct and interpret a 90% confidence interval for the mean resting "
                 "pulse rate of all members of the club.", ParagraphStyle("pi", parent=body, leftIndent=25))]),
        ("2.5", "A 99% confidence interval for a population mean, from a random sample of 16 observations, is "
                "41.2 to 48.8.",
         ["Find $\\bar{x}$ and the margin of error.",
          "Find the standard error and the sample standard deviation $s$.",
          "Find the 95% confidence interval from the same data."])])
    return s


# ------------------------------------------------------------------ Part 3
def part3():
    s = part_head("p3", "Part 3. Margin of Error and Sample Size", need=140)
    s += [sec("3.1 What changes the margin of error?"),
          box("The margin of error $t^* s/\\sqrt{n}$", [
              "* <b>Confidence level:</b> higher confidence gives a larger $t^*$, so a <b>wider</b> interval.",
              "* <b>Sample size:</b> a larger $n$ gives a <b>narrower</b> interval. Here $n$ helps in two ways: "
              "$s/\\sqrt{n}$ is smaller, and $t^*$ is a little smaller because df is larger.",
              "* <b>Variability:</b> a population with more spread (larger $s$) gives a wider interval.",
              "* The size of the population does not matter, as long as the 10% condition holds.",
              "* As in Handout 8, the margin of error covers only chance variation from random sampling. It does "
              "<b>not</b> cover bias (undercoverage, nonresponse, response bias, voluntary response)."], "key"),
          P("The width of a confidence interval is twice the margin of error. Because $n$ sits under a square "
            "root, cutting the margin of error in half takes about <b>four times</b> as many observations. "
            "Example 3.1 shows this with numbers.")]
    s += example("3.1", "Four times the sample size", [
        "Suppose every sample has $\\bar{x}$ = 50 and $s$ = 10. Find the 95% margin of error for $n$ = 9, 36 and "
        "144."], [
        table([["$n$", "df", "$t^*$ (invT)", "Margin of error $t^* s/\\sqrt{n}$"],
               ["9", "8", "2.306", "2.306(10/3) = 7.687"],
               ["36", "35", "2.030", "2.030(10/6) = 3.383"],
               ["144", "143", "1.977", "1.977(10/12) = 1.648"]],
              col_widths=[60, 50, 90, 210], caption_text="The same $\\bar{x}$ and $s$ with three sample sizes.",
              key="t_me"),
        P("Each time $n$ is multiplied by 4, $s/\\sqrt{n}$ is cut in half. The margin of error drops by a little "
          "<b>more</b> than half (7.687 to 3.383), because $t^*$ also gets smaller. For large $n$, $t^*$ hardly "
          "changes, so the margin of error is very close to half (3.383 to 1.648). See Figure [[f_me]].", step),
        figure(F("me_n"), "Larger samples give narrower intervals.", width=TEXT_W * 0.8, key="f_me")])
    s += [sec("3.2 Choosing the sample size"),
          P("Before collecting data, we can choose $n$ so that the margin of error is at most $M$. We cannot use "
            "$t^*$ here, because $t^*$ depends on $n$, which we do not know yet. So we use $z^*$, and a guess "
            "$\\sigma$ for the population standard deviation (from an earlier study or a small pilot study)."),
          box("Sample size for a mean", [
              disp("z^* \\dfrac{\\sigma}{\\sqrt{n}} \\leq M \\quad\\Longrightarrow\\quad "
                   "n \\geq \\left(\\dfrac{z^* \\sigma}{M}\\right)^2", size=12, space=2),
              "Always round $n$ <b>up</b> to the next whole number."], "key")]
    s += example("3.2", "Planning a commute survey", [
        "The city in Example 2.3 wants a new survey that estimates the mean commute within 2 minutes at 95% "
        "confidence, using $\\sigma$ \u2248 9.8 minutes. How many commuters should it ask?"], [
        disp("n \\geq \\left(\\dfrac{1.96(9.8)}{2}\\right)^2 = (9.604)^2 = 92.24", size=11.5),
        P("Round up: at least <b>93</b> commuters (with 92 the margin of error could be a bit over 2 minutes).",
          step)])
    s += checkpoint(3, [
        ("3.1", "A 95% confidence interval for $\\mu$ is made from a random sample of 50 people. Does each change "
                "make the interval wider, narrower or about the same? Assume $\\bar{x}$ and $s$ stay about the same "
                "unless the change says otherwise.",
         ["Use 90% confidence instead of 95%.", "Use a random sample of 200 people instead of 50.",
          "Study a population whose values are much more spread out.",
          "The population is three times as large (the sample is still far less than 10% of it)."]),
        ("3.2", "A farmer wants to estimate the mean weight of the melons in a large field within 0.5 kilograms "
                "at 95% confidence. From last year, $\\sigma$ \u2248 3 kilograms. How many melons should she "
                "weigh?"),
        ("3.3", "A teacher wants to estimate the mean score of all students in a large district on a new test, "
                "within 5 points at 99% confidence. A small pilot study gave $s$ = 20 points. How many students "
                "should be in the sample?"),
        ("3.4", "A website reports: \u201cThe mean amount people spend on lunch is \\$11.40, with a margin of error "
                "of \\$0.60 at 95% confidence.\u201d The data came from 500 visitors who chose to answer a poll "
                "on the site.",
         ["What kind of error does the margin of error account for?",
          "Name a problem with these data that the margin of error does <b>not</b> account for, and explain how "
          "it could affect the result."]),
        ("3.5", "Two random samples come from the same population and both have $s$ = 6. One has $n$ = 10 and the "
                "other has $n$ = 40.",
         ["Find the 95% margin of error for each sample. Give table and calculator values for $n$ = 40.",
          "Is the margin of error for $n$ = 40 exactly half of the one for $n$ = 10? Explain why or why "
          "not."])])
    return s
