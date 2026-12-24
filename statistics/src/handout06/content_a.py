"""Front matter and Parts 1-4 of Statistics Handout 6 (Random Variables)."""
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


# ------------------------------------------------------------------ front
def front(m):
    title_st = ParagraphStyle("t", fontName="Sans-Bold", fontSize=24, leading=30, textColor=NAVY, alignment=TA_CENTER)
    pre_st = ParagraphStyle("pre", fontName="Sans", fontSize=12, leading=16, textColor=BLUE, alignment=TA_CENTER)
    sub_st = ParagraphStyle("sub", fontName="Sans", fontSize=11.5, leading=15, textColor=BLUE, alignment=TA_CENTER)
    s = [Spacer(1, 6), Paragraph("Statistics Handout 6", pre_st), Spacer(1, 6),
         Paragraph("Random Variables", title_st), Spacer(1, 4),
         Paragraph("Probability distributions, means and standard deviations, combining random variables, "
                   "and the binomial and geometric distributions", sub_st),
         Spacer(1, 8)]
    s.append(box("What you will learn", [
        "* What a random variable is, and the difference between discrete and continuous random variables",
        "* How to describe a discrete random variable with a probability distribution and a probability histogram",
        "* How to find and interpret the mean (expected value) and standard deviation of a random variable",
        "* What happens to the mean and standard deviation when we change units ($a + bX$) or add and subtract "
        "random variables",
        "* The binomial setting, binomial probabilities (formula and calculator), and the mean and standard "
        "deviation of a binomial random variable",
        "* The geometric setting, with its probabilities, mean and standard deviation"], "key"))
    s.append(box("How to use this handout", [
        "Read each part in order. After each new idea there is a <b>Worked Example</b> with every step shown, "
        "followed by a <b>Checkpoint</b> of practice problems that go from easy to hard. Try every problem before you "
        "look at the answers.",
        "This handout uses ideas from Handout 2 (the normal distribution and the z-table) and Handout 5 "
        "(probability rules). Round decimals to four places unless the problem says otherwise. Calculator commands "
        f"are shown like this: {C('binompdf(n, p, k)')}. At the end there is a <b>Mixed Practice</b> set with "
        "exam-style multiple-choice and free-response questions, a <b>Summary</b>, and full <b>Answers</b>."],
        "green"))
    head = Paragraph("Contents", ParagraphStyle("ch", fontName="Sans-Bold", fontSize=13, textColor=BLUE,
                                                spaceBefore=4, spaceAfter=6))
    s.append(head)
    toc = [("p1", "Part 1. Random Variables and Probability Distributions"),
           ("p2", "Part 2. The Mean (Expected Value) of a Random Variable"),
           ("p3", "Part 3. The Standard Deviation of a Random Variable"),
           ("p4", "Part 4. Continuous Random Variables"),
           ("p5", "Part 5. Transforming a Random Variable"),
           ("p6", "Part 6. Combining Random Variables"),
           ("p7", "Part 7. The Binomial Setting and the Binomial Formula"),
           ("p8", "Part 8. Binomial Probabilities with a Calculator"),
           ("p9", "Part 9. Mean and Standard Deviation of a Binomial Distribution"),
           ("p10", "Part 10. The Geometric Distribution"),
           ("mx", "Mixed Practice"), ("sm", "Summary of Key Ideas"), ("an", "Answers with Steps")]
    for k, t in toc:
        s.append(TOCLine(t, m.get(k, 0)))
    s.append(PageBreak())
    return s


# ------------------------------------------------------------------ Part 1
def part1():
    s = part_head("p1", "Part 1. Random Variables and Probability Distributions")
    s += [sec("1.1 What is a random variable?"),
          P("In Handout 5 we found probabilities of events such as \u201cat least one head.\u201d Often the outcome "
            "of a chance process is a <b>number</b>: the number of heads in 3 tosses, the number of cars in a "
            "household, or the height of a person chosen at random."),
          box("Random variable", [
              "A <b>random variable</b> takes numerical values that describe the outcomes of a chance process.",
              "We name random variables with capital letters such as $X$ and $Y$. A small letter such as $x$ "
              "stands for one particular value. So $P(X = 2)$ means \u201cthe probability that the random variable "
              "$X$ takes the value 2.\u201d"], "key"),
          P("There are two kinds of random variables:"),
          *bullets(["A <b>discrete</b> random variable takes a fixed set of separate values that we can list, such "
                    "as 0, 1, 2, 3. Counts are discrete: the number of heads, the number of children, the number of "
                    "correct answers.",
                    "A <b>continuous</b> random variable can take any value in an interval of numbers. Measurements "
                    "are continuous: a height, a weight, a time. We study these in Part 4."]),
          sec("1.2 Probability distributions"),
          box("Probability distribution", [
              "The <b>probability distribution</b> of a discrete random variable $X$ lists the possible values of $X$ "
              "and the probability of each value. It is usually written as a table.",
              "Every probability distribution follows two rules:",
              "* Every probability $p_i$ is a number from 0 to 1.",
              "* The probabilities add to 1: $p_1 + p_2 + \\cdots + p_k = 1$."], "key"),
          P("To find the probability of an event, <b>add the probabilities</b> of the values that make up the event. "
            "We can picture a distribution with a <b>probability histogram</b>: one bar for each value, with the "
            "height of the bar equal to its probability.")]
    s += [sec("1.3 Careful with \u201cless than\u201d and \u201cat most\u201d"),
          P("For a discrete random variable, $P(X \\geq 2)$ and $P(X > 2)$ are usually <b>different</b>, because "
            "$P(X = 2)$ is included in the first one but not in the second. Read the words carefully:"),
          table([["Words", "Symbols", "Words", "Symbols"],
                 ["at least 2", "$X \\geq 2$", "at most 2", "$X \\leq 2$"],
                 ["more than 2", "$X > 2$", "fewer than 2 (less than 2)", "$X < 2$"]],
                col_widths=[110, 80, 150, 80], caption_text=None)]
    s += example("1.1", "Tossing three coins", [
        "Toss a fair coin 3 times. Let $X$ = the number of heads. (a) Find the probability distribution of $X$. "
        "(b) Draw a probability histogram. (c) Find $P(X \\geq 2)$."], [
        side([labeled("(a)", "The tree shows the 8 equally likely outcomes. Each has probability "
                      f"{fr(1, 8)}. Count the heads in each outcome:"),
              P("$X = 0$: TTT (1 outcome)<br/>$X = 1$: HTT, THT, TTH (3 outcomes)<br/>"
                "$X = 2$: HHT, HTH, THH (3 outcomes)<br/>$X = 3$: HHH (1 outcome)", step)],
             [figure(F("tree_coins"), "Outcomes of 3 tosses. The orange paths have X = 2.", width=TEXT_W * 0.5,
                     key="f_tree")], TEXT_W * 0.48),
        dtable([0, 1, 2, 3], [fr(1, 8), fr(3, 8), fr(3, 8), fr(1, 8)], xlab="Number of heads $x$",
               caption_text="Probability distribution of the number of heads in 3 tosses.", key="t_coins"),
        P(f"Check: {fr(1, 8)} + {fr(3, 8)} + {fr(3, 8)} + {fr(1, 8)} = {fr(8, 8)} = 1.", step),
        side([labeled("(b)", "See Figure [[f_coins3]]. The bars are centered on the values 0, 1, 2 and 3. The "
                      "distribution is symmetric."),
              labeled("(c)", f"$P(X \\geq 2) = P(X = 2) + P(X = 3)$ = {fr(3, 8)} + {fr(1, 8)} = {fr(4, 8)} = "
                      "<b>0.5</b>.")],
             [figure(F("coins3"), "Probability histogram of X.", width=TEXT_W * 0.42, key="f_coins3")],
             TEXT_W * 0.56)], max_blank=320)
    s += example("1.2", "A distribution with a missing value", [
        "Choose a household in a town at random. Let $X$ = the number of cars the household owns. Here is part of "
        "its probability distribution:",
        dtable([0, 1, 2, 3, 4], ["0.08", "0.32", "0.38", "0.15", "?"], xlab="Number of cars $x$"),
        "(a) Find $P(X = 4)$. (b) Find $P(X \\geq 2)$ and $P(X > 2)$. (c) Find $P(1 \\leq X \\leq 3)$."], [
        side([labeled("(a)", "The probabilities must add to 1: 0.08 + 0.32 + 0.38 + 0.15 = 0.93, so "
                      "$P(X = 4)$ = 1 \u2212 0.93 = <b>0.07</b>."),
              labeled("(b)", "$P(X \\geq 2)$ = 0.38 + 0.15 + 0.07 = <b>0.60</b> (the orange bars). "
                      "$P(X > 2)$ = 0.15 + 0.07 = <b>0.22</b>. The two answers differ by $P(X = 2)$ = 0.38."),
              labeled("(c)", "$P(1 \\leq X \\leq 3)$ = 0.32 + 0.38 + 0.15 = <b>0.85</b>.")],
             [figure(F("cars"), "Number of cars. Orange bars: X \u2265 2.", width=TEXT_W * 0.42, key="f_cars")],
             TEXT_W * 0.56)], max_blank=300)
    s += checkpoint(1, [
        ("1.1", "Is each random variable discrete or continuous?",
         ["The number of text messages a student sends in one day.",
          "The time it takes a student to run one mile.",
          "The number of defective bulbs in a box of 12.",
          "The amount of rain that falls in a city in one year."]),
        ("1.2", "Is each table a valid probability distribution? If not, say why.", (), (),
         [dtable([0, 1, 2, 3], ["0.2", "0.3", "0.4", "0.2"], xlab="(a)&nbsp;&nbsp;Value $x$", first_w=110),
          dtable([0, 1, 2, 3], ["0.25", "0.25", "0.25", "0.25"], xlab="(b)&nbsp;&nbsp;Value $x$", first_w=110),
          dtable([0, 1, 2, 3], ["0.5", "\u22120.1", "0.4", "0.2"], xlab="(c)&nbsp;&nbsp;Value $x$", first_w=110)]),
        ("1.3", "In a large course, the grade of a randomly chosen student is recorded as grade points "
                "$Y$ (A = 4, B = 3, C = 2, D = 1, F = 0).",
         ["Find $P(Y = 0)$.", "Find $P(Y \\geq 3)$.", "Find $P(Y < 2)$ and $P(Y \\leq 2)$. Why are they different?"],
         (), [dtable([4, 3, 2, 1, 0], ["0.20", "0.35", "0.30", "0.10", "?"], xlab="Grade points $y$",
                     plab="Probability $P(Y = y)$", key="t_grades",
                     caption_text="Grade points of a randomly chosen student.")]),
        ("1.4", "Roll two fair four-sided dice (each shows 1, 2, 3 or 4) and let $X$ = the sum of the two dice.",
         ["List the 16 equally likely outcomes and make a table of the probability distribution of $X$.",
          "Find $P(X \\geq 6)$.", "Find the probability that the sum is an even number."]),
        ("1.5", "A bag has 3 red and 2 blue marbles. Draw 2 marbles without replacement. Let $X$ = the number of "
                "red marbles drawn.",
         ["Use a tree diagram to find the probability distribution of $X$.",
          "Check that your probabilities add to 1.",
          "Find the probability of drawing at least one red marble."])])
    return s


# ------------------------------------------------------------------ Part 2
def part2():
    s = part_head("p2", "Part 2. The Mean (Expected Value) of a Random Variable")
    s += [sec("2.1 The mean of a discrete random variable"),
          P("In Handout 1 we found the mean of a set of data. A random variable also has a mean. It is the "
            "average value of $X$ we would get <b>in the long run</b>, if we repeated the chance process many, many "
            "times. Each value is weighted by how often it happens, that is, by its probability."),
          box("Mean (expected value) of a discrete random variable", [
              "If $X$ has values $x_1, x_2, \\ldots, x_k$ with probabilities $p_1, p_2, \\ldots, p_k$, the "
              "<b>mean</b> of $X$ is",
              disp("\\mu_X = x_1 p_1 + x_2 p_2 + \\cdots + x_k p_k = \\sum x_i \\, p_i", size=12),
              "The mean is also called the <b>expected value</b> of $X$ and written $E(X)$. Multiply each value by "
              "its probability, then add the products."], "key"),
          P("In the probability histogram, the mean is the <b>balance point</b>: if the bars were blocks on a "
            "seesaw, the seesaw would balance at $\\mu_X$ (Figure [[f_bal]])."),
          *bullets(["The mean does <b>not</b> have to be a possible value of $X$. A household cannot own 1.81 cars, "
                    "but the mean number of cars can be 1.81.",
                    "By the law of large numbers (Handout 5), the average of many observed values of $X$ gets "
                    "closer and closer to $\\mu_X$."])]
    s += example("2.1", "Mean number of cars", [
        "Find and interpret the mean of $X$ = the number of cars in a randomly chosen household (Example 1.2)."], [
        P("Multiply each value by its probability and add:", step),
        disp("\\mu_X = 0(0.08) + 1(0.32) + 2(0.38) + 3(0.15) + 4(0.07)", size=11.5),
        disp("= 0 + 0.32 + 0.76 + 0.45 + 0.28 = 1.81", size=11.5),
        P("<b>Interpretation:</b> if we chose many, many households at random from this town, they would own an "
          "average of about <b>1.81 cars</b> per household.", step),
        figure(F("cars_mean"), "The mean 1.81 is the balance point of the probability histogram.",
               width=TEXT_W * 0.6, key="f_bal")], max_blank=300)
    s += example("2.2", "Is the game fair?", [
        "To play a game you pay \\$2 and roll a fair die. If you roll a 6 you get \\$10; otherwise you get "
        "nothing. Let $W$ = your <b>net</b> winnings (what you get minus what you paid). (a) Find the probability "
        "distribution of $W$. (b) Find the expected value of $W$ and explain what it means."], [
        labeled("(a)", "Roll a 6: you get \\$10 but paid \\$2, so $W$ = \\$8, with probability "
                f"{fr(1, 6)}. Otherwise $W$ = \u2212\\$2, with probability {fr(5, 6)}."),
        dtable(["\u22122", "8"], [fr(5, 6), fr(1, 6)], xlab="Net winnings $w$ (dollars)", plab="Probability "
               "$P(W = w)$", col_w=60),
        labeled("(b)", f"$\\mu_W$ = (\u22122){fr(5, 6)} + 8{fr(1, 6)} = {fr('-10', 6)} + {fr(8, 6)} = "
                f"{fr('-2', 6)} \u2248 <b>\u2212\\$0.33</b>."),
        P("<b>Interpretation:</b> if you played this game many, many times, you would lose an average of about "
          "33 cents per game. A game is called <b>fair</b> when the expected net winnings are 0. This game is not "
          "fair; it favors the person running it.", step)])
    s += checkpoint(2, [
        ("2.1", "Find the mean number of heads in 3 tosses of a fair coin (Table [[t_coins]]). Is the mean a "
                "possible value of $X$? Explain why this is not a problem."),
        ("2.2", "Find and interpret the mean of the grade points $Y$ in Table [[t_grades]] (use your answer to "
                "1.3(a))."),
        ("2.3", "Find the mean number of red marbles $X$ in Problem 1.5."),
        ("2.4", "An insurance company sells a one-year policy for \\$250. If the customer dies during the year, the "
                "company pays \\$50,000. The probability that a customer of this age dies during the year is 0.002. "
                "Let $X$ = the company\u2019s profit on one policy.",
         ["Make a table of the probability distribution of $X$.", "Find the expected profit $\\mu_X$.",
          "Interpret your answer to (b)."]),
        ("2.5", "A school sells 1,000 raffle tickets for \\$5 each. One ticket wins \\$1,000, two tickets win "
                "\\$500 each, and five tickets win \\$100 each. You buy one ticket. Let $W$ = your net winnings.",
         ["Make a table of the probability distribution of $W$. (Remember to subtract the \\$5 you paid.)",
          "Find the expected value of $W$.", "What should a ticket cost for the raffle to be a fair game?"])])
    return s


# ------------------------------------------------------------------ Part 3
def part3():
    s = part_head("p3", "Part 3. The Standard Deviation of a Random Variable")
    s += [sec("3.1 Measuring variability"),
          side([P("The two distributions in Figure [[f_spread]] have the same mean, 3. But the values in "
                  "Distribution B are much more spread out. As with data (Handout 1), we measure spread with the "
                  "<b>standard deviation</b>.")],
               [figure(F("spread2"), "Same mean, different spread.", width=TEXT_W * 0.6, key="f_spread")],
               TEXT_W * 0.38),
          box("Variance and standard deviation of a discrete random variable", [
              "The <b>variance</b> of $X$ is the average squared distance of the values from the mean:",
              disp("\\sigma_X^2 = (x_1 - \\mu_X)^2 p_1 + (x_2 - \\mu_X)^2 p_2 + \\cdots + (x_k - \\mu_X)^2 p_k "
                   "= \\sum (x_i - \\mu_X)^2 \\, p_i", size=11),
              "The <b>standard deviation</b> is the square root of the variance: $\\sigma_X = \\sqrt{\\sigma_X^2}$.",
              "<b>Interpretation:</b> $\\sigma_X$ is about how far the values of $X$ typically are from the mean "
              "$\\mu_X$ over many, many repetitions.",
              f"<b>Calculator</b> (TI-83/84): values in L1, probabilities in L2, then {C('1-Var Stats L1, L2')}. "
              "Use \u03c3x (not Sx) for $\\sigma_X$."], "key")]
    s += example("3.1", "Standard deviation of the number of cars", [
        "Find and interpret the standard deviation of $X$ = the number of cars in a household. "
        "Recall $\\mu_X$ = 1.81."], [
        P("Make a table. For each value, find the distance from the mean, square it, then multiply by the "
          "probability:", step),
        table([[wh("x_i"), wh("p_i"), wh("x_i - \\mu_X"), wh("(x_i - \\mu_X)^2"), wh("(x_i - \\mu_X)^2 p_i")],
               ["0", "0.08", "\u22121.81", "3.2761", "0.262088"],
               ["1", "0.32", "\u22120.81", "0.6561", "0.209952"],
               ["2", "0.38", "0.19", "0.0361", "0.013718"],
               ["3", "0.15", "1.19", "1.4161", "0.212415"],
               ["4", "0.07", "2.19", "4.7961", "0.335727"],
               ["", "", "", "<b>Sum</b>", "<b>1.0339</b>"]],
              col_widths=[50, 50, 80, 95, 110], caption_text="Working for the variance of X.", key="t_var", font_size=9),
        P("So $\\sigma_X^2$ = 1.0339 and $\\sigma_X = \\sqrt{1.0339}$ \u2248 <b>1.017 cars</b>. A calculator "
          "gives \u03c3x = 1.0168.", step),
        P("<b>Interpretation:</b> the number of cars in a randomly chosen household typically differs from the "
          "mean of 1.81 cars by about 1.02 cars.", step)], max_blank=300)
    s += checkpoint(3, [
        ("3.1", "Find the variance and standard deviation of the number of heads in 3 tosses of a fair coin "
                "(Table [[t_coins]]). Recall $\\mu_X$ = 1.5."),
        ("3.2", "Two random variables have these distributions. Without calculating, which one has the larger "
                "standard deviation? Then check by calculating both.", (), (),
         [dtable([4, 5, 6], ["0.25", "0.5", "0.25"], xlab="$A$: value", plab="Probability", first_w=90, col_w=50),
          dtable([1, 5, 9], ["0.25", "0.5", "0.25"], xlab="$B$: value", plab="Probability", first_w=90, col_w=50)]),
        ("3.3", "Find the standard deviation of the number of red marbles $X$ in Problem 1.5 (mean 1.2)."),
        ("3.4", "Find and interpret the standard deviation of the grade points $Y$ in Table [[t_grades]]. Use the "
                "mean from Problem 2.2."),
        ("3.5", "Find the standard deviation of the insurance company\u2019s profit $X$ in Problem 2.4. Explain why "
                "the company is not worried that this standard deviation is so large. (Hint: the company sells "
                "thousands of policies.)")])
    return s


# ------------------------------------------------------------------ Part 4
def part4():
    s = part_head("p4", "Part 4. Continuous Random Variables")
    s += [sec("4.1 Probability as area"),
          P("A continuous random variable can take any value in an interval, so we cannot list its values in a "
            "table. Instead, we describe it with a <b>density curve</b> (Handout 2)."),
          box("Continuous random variable", [
              "The probability distribution of a continuous random variable $X$ is described by a density curve. "
              "The curve is never below the horizontal axis, and the <b>total area under it is 1</b>.",
              "The probability that $X$ is in an interval is the <b>area under the curve</b> above that interval.",
              "Every single value has probability 0: $P(X = a) = 0$. So for a continuous random variable, "
              "$P(X \\leq a) = P(X < a)$. (This is <b>not</b> true for discrete random variables.)"], "key"),
          P("The normal distributions of Handout 2 are the most important continuous distributions. A "
            "<b>uniform</b> distribution, with a flat density curve, is the simplest one.")]
    s += example("4.1", "A uniform random number", [
        "A computer program gives a random number $X$ between 0 and 5, with every part of the interval equally "
        "likely. The density curve is a flat line. (a) How high is the line? (b) Find $P(X \\leq 2)$. "
        "(c) Find $P(1.5 < X < 4)$. (d) Find $P(X = 3)$."], [
        side([labeled("(a)", f"The area must be 1. The base is 5, so height = {fr(1, 5)} = <b>0.2</b>."),
              labeled("(b)", "Rectangle from 0 to 2: area = 2 \u00d7 0.2 = <b>0.4</b>."),
              labeled("(c)", "Base 4 \u2212 1.5 = 2.5, so the area is 2.5 \u00d7 0.2 = <b>0.5</b> (Figure "
                      "[[f_unif]])."),
              labeled("(d)", "A single value has no width, so the area is <b>0</b>.")],
             [figure(F("uniform"), "Density curve of X. Shaded: 1.5 < X < 4.", width=TEXT_W * 0.45,
                     key="f_unif")], TEXT_W * 0.53)], max_blank=300)
    s += example("4.2", "A normal random variable", [
        "The heights of young women are approximately normal with mean 64.5 inches and standard deviation "
        "2.5 inches. Choose a young woman at random and let $X$ = her height. Find $P(X > 68)$."], [
        side([P("Standardize, as in Handout 2:", step),
              disp(f"z = \\dfrac{{68 - 64.5}}{{2.5}} = 1.40", size=11.5),
              P("<b>Table:</b> the area to the left of 1.40 is 0.9192, so $P(X > 68)$ = 1 \u2212 0.9192 = "
                f"<b>0.0808</b>.<br/><b>Calculator:</b> {C('normalcdf(68, 1E99, 64.5, 2.5)')} = 0.0808.", step),
              P("About 8% of young women are taller than 68 inches.", step)],
             [figure(F("normal42"), "Heights of young women.", width=TEXT_W * 0.45, key="f_n42")],
             TEXT_W * 0.53)])
    s += checkpoint(4, [
        ("4.1", "A random number generator gives a number $X$ between 0 and 1, all equally likely (uniform). Find:",
         ["$P(X \\leq 0.3)$", "$P(0.2 < X < 0.7)$", "$P(X \\geq 0.85)$", "$P(X = 0.5)$"]),
        ("4.2", "A bus comes every 20 minutes. If you arrive at a random time, your wait $X$ (in minutes) is uniform "
                "from 0 to 20.",
         ["What is the height of the density curve?", "Find $P(X < 5)$.", "Find $P(X > 15)$.",
          "Find $P(2 \\leq X \\leq 10)$."]),
        ("4.3", "The weights of eggs from a farm are approximately normal with mean 60 grams and standard deviation "
                "4 grams. Let $X$ = the weight of a randomly chosen egg.",
         ["Find $P(X > 65)$.", "Find $P(55 < X < 65)$.",
          "Explain why $P(X \\geq 65)$ has the same value as $P(X > 65)$."]),
        ("4.4", "A random variable $X$ has the triangle-shaped density curve shown in Figure [[f_tri]]: it starts "
                "at 0, rises to a peak of height $h$ at $x$ = 1, and falls back to 0 at $x$ = 2.",
         ["Find $h$. (The area of a triangle is half of base times height.)", "Find $P(X < 0.5)$.",
          "Find $P(X > 1)$."], (),
         [figure(F("tri"), "Density curve for Problem 4.4.", width=TEXT_W * 0.36, key="f_tri")])])
    return s
