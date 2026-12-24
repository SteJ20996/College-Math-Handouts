"""Front matter and Parts 1-3 of Statistics Handout 7 (Sampling Distributions)."""
import os
from lib import *

F = lambda n: os.path.join(FIGDIR, n + ".png")


def C(s):
    """Calculator command in monospace."""
    return f'<font name="Mono" size="9.5">{s}</font>'


def part_head(key, title, need=160):
    return [CondPageBreak(need), Marker(key), Paragraph(title, h_part)]


def wh(tex, size=9.5):
    """White math image for a navy table header cell."""
    path, w, h, d = math_img(tex, size, color=(1, 1, 1))
    return Image(path, width=w, height=h)


def sec(t):
    return Paragraph(rich(t, 12.5), h_sec)


def fr(a, b):
    """Stacked fraction."""
    return f"$\\dfrac{{{a}}}{{{b}}}$"


def kp(t):
    return f'<font color="#2F7D4F"><b>{t}</b></font>'


def dtable(xs, ps, xlab="Value $x$", plab="Probability $P(X = x)$", first_w=128, col_w=None, caption_text=None,
           key=None, font_size=10):
    """A probability distribution table: one row of values, one row of probabilities."""
    n = len(xs)
    col_w = col_w or min(58, (TEXT_W - first_w - 6) / n)
    st = ParagraphStyle("dt", parent=cell, fontSize=font_size, leading=font_size * 1.3)
    stb = ParagraphStyle("dtb", parent=st, fontName="Sans-Bold", fontSize=9, alignment=TA_LEFT,
                         textColor=NAVY)
    data, extra = [], {}
    for r_i, row in enumerate([[xlab] + list(xs), [plab] + list(ps)]):
        out = []
        for c_i, c in enumerate(row):
            out.append(Paragraph(rich(str(c), font_size if c_i else 9), stb if c_i == 0 else st))
            ex = _ascent_extra(font_size)
            if ex > 0:
                extra[r_i] = max(extra.get(r_i, 0), ex)
        data.append(out)
    t = Table(data, colWidths=[first_w] + [col_w] * n, hAlign="CENTER")
    cmds = [("GRID", (0, 0), (-1, -1), 0.5, GRID), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("BACKGROUND", (0, 0), (0, -1), LIGHTBLUE),
            ("TOPPADDING", (0, 0), (-1, -1), 3.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
            ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5)]
    for r_i, ex in extra.items():
        cmds.append(("TOPPADDING", (0, r_i), (-1, r_i), 3.5 + ex))
        cmds.append(("BOTTOMPADDING", (0, r_i), (-1, r_i), 4.5 + min(ex, 2)))
    t.setStyle(TableStyle(cmds))
    items = [Spacer(1, 4), t]
    if caption_text:
        CNT.tab += 1
        if key:
            REFS[key] = CNT.tab
        items.append(Paragraph(rich(f"Table {CNT.tab}. {caption_text}", 8.5), caption))
    else:
        items.append(Spacer(1, 8))
    return KeepTogether(items)


def _ascent_extra(size):
    from lib import _ASC
    ex = _ASC[0] - size * 0.9
    return ex + 1.5 if ex > 0.5 else 0


def zcalc(lo, hi, mu, sd):
    return C(f"normalcdf({lo}, {hi}, {mu}, {sd})")


# ------------------------------------------------------------------ front
def front(m):
    title_st = ParagraphStyle("t", fontName="Sans-Bold", fontSize=24, leading=30, textColor=NAVY, alignment=TA_CENTER)
    pre_st = ParagraphStyle("pre", fontName="Sans", fontSize=12, leading=16, textColor=BLUE, alignment=TA_CENTER)
    sub_st = ParagraphStyle("sub", fontName="Sans", fontSize=11.5, leading=15, textColor=BLUE, alignment=TA_CENTER)
    s = [Spacer(1, 6), Paragraph("Statistics Handout 7", pre_st), Spacer(1, 6),
         Paragraph("Sampling Distributions", title_st), Spacer(1, 4),
         Paragraph("Parameters and statistics, sampling variability, sample proportions, sample means, "
                   "the central limit theorem, and differences between two groups", sub_st),
         Spacer(1, 8)]
    s.append(box("What you will learn", [
        "* The difference between a parameter (a number about a population) and a statistic (a number from a "
        "sample)",
        "* What a sampling distribution is, and how to build one by listing samples or by simulation",
        "* What it means for a statistic to be unbiased, and how the sample size controls variability",
        "* The shape, center and spread of the sampling distribution of a sample proportion $\\hat{p}$",
        "* The shape, center and spread of the sampling distribution of a sample mean $\\bar{x}$, including the "
        "central limit theorem",
        "* The sampling distributions of $\\hat{p}_1 - \\hat{p}_2$ and $\\bar{x}_1 - \\bar{x}_2$, and normal "
        "probability calculations with all of these"], "key"))
    s.append(box("How to use this handout", [
        "Read each part in order. After each new idea there is a <b>Worked Example</b> with every step shown, "
        "followed by a <b>Checkpoint</b> of practice problems that go from easy to hard. Try every problem before you "
        "look at the answers.",
        "This handout uses the normal distribution and the z-table from Handout 2, random sampling from Handout 4, "
        "and the mean and standard deviation of random variables (including the binomial) from Handout 6. Round "
        "decimals to four places unless the problem says otherwise. Calculator commands are shown like this: "
        f"{C('normalcdf(lower, upper, mean, SD)')}. At the end there is a <b>Mixed Practice</b> set with "
        "exam-style multiple-choice and free-response questions, a <b>Summary</b>, and full <b>Answers</b>."],
        "green"))
    head = Paragraph("Contents", ParagraphStyle("ch", fontName="Sans-Bold", fontSize=13, textColor=BLUE,
                                                spaceBefore=4, spaceAfter=6))
    s.append(head)
    toc = [("p1", "Part 1. Parameters and Statistics"),
           ("p2", "Part 2. Sampling Variability and Sampling Distributions"),
           ("p3", "Part 3. Bias and Variability of a Statistic"),
           ("p4", "Part 4. The Sampling Distribution of a Sample Proportion"),
           ("p5", "Part 5. Normal Calculations with a Sample Proportion"),
           ("p6", "Part 6. The Sampling Distribution of a Sample Mean"),
           ("p7", "Part 7. The Central Limit Theorem"),
           ("p8", "Part 8. The Difference of Two Sample Proportions"),
           ("p9", "Part 9. The Difference of Two Sample Means"),
           ("mx", "Mixed Practice"), ("sm", "Summary of Key Ideas"), ("an", "Answers with Steps")]
    for k, t in toc:
        s.append(TOCLine(t, m.get(k, 0)))
    s.append(PageBreak())
    return s


# ------------------------------------------------------------------ Part 1
def part1():
    s = part_head("p1", "Part 1. Parameters and Statistics")
    s += [sec("1.1 Populations and samples again"),
          P("In Handout 4 we learned that a <b>population</b> is the whole group we want to know about, and a "
            "<b>sample</b> is the part of the population we actually measure. We almost never can measure the whole "
            "population, so we use a sample to <b>estimate</b> facts about the population. This handout answers a "
            "key question: <b>how close is a sample result likely to be to the truth about the population?</b>"),
          box("Parameter and statistic", [
              "A <b>parameter</b> is a number that describes the <b>population</b>. In practice its value is usually "
              "unknown, but it is a fixed number.",
              "A <b>statistic</b> is a number that describes a <b>sample</b>. We can compute it from the sample "
              "data. Its value changes from sample to sample.",
              "Memory aid: <b>p</b>arameter goes with <b>p</b>opulation; <b>s</b>tatistic goes with <b>s</b>ample."],
              "key"),
          P("We use different symbols for parameters and statistics (Table [[t_sym]]). The statistic is used to "
            "estimate the parameter in the same row."),
          table([["", "Parameter (population)", "Statistic (sample)"],
                 ["Proportion", "$p$", "$\\hat{p}$ (\u201cp-hat\u201d)"],
                 ["Mean", "$\\mu$ (\u201cmu\u201d)", "$\\bar{x}$ (\u201cx-bar\u201d)"],
                 ["Standard deviation", "$\\sigma$ (\u201csigma\u201d)", "$s$"]],
                col_widths=[120, 150, 150], caption_text="Symbols for parameters and statistics.", key="t_sym"),
          P("Figure [[f_pop]] shows the idea. The population has one fixed value of each parameter. Each random "
            "sample gives its own values of the statistics, and these values are different from sample to sample."),
          figure(F("popsample"), "One population, many possible samples. Parameters are fixed; statistics vary.",
                 width=TEXT_W * 0.86, key="f_pop")]
    s += example("1.1", "Parameter or statistic?", [
        "For each number in bold, say whether it is a parameter or a statistic, and give its symbol.",
        "(a) A polling group asks a random sample of 1,000 adults in a country whether they exercise every week. "
        "Of these adults, <b>56%</b> say yes.",
        "(b) A school\u2019s records show that the mean GPA of all 1,850 of its students is <b>3.12</b>.",
        "(c) An inspector measures 40 bolts chosen at random from a day\u2019s production. Their mean length is "
        "<b>5.03 cm</b>."], [
        labeled("(a)", "The 56% comes from the 1,000 adults in the sample, so it is a <b>statistic</b>: "
                "$\\hat{p}$ = 0.56. The parameter $p$ (the proportion of <i>all</i> adults in the country who "
                "exercise every week) is unknown."),
        labeled("(b)", "The 3.12 describes all students in the school (the whole population), so it is a "
                "<b>parameter</b>: $\\mu$ = 3.12."),
        labeled("(c)", "The 5.03 cm describes the 40 bolts in the sample, so it is a <b>statistic</b>: "
                "$\\bar{x}$ = 5.03 cm. It estimates $\\mu$, the mean length of all the bolts made that day.")])
    s += checkpoint(1, [
        ("1.1", "For each number, say whether it is a parameter or a statistic, and give its symbol.",
         ["The mean household size of all households in a country, from a full census, is 2.53 people.",
          "In a random sample of 200 phone owners, 23% have a cracked screen.",
          "The standard deviation of the weights of 25 randomly chosen loaves of bread is 4.1 grams.",
          "School records show that 37% of all 412 seniors at a school plan to attend a four-year college."]),
        ("1.2", "A city wants to know the mean commute time of all of its workers. A random sample of 120 workers "
                "has a mean commute time of 27.4 minutes.",
         ["What is the population?", "Describe the parameter of interest in words and give its symbol.",
          "Give the statistic, its symbol and its value."]),
        ("1.3", "One random sample of 100 voters shows 54% support for a new park. A second random sample of 100 "
                "voters from the same city shows 49% support. Did the proportion of all voters who support the park "
                "change between the two samples? Explain using the words parameter and statistic."),
        ("1.4", "A report says: \u201cThe proportion of all 2,400 students at the school who own a bike is "
                "0.31.\u201d The number 0.31 came from asking 150 randomly chosen students. Explain what is wrong "
                "with the report, and rewrite the sentence correctly using the right symbol.")])
    return s


# ------------------------------------------------------------------ Part 2
def part2():
    s = part_head("p2", "Part 2. Sampling Variability and Sampling Distributions", need=120)
    s += [sec("2.1 Sampling variability"),
          P("Different random samples from the same population usually give different values of a statistic. In "
            "Figure [[f_pop]] the three samples gave $\\hat{p}$ = 0.42, 0.36 and 0.45. This is called "
            "<b>sampling variability</b>. It is not a mistake; it is what chance does. To know how much we can trust "
            "one sample, we need to know the pattern of this variability."),
          box("Sampling distribution", [
              "The <b>sampling distribution</b> of a statistic is the distribution of the values of the statistic "
              "in <b>all possible samples of the same size</b> from the same population.",
              "Like any distribution, we describe it by its <b>shape</b>, <b>center</b> and <b>spread</b>."], "key"),
          sec("2.2 Three different distributions"),
          P("Students often mix up three distributions. Figure [[f_three]] shows all three for the number of "
            "minutes of homework done by the 2,000 students of a school."),
          *bullets(["The <b>population distribution</b> (a) shows the values of the variable for <b>every "
                    "individual</b> in the population. It is fixed.",
                    "The <b>distribution of sample data</b> (b) shows the values of the variable for the individuals "
                    "in <b>one sample</b>. It looks roughly like the population, with some randomness.",
                    "The <b>sampling distribution</b> (c) shows the values of a <b>statistic</b> (here $\\bar{x}$) "
                    "from <b>many samples</b>. Each dot or bar is a whole sample. It is much less spread out than "
                    "the population, and its shape is much closer to normal."]),
          figure(F("three_dists"), "(a) The population is skewed right. (b) One sample of 20 students. (c) The "
                 "means of 500 random samples of 20 students pile up near the population mean.",
                 width=TEXT_W, key="f_three"),
          sec("2.3 Building a sampling distribution"),
          P("There are two ways to build a sampling distribution:"),
          *bullets(["<b>List every possible sample.</b> This works only for a very small population (Example 2.1).",
                    "<b>Simulate.</b> Use a computer or random digits to take many random samples, compute the "
                    "statistic for each, and graph the results (Example 2.2). With many samples, the simulated "
                    "distribution is close to the true sampling distribution."])]
    s += example("2.1", "Every possible sample from a tiny population", [
        "Five friends read these numbers of books last summer: Ana 2, Ben 4, Cal 6, Dee 8, Eli 10. Choose a random "
        "sample of 2 friends (without replacement) and find the sample mean $\\bar{x}$. (a) Find the population mean "
        "$\\mu$. (b) List all possible samples and their values of $\\bar{x}$. (c) Find the mean of the sampling "
        "distribution of $\\bar{x}$. (d) Find the probability that $\\bar{x}$ is within 1 book of $\\mu$."], [
        labeled("(a)", f"$\\mu$ = {fr('2 + 4 + 6 + 8 + 10', 5)} = {fr(30, 5)} = <b>6 books</b>."),
        labeled("(b)", "There are 10 possible samples of 2 friends. Each one is equally likely, so each has "
                "probability 0.1."),
        table([["Sample", "A, B", "A, C", "A, D", "A, E", "B, C", "B, D", "B, E", "C, D", "C, E", "D, E"],
               ["Values", "2, 4", "2, 6", "2, 8", "2, 10", "4, 6", "4, 8", "4, 10", "6, 8", "6, 10", "8, 10"],
               ["$\\bar{x}$", "3", "4", "5", "6", "5", "6", "7", "7", "8", "9"]],
              col_widths=[46] + [39] * 10, caption_text="All 10 samples of size 2 and their sample means.",
              font_size=9, key="t_books"),
        side([labeled("(c)", "Figure [[f_books]] shows the sampling distribution. Its mean is"),
              P(f"{fr('3 + 4 + 5 + 6 + 5 + 6 + 7 + 7 + 8 + 9', 10)} = {fr(60, 10)} = <b>6</b>.", step),
              P("This is exactly $\\mu$ = 6. The sample means are spread from 3 to 9, but on average they hit the "
                "population mean.", step),
              labeled("(d)", "Within 1 of 6 means $\\bar{x}$ = 5, 6 or 7. That is 6 of the 10 samples, so the "
                      "probability is <b>0.6</b>.")],
             [figure(F("books_dot"), "Sampling distribution of $\\bar{x}$ ($n$ = 2).", width=TEXT_W * 0.42,
                     key="f_books")], TEXT_W * 0.56)], max_blank=330)
    s += example("2.2", "Using a simulation to judge a claim", [
        "A candy company says that 30% of its candies are orange. A student buys a bag of 50 candies and finds 22 "
        "orange ones, so $\\hat{p}$ = 22/50 = 0.44. Is this surprising if the company is right? To find out, a "
        "computer took <b>200 random samples</b> of 50 candies from a population with $p$ = 0.30 and recorded "
        "$\\hat{p}$ for each one (Figure [[f_sim22]])."], [
        side([labeled("Shape, center, spread.", "The simulated distribution is roughly symmetric and mound-shaped, centered "
                "near 0.30, with most values between about 0.20 and 0.40."),
        labeled("Answer.", "Only 5 of the 200 simulated samples (the orange dots) had $\\hat{p}$ \u2265 0.44, so "
                "the estimated probability is 5/200 = <b>0.025</b>. A result like the student\u2019s would happen in "
                "only about 2.5% of bags if the company were right. This is fairly surprising, so the bag gives some "
                "evidence that more than 30% of the candies are orange. (It is still possible that the student just "
                "got an unusual bag.)")],
             [figure(F("sim22"), "Simulated sampling distribution of $\\hat{p}$ for 200 samples of size 50 when "
                     "$p$ = 0.30. Each dot is one sample.", width=TEXT_W * 0.52, key="f_sim22")], TEXT_W * 0.46)],
        max_blank=330)
    s += checkpoint(2, [
        ("2.1", "A school has 1,500 students. Which distribution is each of these: the population distribution, the "
                "distribution of sample data, or a (simulated) sampling distribution?",
         ["A histogram of the heights of all 1,500 students.",
          "A dotplot of the heights of 30 students in one random sample.",
          "A histogram of the mean heights $\\bar{x}$ of 500 different random samples of 30 students."]),
        ("2.2", "Four cards are numbered 1, 3, 5 and 7. Choose 2 cards at random without replacement and let "
                "$\\bar{x}$ = the mean of the 2 numbers.",
         ["Find the population mean $\\mu$.", "List all 6 possible samples and the value of $\\bar{x}$ for each.",
          "Make a dotplot of the sampling distribution of $\\bar{x}$ and find its mean. Compare it with $\\mu$.",
          "Find $P(\\bar{x} = \\mu)$."]),
        ("2.3", "Toss a fair coin 40 times and record the sample proportion of heads $\\hat{p}$. A computer did this "
                "100 times. The table gives how many of the 100 simulated samples had each range of values.",
         ["Describe the shape and center of the simulated distribution.",
          "Estimate $P(\\hat{p} \\leq 0.35)$.",
          "A student tosses a coin 40 times and gets 14 heads. Based on the simulation, is this a surprising "
          "result for a fair coin? Explain."], (),
         [table([["$\\hat{p}$", "0.30 or less", "0.325 to 0.35", "0.375 to 0.45", "0.475 to 0.525",
                  "0.55 to 0.625", "0.65 to 0.70", "0.725 or more"],
                 ["Count", "1", "6", "26", "37", "24", "5", "1"]],
                col_widths=[46] + [58] * 7, font_size=9, caption_text="Results of 100 simulated samples of 40 coin "
                "tosses.", key="t_coin")]),
        ("2.4", "In a large school, 60% of students have a part-time job. Describe how to use a random number "
                "generator to simulate one random sample of 25 students and find $\\hat{p}$ for that sample. Then "
                "explain how you would use many such simulated samples to estimate $P(\\hat{p} \\leq 0.48)$.")])
    return s


# ------------------------------------------------------------------ Part 3
def part3():
    s = part_head("p3", "Part 3. Bias and Variability of a Statistic")
    s += [sec("3.1 Unbiased statistics"),
          P("We use a statistic to <b>estimate</b> a parameter. A good statistic should be correct <b>on "
            "average</b>, and it should not vary too much from sample to sample."),
          box("Unbiased estimator", [
              "A statistic is an <b>unbiased estimator</b> of a parameter if the <b>mean of its sampling "
              "distribution equals the true value</b> of the parameter.",
              "If the mean of the sampling distribution is too high or too low, the statistic is <b>biased</b>. "
              "A biased statistic tends to overestimate or underestimate the parameter in repeated sampling."], "key"),
          P("In Example 2.1 the mean of all the sample means was exactly $\\mu$ = 6. This is always true: the "
            "sample mean $\\bar{x}$ is an unbiased estimator of $\\mu$, and the sample proportion $\\hat{p}$ is an "
            "unbiased estimator of $p$. Unbiased does <b>not</b> mean that one sample gives the exact answer. It "
            "means there is no tendency to miss in one direction."),
          sec("3.2 Variability"),
          P("The <b>variability</b> of a statistic is the spread of its sampling distribution. Low variability means "
            "the values from different samples are close together. Figure [[f_bull]] shows the four combinations "
            "as shots at a target: the center of the target is the parameter and each dot is a statistic from one "
            "sample."),
          figure(F("bullseye"), "Bias is about where the shots land on average; variability is about how scattered "
                 "they are. We want low bias and low variability.", width=TEXT_W * 0.72, key="f_bull"),
          box("Sample size and variability", [
              "* <b>Larger random samples give statistics with less variability.</b> To cut the spread of the "
              "sampling distribution in half, take a sample <b>4 times as large</b> (we will see why in Parts 4 and "
              "6).",
              "* The spread depends on the <b>sample size</b>, not on the size of the population, as long as the "
              "population is at least 10 times as large as the sample. A random sample of 1,000 people tells us "
              "about as much about a city as about a whole country.",
              "* A larger sample does <b>not</b> fix bias. If the sampling method is bad (for example, a voluntary "
              "response survey), a bigger sample just gives a more consistent wrong answer."], "green")]
    s += example("3.1", "A biased statistic", [
        "Use the five friends from Example 2.1 (2, 4, 6, 8 and 10 books). The population range is 10 \u2212 2 = 8. "
        "For a random sample of 2 friends, let the statistic be the <b>sample range</b> (largest value minus "
        "smallest value). Is the sample range an unbiased estimator of the population range?"], [
        side([P("Use the 10 samples in Table [[t_books]]. The sample ranges are", step),
              P("A,B: 2&nbsp;&nbsp; A,C: 4&nbsp;&nbsp; A,D: 6&nbsp;&nbsp; A,E: 8&nbsp;&nbsp; B,C: 2<br/>"
                "B,D: 4&nbsp;&nbsp; B,E: 6&nbsp;&nbsp; C,D: 2&nbsp;&nbsp; C,E: 4&nbsp;&nbsp; D,E: 2", step),
              P("So the range is 2 with probability 0.4, 4 with probability 0.3, 6 with probability 0.2 and 8 with "
                "probability 0.1 (Figure [[f_ranges]]). The mean of the sampling distribution is", step),
              P("2(0.4) + 4(0.3) + 6(0.2) + 8(0.1) = 0.8 + 1.2 + 1.2 + 0.8 = <b>4</b>.", step)],
             [figure(F("ranges"), "Sampling distribution of the sample range.", width=TEXT_W * 0.42,
                     key="f_ranges")], TEXT_W * 0.56),
        P("The mean 4 is far below the population range 8, so the sample range is a <b>biased</b> estimator. It "
          "<b>underestimates</b> the population range, because a sample can never be more spread out than the "
          "population it came from.", step)], max_blank=300)
    s += example("3.2", "What a larger sample does", [
        "In a large town, 40% of adults have a library card. A computer took 200 random samples of $n$ = 25 adults "
        "and 200 random samples of $n$ = 100 adults, and found $\\hat{p}$ for each (Figure [[f_sim32]]). Compare the "
        "two simulated sampling distributions."], [
        side([labeled("Center.", "Both are centered close to $p$ = 0.40 (the simulated means were 0.3986 and 0.3975). "
                "Both statistics are unbiased."),
        labeled("Spread.", "The values for $n$ = 25 range from 0.16 to 0.68, with a standard deviation of about "
                "0.099. The values for $n$ = 100 range only from 0.27 to 0.52, with a standard deviation of about "
                "0.050. The sample that is <b>4 times as large</b> has about <b>half</b> the spread."),
        labeled("Shape.", "Both are roughly symmetric and mound-shaped; the $n$ = 100 distribution is smoother and "
                "closer to normal.")],
             [figure(F("sim32"), "Simulated sampling distributions of $\\hat{p}$ for $n$ = 25 and $n$ = 100 "
                     "($p$ = 0.40).", width=TEXT_W * 0.5, key="f_sim32")], TEXT_W * 0.48)], max_blank=320)
    s += checkpoint(3, [
        ("3.1", "A help line answered 1,500 calls last month. The call lengths are strongly skewed right with mean "
                "$\\mu$ = 9 minutes. Dev can estimate $\\mu$ from a random sample of 10 calls with the sample mean, "
                "or with a shortcut: add the shortest and longest calls and divide by 2. Figure [[f_est]] shows both "
                "estimates for 1,000 random samples of 10 calls.",
         ["Is the shortcut a biased estimator of $\\mu$? If so, is it usually too high or too low? Use the figure.",
          "Dev says, \u201cThe sample mean is unbiased, so my sample mean will be 9.\u201d Explain his mistake.",
          "How does the skewed shape of the call lengths explain your answer to part (a)?"], (),
         [figure(F("estimators"), "Two ways to estimate the mean call length, 1,000 samples each.",
                 width=TEXT_W * 0.78, key="f_est")]),
        ("3.2", "True or false? Explain each answer.",
         ["Taking a larger random sample makes a statistic less variable.",
          "Taking a larger sample fixes the bias of a voluntary response survey.",
          "A random sample of 1,000 adults from a state of 5 million adults gives about the same variability in "
          "$\\hat{p}$ as a random sample of 1,000 adults from a city of 200,000 adults."]),
        ("3.3", "For random samples of size 50, the standard deviation of the sampling distribution of $\\hat{p}$ is "
                "about 0.07.",
         ["About what is the standard deviation for samples of size 200?",
          "About how large a sample is needed to make the standard deviation about 0.0175?"]),
        ("3.4", "A TV show asks viewers to vote online, and 5,000 viewers vote. A polling group asks a random sample "
                "of 500 adults the same question. Compare the two results in terms of bias and variability. Which "
                "result is more trustworthy?"),
        ("3.5", "Use the four cards from Problem 2.2 (numbered 1, 3, 5 and 7) and random samples of 2 cards. Let the "
                "statistic be the <b>sample maximum</b> (the larger of the 2 numbers).",
         ["Find the sampling distribution of the sample maximum.",
          "Find its mean. Is the sample maximum an unbiased estimator of the population maximum, 7? Explain."])])
    return s
