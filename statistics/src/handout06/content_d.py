"""Mixed practice, summary and answers for Statistics Handout 6."""
import re
from content_c import *


def mcq(opts):
    st = ParagraphStyle("mcq", parent=part, spaceAfter=1.5)
    return [RP(f"({l})&nbsp;&nbsp;{o}", st) for l, o in zip("ABCDE", opts)]


def mcq_line(opts):
    """Short options on one line."""
    st = ParagraphStyle("mcql", parent=part, spaceAfter=1.5)
    sp = "&nbsp;" * 10
    return [RP(sp.join(f"({l})&nbsp;&nbsp;{o}" for l, o in zip("ABCDE", opts)), st)]


# ------------------------------------------------------------------ Mixed practice
def mixed():
    s = [CondPageBreak(200), Marker("mx"), Paragraph("Mixed Practice", h_part),
         P("These problems mix the ideas of the whole handout and go from easier to harder. M1 to M6 are "
           "multiple-choice questions like those on an exam. M7 to M12 are written like free-response questions: "
           "define your random variables, name the distribution, show your work and answer in context.")]
    probs = [
        ("M1", "Which of these random variables is discrete?", (),
         mcq(["The time it takes a student to finish a test",
              "The weight of a newborn baby",
              "The amount of milk a cow gives in one day",
              "The number of brothers and sisters a student has",
              "The height of a randomly chosen tree"])),
        ("M2", "The random variable $X$ has the probability distribution below. What is the mean of $X$?", (),
         [dtable([0, 1, 2, 3], ["0.1", "0.3", "0.4", "0.2"], first_w=110)] +
         mcq_line(["1.5", "1.6", "1.7", "2.0", "2.5"])),
        ("M3", "A random variable $X$ has mean 50 and standard deviation 8. What are the mean and standard deviation "
               "of $Y = 3X - 20$?", (),
         mcq(["Mean 130, standard deviation 24", "Mean 130, standard deviation 4",
              "Mean 130, standard deviation 8", "Mean 150, standard deviation 8",
              "Mean 150, standard deviation 24"])),
        ("M4", "$X$ and $Y$ are independent random variables with standard deviations 6 and 8. What is the standard "
               "deviation of $X - Y$?", (),
         mcq_line(["2", "10", "14", "48", "100"])),
        ("M5", "Which random variable has a binomial distribution?", (),
         mcq(["The number of rolls of a die until the first 6",
              "The number of hearts in 5 cards dealt from a deck without replacement",
              "The sum of the numbers on 10 rolls of a die",
              "The time until the next customer enters a shop",
              "The number of 6s in 10 rolls of a fair die"])),
        ("M6", "$X$ is binomial with $n$ = 12 and $p$ = 0.3. What is $P(X \\geq 2)$?", (),
         mcq_line(["0.0850", "0.1678", "0.7472", "0.9150", "0.9862"])),
        ("M7", "A coffee shop records $X$ = the number of cups of coffee bought by a randomly chosen customer.",
         ["Show that this is a valid probability distribution, then find and interpret $\\mu_X$.",
          "Find $\\sigma_X$.",
          "Each cup costs \\$3. Find the mean and standard deviation of the amount a customer spends.",
          "Two customers arrive and buy coffee independently. Find the mean and standard deviation of the total "
          "number of cups they buy."], (),
         [dtable([1, 2, 3, 4], ["0.50", "0.30", "0.15", "0.05"], xlab="Cups $x$", key="t_cups",
                 caption_text="Cups of coffee bought by one customer.")]),
        ("M8", "A new drug helps 70% of the patients who take it. A doctor gives it to 15 patients, whose results are "
               "independent. Let $X$ = the number of patients it helps.",
         ["Explain why $X$ is a binomial random variable.",
          "Find the probability that exactly 10 patients are helped.",
          "Find the probability that at least 12 patients are helped.",
          "Find and interpret the mean and standard deviation of $X$."]),
        ("M9", "A telemarketer makes a sale on 15% of her calls, independently of other calls. Let $X$ = the number of "
               "the call on which she makes her first sale of the day.",
         ["Find the probability that her first sale is on the 5th call.",
          "Find the probability that she needs more than 10 calls to make her first sale.",
          "Find and interpret the mean of $X$."]),
        ("M10", "The time to wash a load of laundry is approximately normal with mean 45 minutes and standard "
                "deviation 4 minutes. The time to dry a load is approximately normal with mean 50 minutes and "
                "standard deviation 6 minutes. The two times are independent.",
         ["Find the mean and standard deviation of the total time to wash and dry a load.",
          "Find the probability that the total time is more than 110 minutes.",
          "Find the probability that drying takes longer than washing."]),
        ("M11", "In a city with 400,000 adults, 35% read a local newspaper. A survey asks a random sample of 1,200 "
                "adults. Let $X$ = the number in the sample who read the newspaper.",
         ["Check the 10% condition and the large counts condition.",
          "Find the mean and standard deviation of $X$.",
          "Use a normal approximation to find the probability that 450 or more of the sample read the newspaper.",
          "Would 450 readers in the sample make you doubt that 35% of all adults read the newspaper? Explain."]),
        ("M12", "A carnival game costs \\$2 to play. A player gets nothing back with probability 0.60, gets the "
                "\\$2 back with probability 0.25, wins \\$5 with probability 0.10 and wins \\$10 with probability "
                "0.05. Let $X$ = the player\u2019s net winnings on one play (the amount won minus the \\$2).",
         ["Make a table of the probability distribution of $X$.",
          "Find the mean and standard deviation of $X$.",
          "One player plays 100 independent times. Find the mean and standard deviation of the total net "
          "winnings.",
          "Explain why the carnival makes money on this game even though some players win."]),
    ]
    for p in probs:
        s += problem_flow(*p)
    return s


# ------------------------------------------------------------------ Summary
def summary():
    s = [CondPageBreak(200), Marker("sm"), Paragraph("Summary of Key Ideas", h_part)]
    rows = [["Idea", "What to remember"],
            ["Random variable", "A numerical outcome of a chance process. Discrete: counts. Continuous: measurements."],
            ["Probability distribution", "The values and their probabilities: each from 0 to 1, and they add to 1."],
            ["Mean (expected value)", "$\\mu_X = \\sum x_i p_i$. The long-run average value; the balance point."],
            ["Standard deviation", "$\\sigma_X = \\sqrt{\\sum (x_i - \\mu_X)^2 p_i}$. The typical distance "
                                   "from the mean. Calculator: use \u03c3x."],
            ["Continuous", "Probability = area under the density curve. $P(X = a) = 0$, so \u2264 and < give "
                           "the same answer."],
            ["Linear transformation", "For $Y = a + bX$: $\\mu_Y = a + b\\mu_X$ and $\\sigma_Y = |b|\\sigma_X$. "
                                      "The shape does not change."],
            ["Sums and differences", "Means add or subtract. If independent, variances always add: "
                                     "$\\sigma_{X \\pm Y} = \\sqrt{\\sigma_X^2 + \\sigma_Y^2}$."],
            ["Binomial (BINS)", "Binary, Independent, fixed Number of trials, Same $p$. "
                                "$P(X = k) = \\genfrac{(}{)}{0}{0}{n}{k} p^k (1-p)^{n-k}$."],
            ["Binomial calculator", "binompdf(n, p, k) = $P(X = k)$; binomcdf(n, p, k) = $P(X \\leq k)$. "
                                    "\u201cAt least $k$\u201d: 1 \u2212 binomcdf(n,&nbsp;p,&nbsp;k\u00a0\u2212\u00a01)."],
            ["Binomial mean and SD", "$\\mu_X = np$ and $\\sigma_X = \\sqrt{np(1-p)}$."],
            ["Conditions", "10% condition: $n \\leq 0.10N$ when sampling without replacement. Large counts: "
                           "$np \\geq 10$ and $n(1-p) \\geq 10$ for a normal approximation."],
            ["Geometric", "Count trials until the first success. $P(X = k) = (1-p)^{k-1}p$, "
                          "$P(X > k) = (1-p)^k$, $\\mu_X = 1/p$."]]
    kt = table(rows, col_widths=[130, TEXT_W - 140], align_left_cols=(0, 1), caption_text=None, font_size=9)
    for f in kt._content:
        if isinstance(f, Table):
            f.repeatRows = 1
    s += list(kt._content)
    return s


# ------------------------------------------------------------------ Answers
def ah(t):
    return [CondPageBreak(80), Paragraph(t, h_sec)]


def answers():
    s = [CondPageBreak(250), Marker("an"), Paragraph("Answers with Steps", h_part),
         P("Decimals are rounded to 4 places. Where a table answer and a calculator answer differ a little, both are "
           "given; either is correct.")]
    ans_st = ParagraphStyle("ans", parent=prob, leading=14.2, spaceAfter=2.5)

    def A(num, text, *extra):
        items = answer(num, text, extra)
        items[0] = RP(f"<b>{num}</b>&nbsp;&nbsp;{text}", ans_st)
        s.extend(items)

    def AS(num, text, fig, lw, *extra):
        s.append(side([RP(f"<b>{num}</b>&nbsp;&nbsp;{text}", ans_st)] + list(extra), [fig], lw))

    def T(*cells, **kw):
        return dtable(*cells, **kw)

    # ---------------- Checkpoint 1
    s.extend(ah("Checkpoint 1"))
    A("1.1", "(a) Discrete (a count). (b) Continuous (a time). (c) Discrete (0 to 12). (d) Continuous "
             "(an amount).")
    A("1.2", "(a) Not valid: 0.2 + 0.3 + 0.4 + 0.2 = 1.1, not 1. (b) Valid: each is between 0 and 1 and they "
             "add to 1. (c) Not valid: a probability cannot be negative (\u22120.1).")
    A("1.3", "(a) 1 \u2212 (0.20 + 0.35 + 0.30 + 0.10) = <b>0.05</b>. (b) 0.20 + 0.35 = <b>0.55</b>. "
             "(c) $P(Y < 2)$ = 0.10 + 0.05 = <b>0.15</b>; $P(Y \\leq 2)$ = 0.30 + 0.10 + 0.05 = <b>0.45</b>. They "
             "differ because \u2264 includes the value 2, and $P(Y = 2)$ = 0.30 is not 0 for a discrete variable.")
    AS("1.4", f"(a) Outcomes (first, second): (1,1), (1,2), ..., (4,4). Sums 2 to 8 occur 1, 2, 3, 4, 3, 2, 1 times, "
              f"so the probabilities are {fr(1, 16)}, {fr(2, 16)}, {fr(3, 16)}, {fr(4, 16)}, {fr(3, 16)}, "
              f"{fr(2, 16)}, {fr(1, 16)}. (b) $P(X \\geq 6)$ = {fr('3 + 2 + 1', 16)} = {fr(6, 16)} = <b>0.375</b>. "
              f"(c) Sums 2, 4, 6, 8: {fr('1 + 3 + 3 + 1', 16)} = {fr(8, 16)} = <b>0.5</b>.",
       figure(F("ans_13"), "Answer to Problem 1.4(a).", width=TEXT_W * 0.36), TEXT_W * 0.6)
    AS("1.5", f"(a) $P(X = 0)$ = {fr(2, 5)} \u00d7 {fr(1, 4)} = {fr(2, 20)} = <b>0.1</b>; "
              f"$P(X = 1)$ = {fr(3, 5)} \u00d7 {fr(2, 4)} + {fr(2, 5)} \u00d7 {fr(3, 4)} = {fr(12, 20)} = <b>0.6</b>; "
              f"$P(X = 2)$ = {fr(3, 5)} \u00d7 {fr(2, 4)} = {fr(6, 20)} = <b>0.3</b>. (b) 0.1 + 0.6 + 0.3 = 1. "
              "(c) $P(X \\geq 1)$ = 1 \u2212 0.1 = <b>0.9</b>.",
       figure(F("ans_15"), "Answer to Problem 1.5(a).", width=TEXT_W * 0.4), TEXT_W * 0.56)

    # ---------------- Checkpoint 2
    s.extend(ah("Checkpoint 2"))
    A("2.1", f"$\\mu_X$ = 0({fr(1, 8)}) + 1({fr(3, 8)}) + 2({fr(3, 8)}) + 3({fr(1, 8)}) = {fr(12, 8)} = "
             "<b>1.5 heads</b>. You can never get 1.5 heads in one set of tosses, but the mean is a long-run "
             "average, so it does not have to be a possible value.")
    A("2.2", "$\\mu_Y$ = 4(0.20) + 3(0.35) + 2(0.30) + 1(0.10) + 0(0.05) = 0.80 + 1.05 + 0.60 + 0.10 = "
             "<b>2.55</b>. Over many randomly chosen students, the average grade is about 2.55 grade points "
             "(between a C and a B).")
    A("2.3", "$\\mu_X$ = 0(0.1) + 1(0.6) + 2(0.3) = <b>1.2 red marbles</b>.")
    A("2.4", "(a) The customer lives: $X$ = \\$250 with probability 0.998. The customer dies: $X$ = 250 \u2212 "
             "50,000 = \u2212\\$49,750 with probability 0.002. (b) $\\mu_X$ = 250(0.998) + (\u221249,750)(0.002) = "
             "249.50 \u2212 99.50 = <b>\\$150</b>. (c) Over many policies like this, the company earns an average "
             "profit of about \\$150 per policy.")
    A("2.5", "(a) $W$ = \\$995 (probability 0.001), \\$495 (0.002), \\$95 (0.005), \u2212\\$5 (0.992). "
             "(b) $\\mu_W$ = 995(0.001) + 495(0.002) + 95(0.005) + (\u22125)(0.992) = 0.995 + 0.990 + 0.475 "
             "\u2212 4.960 = <b>\u2212\\$2.50</b>. (c) The prizes total \\$2,500, or \\$2.50 per ticket, so a "
             "price of <b>\\$2.50</b> makes the expected net winnings 0.")

    # ---------------- Checkpoint 3
    s.extend(ah("Checkpoint 3"))
    A("3.1", f"$\\sigma_X^2$ = (0 \u2212 1.5)$^2$({fr(1, 8)}) + (1 \u2212 1.5)$^2$({fr(3, 8)}) + "
             f"(2 \u2212 1.5)$^2$({fr(3, 8)}) + (3 \u2212 1.5)$^2$({fr(1, 8)}) = {fr(6, 8)} = <b>0.75</b>, so "
             "$\\sigma_X = \\sqrt{0.75}$ \u2248 <b>0.866 heads</b>.")
    A("3.2", "$B$ has the larger standard deviation, because its values are farther from the common mean 5. "
             "$\\sigma_A^2$ = 1(0.25) + 0 + 1(0.25) = 0.5, $\\sigma_A$ \u2248 <b>0.7071</b>. "
             "$\\sigma_B^2$ = 16(0.25) + 0 + 16(0.25) = 8, $\\sigma_B$ \u2248 <b>2.8284</b>.")
    A("3.3", "$\\sigma_X^2$ = (\u22121.2)$^2$(0.1) + (\u22120.2)$^2$(0.6) + (0.8)$^2$(0.3) = 0.144 + 0.024 + "
             "0.192 = 0.36, so $\\sigma_X$ = <b>0.6</b>.")
    A("3.4", "$\\sigma_Y^2$ = (1.45)$^2$(0.20) + (0.45)$^2$(0.35) + (\u22120.55)$^2$(0.30) + (\u22121.55)$^2$(0.10) "
             "+ (\u22122.55)$^2$(0.05) = 0.4205 + 0.0709 + 0.0908 + 0.2403 + 0.3251 = 1.1475, so $\\sigma_Y$ \u2248 "
             "<b>1.0712</b>. A randomly chosen student\u2019s grade points typically differ from the mean 2.55 by "
             "about 1.07.")
    A("3.5", "$\\sigma_X^2$ = (250 \u2212 150)$^2$(0.998) + (\u221249,750 \u2212 150)$^2$(0.002) = 9,980 + "
             "4,980,020 = 4,990,000, so $\\sigma_X$ \u2248 <b>\\$2,233.83</b>. For one policy the profit is very "
             "uncertain, but the company sells thousands of policies. Its average profit per policy is then very "
             "close to the mean \\$150 (law of large numbers).")

    # ---------------- Checkpoint 4
    s.extend(ah("Checkpoint 4"))
    A("4.1", "The density curve has height 1 from 0 to 1, so each probability is the width of the interval. "
             "(a) <b>0.3</b>. (b) 0.7 \u2212 0.2 = <b>0.5</b>. (c) 1 \u2212 0.85 = <b>0.15</b>. (d) <b>0</b> "
             "(a single value has no area).")
    A("4.2", f"(a) Height \u00d7 20 = 1, so the height is {fr(1, 20)} = <b>0.05</b>. (b) 5(0.05) = <b>0.25</b>. "
             "(c) 5(0.05) = <b>0.25</b>. (d) 8(0.05) = <b>0.4</b>.")
    A("4.3", "(a) $z = \\dfrac{65 - 60}{4}$ = 1.25. Table: 1 \u2212 0.8944 = <b>0.1056</b>. Calculator: "
             f"{C('normalcdf(65, 1E99, 60, 4)')} = 0.1056. (b) z from \u22121.25 to 1.25. Table: 0.8944 \u2212 "
             f"0.1056 = <b>0.7888</b>. Calculator: {C('normalcdf(55, 65, 60, 4)')} = 0.7887. (c) $X$ is "
             "continuous, so $P(X = 65)$ = 0 and including the value 65 adds no probability.")
    AS("4.4", f"(a) Total area = 1: {fr(1, 2)}(2)($h$) = 1, so <b>$h$ = 1</b>. (b) At $x$ = 0.5 the height is 0.5. "
              f"$P(X < 0.5)$ = {fr(1, 2)}(0.5)(0.5) = <b>0.125</b>. (c) The curve is symmetric about 1, so "
              "$P(X > 1)$ = <b>0.5</b>.",
       figure(F("ans_44"), "Answer to Problem 4.4(b).", width=TEXT_W * 0.3), TEXT_W * 0.66)

    # ---------------- Checkpoint 5
    s.extend(ah("Checkpoint 5"))
    A("5.1", "(a) Mean 15, SD 2. (b) Mean 30, SD 6. (c) Mean 4 \u2212 2(10) = \u221216, SD |\u22122|(2) = 4. "
             f"(d) This is {fr(1, 2)}$X$ \u2212 5: mean 5 \u2212 5 = 0, SD {fr(1, 2)}(2) = 1.")
    A("5.2", "(a) Mean 2.54(12.5) = <b>31.75 cm</b>, SD 2.54(0.4) = <b>1.016 cm</b>. (b) Still <b>skewed right</b>; "
             "multiplying by a positive number does not change the shape.")
    A("5.3", "$\\mu_S$ = 200 + 500(2.55) = <b>\\$1,475</b> and $\\sigma_S$ = 500(1.0712) \u2248 <b>\\$535.61</b>.")
    A("5.4", "$\\mu_W$ = 5(1.5) \u2212 4 = <b>\\$3.50</b> and $\\sigma_W$ = 5(0.866) \u2248 <b>\\$4.33</b>. The "
             "game is not fair: the player wins \\$3.50 per game on average, so it favors the player.")
    A("5.5", f"(a) Mean {fr(5, 9)}(59 \u2212 32) = <b>15 \u00b0C</b>; SD {fr(5, 9)}(9) = <b>5 \u00b0C</b>. "
             "(b) Subtracting 32 moves every value by the same amount, so it does not change the spread. Only the "
             f"multiplier {fr(5, 9)} changes the standard deviation.")

    # ---------------- Checkpoint 6
    s.extend(ah("Checkpoint 6"))
    A("6.1", "(a) Mean 20 + 15 = <b>35</b>; SD $\\sqrt{3^2 + 4^2} = \\sqrt{25}$ = <b>5</b>. (b) Mean 20 \u2212 15 = "
             "<b>5</b>; SD also $\\sqrt{9 + 16}$ = <b>5</b> (variances add for a difference too). (c) Standard "
             "deviations do not add; variances add. 3 + 4 = 7 is too large.")
    A("6.2", "Mean 6 + 20 = <b>26 minutes</b>; SD $\\sqrt{1.5^2 + 4^2} = \\sqrt{18.25}$ \u2248 <b>4.272 minutes</b>.")
    A("6.3", "Let $D = W - M$. $\\mu_D$ = 65 \u2212 70 = \u22125 and $\\sigma_D = \\sqrt{2.5^2 + 3^2} = "
             "\\sqrt{15.25}$ \u2248 3.905, and $D$ is approximately normal. "
             "$P(D > 0)$: $z = \\dfrac{0 - (-5)}{3.905}$ \u2248 1.28. Table: 1 \u2212 0.8997 = <b>0.1003</b>. "
             f"Calculator: {C('normalcdf(0, 1E99, -5, 3.905)')} = 0.1002.")
    A("6.4", "(a) $\\mu_F$ = 3(7) + 2(6) = <b>33</b>. $3T$ has SD 3 and $2L$ has SD 4, so $\\sigma_F = "
             "\\sqrt{3^2 + 4^2}$ = <b>5</b>. (b) 30 and 40 have $z$ = \u22120.60 and 1.40. Table: 0.9192 \u2212 0.2743 = "
             f"<b>0.6449</b>. Calculator: {C('normalcdf(30, 40, 33, 5)')} = 0.6450. "
             "(c) Larger: $\\sqrt{2^2 + 6^2}$ \u2248 6.325. The look scores vary more, and now they count more.")
    A("6.5", f"(a) $\\mu_S$ = 3.5 + 3.5 = <b>7</b>; $\\sigma_S = \\sqrt{{2(2.9167)}} = \\sqrt{{5.8333}}$ \u2248 "
             f"<b>2.415</b>. (b) $\\mu_{{2X}}$ = <b>7</b>; $\\sigma_{{2X}} = 2\\sqrt{{2.9167}}$ \u2248 <b>3.416</b>. "
             "(c) With two dice, a high roll on one is often balanced by a lower roll on the other. Doubling one "
             "die never balances anything: a 1 gives 2 and a 6 gives 12, so extreme totals are more likely.")

    # ---------------- Checkpoint 7
    s.extend(ah("Checkpoint 7"))
    A("7.1", "(a) Binomial, $n$ = 10, $p$ = 0.8. (b) Not binomial: we choose without replacement from only "
             "20 students, so the trials are not independent. (c) Not binomial: there "
             f"is no fixed number of trials (this is geometric with $p$ = {fr(4, 52)}). (d) Binomial, $n$ = 50, "
             "$p$ = 0.3 (the city is large, so taking 50 people hardly changes the chance for the next one).")
    A("7.2", f"(a) SSFF, SFSF, SFFS, FSSF, FSFS, FFSS: <b>6</b> = {fr('4!', '2!\\,2!')}. (b) <b>6</b>. "
             f"(c) {fr('10 \\times 9 \\times 8', '3 \\times 2 \\times 1')} = <b>120</b>. (d) <b>1</b>. "
             f"(e) {fr('8 \\times 7 \\times 6', '3 \\times 2 \\times 1')} = <b>56</b>.")
    A("7.3", f"(a) ${bn(6, 0)}(0.3)^0(0.7)^6$ = $0.7^6$ \u2248 <b>0.1176</b>. (b) ${bn(6, 2)}(0.3)^2(0.7)^4$ = "
             "15(0.09)(0.2401) \u2248 <b>0.3241</b>.")
    A("7.4", "$X$ is binomial with $n$ = 8, $p$ = 0.1. (a) $0.9^8$ \u2248 <b>0.4305</b>. "
             f"(b) ${bn(8, 1)}(0.1)(0.9)^7$ = 8(0.1)(0.4783) \u2248 <b>0.3826</b>. (c) 0.4305 + 0.3826 = "
             "<b>0.8131</b>.")
    A("7.5", f"$P(X = 4)$ = ${bn(5, 4)}(0.85)^4(0.15)$ \u2248 0.3915 and $P(X = 5) = 0.85^5$ \u2248 0.4437, so "
             "$P(X \\geq 4)$ \u2248 <b>0.8352</b>.")

    # ---------------- Checkpoint 8
    s.extend(ah("Checkpoint 8"))
    A("8.1", "(a) Skewed right. (b) Symmetric. (c) Skewed left.")
    A("8.2", f"(a) {C('binompdf(15, 0.4, 6)')} = <b>0.2066</b>. (b) {C('binomcdf(15, 0.4, 6)')} = <b>0.6098</b>. "
             f"(c) $P(X \\leq 5)$ = {C('binomcdf(15, 0.4, 5)')} = <b>0.4032</b>. (d) 1 \u2212 "
             f"{C('binomcdf(15, 0.4, 5)')} = <b>0.5968</b>. (e) 1 \u2212 {C('binomcdf(15, 0.4, 6)')} = "
             "<b>0.3902</b>.")
    A("8.3", f"$X$ is binomial, $n$ = 12, $p$ = 0.75. $P(8 \\leq X \\leq 10)$ = {C('binomcdf(12, 0.75, 10)')} "
             f"\u2212 {C('binomcdf(12, 0.75, 7)')} = 0.8416 \u2212 0.1576 = <b>0.6840</b>.")
    A("8.4", "(a) Each passenger shows up or not (binary), passengers act independently, there are $n$ = 12 "
             "passengers, and each has the same $p$ = 0.85. (b) $P(X \\geq 11)$ = 1 \u2212 "
             f"{C('binomcdf(12, 0.85, 10)')} = 1 \u2212 0.5565 = <b>0.4435</b>. (By the formula: $P(X = 11)$ "
             "\u2248 0.3012 and $P(X = 12)$ \u2248 0.1422.)")
    A("8.5", f"(a) $X$ is binomial, $n$ = 25, $p$ = 0.8. $P(X \\leq 15)$ = {C('binomcdf(25, 0.8, 15)')} = "
             "<b>0.0173</b>. (b) Yes. If 80% were satisfied, a sample with 15 or fewer satisfied customers would "
             "happen only about 1.7% of the time. That is unlikely, so the claim of 80% seems too high.")

    # ---------------- Checkpoint 9
    s.extend(ah("Checkpoint 9"))
    A("9.1", "$\\mu_X$ = 50(0.2) = <b>10</b>; $\\sigma_X = \\sqrt{50(0.2)(0.8)} = \\sqrt{8}$ \u2248 <b>2.828</b>.")
    A("9.2", "(a) Not met: 10% of 40 is 4, and 5 > 4. (b) Met: 100 \u2264 2,500. (c) Not met: 10% of 52 is 5.2, "
             "and 30 > 5.2.")
    A("9.3", "$\\mu_X = \\dfrac{n}{6}$ = 15, so <b>$n$ = 90</b>. $\\sigma_X = \\sqrt{90 \\cdot "
             "\\frac{1}{6} \\cdot \\frac{5}{6}} = \\sqrt{12.5}$ \u2248 <b>3.536</b>.")
    A("9.4", "(a) $\\mu_X$ = 40(0.8) = <b>32</b>; $\\sigma_X = \\sqrt{40(0.8)(0.2)} = \\sqrt{6.4}$ \u2248 "
             "<b>2.530</b>. In many seasons like this she would make about 32 free throws on average, typically "
             "differing from 32 by about 2.5. (b) $\\dfrac{26 - 32}{2.530}$ \u2248 \u22122.37: about 2.4 standard "
             "deviations below the mean, which is unusual. (c) "
             f"{C('binomcdf(40, 0.8, 26)')} = <b>0.0194</b>. Yes: 26 or fewer happens less than 2% of the time.")
    A("9.5", "(a) $np$ = 200(0.3) = 60 \u2265 10 and $n(1-p)$ = 140 \u2265 10, so it is met. (b) $\\mu_X$ = "
             "<b>60</b>; $\\sigma_X = \\sqrt{200(0.3)(0.7)} = \\sqrt{42}$ \u2248 <b>6.481</b>. (c) $z = "
             "\\dfrac{70 - 60}{6.481}$ \u2248 1.54. Table: 1 \u2212 0.9382 = <b>0.0618</b>. Calculator: "
             f"{C('normalcdf(70, 1E99, 60, 6.481)')} = 0.0614. (d) $X$ is a count and takes only whole numbers; "
             "the normal curve is only an approximation to the bars of the binomial histogram, so the answers "
             "differ a little.")

    # ---------------- Checkpoint 10
    s.extend(ah("Checkpoint 10"))
    A("10.1", "(a) Geometric, $p$ = 0.5. (b) Binomial, $n$ = 10, $p$ = 0.5. (c) Neither: without replacement, the "
              "probability of an ace changes from draw to draw, so the trials are not independent. (d) Geometric, "
              "$p$ = 0.2.")
    A("10.2", f"$p$ = 0.5. (a) $0.5^3(0.5) = 0.5^4$ = <b>0.0625</b>. (b) 1 \u2212 $0.5^3$ = <b>0.875</b>. "
              f"(c) {fr(1, '0.5')} = <b>2 tosses</b>.")
    A("10.3", "$p$ = 0.2. (a) $0.8^4(0.2)$ \u2248 <b>0.0819</b>. (b) $0.8^6$ \u2248 <b>0.2621</b>. (c) $\\mu_X = "
              "\\dfrac{1}{0.2}$ = <b>5 boxes</b>; $\\sigma_X = \\dfrac{\\sqrt{0.8}}{0.2}$ \u2248 <b>4.472 boxes</b>. "
              f"(d) $P(X \\leq 10) = 1 - 0.8^{{10}}$ \u2248 <b>0.8926</b> ({C('geometcdf(0.2, 10)')}).")
    A("10.4", "(a) $\\dfrac{1}{0.07}$ \u2248 <b>14.29 donors</b>. (b) $P(X \\leq 10) = 1 - 0.93^{10}$ \u2248 1 "
              "\u2212 0.4840 = <b>0.5160</b>.")
    A("10.5", "$P$(at least one success in $n$) = $1 - 0.8^n$. We need $0.8^n \\leq 0.05$. $0.8^{13}$ \u2248 0.0550 "
              "(too big) and $0.8^{14}$ \u2248 0.0440, so <b>$n$ = 14</b>.")

    # ---------------- Mixed
    s.extend(ah("Mixed Practice"))
    A("M1", "<b>D.</b> A number of brothers and sisters is a count. The others are measurements.")
    A("M2", "<b>C.</b> 0(0.1) + 1(0.3) + 2(0.4) + 3(0.2) = 1.7.")
    A("M3", "<b>A.</b> Mean 3(50) \u2212 20 = 130; SD 3(8) = 24 (subtracting 20 does not change the spread).")
    A("M4", "<b>B.</b> $\\sqrt{6^2 + 8^2} = \\sqrt{100}$ = 10. Variances add for a difference.")
    A("M5", "<b>E.</b> A fixed $n$ = 10 of independent rolls with the same $p$ = 1/6. (A) has no fixed $n$, "
            "(B) is without replacement from a small deck, and (C) and (D) are not counts of successes.")
    A("M6", "<b>D.</b> 1 \u2212 $P(X \\leq 1)$ = 1 \u2212 (0.0138 + 0.0712) = 1 \u2212 0.0850 = 0.9150 "
            f"(1 \u2212 {C('binomcdf(12, 0.3, 1)')}).")
    A("M7", "(a) Each probability is between 0 and 1, and 0.50 + 0.30 + 0.15 + 0.05 = 1. $\\mu_X$ = 0.50 + 0.60 + "
            "0.45 + 0.20 = <b>1.75 cups</b>: over many customers, the average is 1.75 cups per customer. "
            "(b) $\\sigma_X^2$ = (\u22120.75)$^2$(0.5) + (0.25)$^2$(0.3) + (1.25)$^2$(0.15) + (2.25)$^2$(0.05) = "
            "0.7875, so $\\sigma_X$ \u2248 <b>0.8874 cups</b>. (c) Amount = 3$X$: mean 3(1.75) = <b>\\$5.25</b>, "
            "SD 3(0.8874) \u2248 <b>\\$2.66</b>. (d) Mean 1.75 + 1.75 = <b>3.5 cups</b>; SD $\\sqrt{0.7875 + "
            "0.7875} = \\sqrt{1.575}$ \u2248 <b>1.255 cups</b>.")
    A("M8", "(a) Each patient is helped or not (binary), results are independent, $n$ = 15 is fixed, and each "
            f"patient has $p$ = 0.7. (b) ${bn(15, 10)}(0.7)^{{10}}(0.3)^5$ = {C('binompdf(15, 0.7, 10)')} \u2248 "
            f"<b>0.2061</b>. (c) 1 \u2212 {C('binomcdf(15, 0.7, 11)')} = 1 \u2212 0.7031 = <b>0.2969</b>. "
            "(d) $\\mu_X$ = 15(0.7) = <b>10.5</b>; $\\sigma_X = \\sqrt{15(0.7)(0.3)} = \\sqrt{3.15}$ \u2248 "
            "<b>1.775</b>. If the drug were given to many groups of 15, the average number helped would be 10.5, "
            "typically differing from 10.5 by about 1.8 patients.")
    A("M9", "$X$ is geometric with $p$ = 0.15. (a) $0.85^4(0.15)$ \u2248 <b>0.0783</b>. (b) $P(X > 10) = "
            "0.85^{10}$ \u2248 <b>0.1969</b>. (c) $\\mu_X = \\dfrac{1}{0.15}$ \u2248 <b>6.67 calls</b>: over many "
            "days, her first sale comes on about call 6.67 on average.")
    A("M10", "(a) Let $T$ = wash + dry. Mean 45 + 50 = <b>95 min</b>; SD $\\sqrt{4^2 + 6^2} = \\sqrt{52}$ \u2248 "
             "<b>7.211 min</b>. $T$ is approximately normal. (b) $z = \\dfrac{110 - 95}{7.211}$ \u2248 2.08. "
             "Table: 1 \u2212 0.9812 = <b>0.0188</b>. Calculator: "
             f"{C('normalcdf(110, 1E99, 95, 7.211)')} = 0.0188. (c) Let $D$ = dry \u2212 wash: mean 5, SD "
             "$\\sqrt{52}$ \u2248 7.211. $P(D > 0)$: $z = \\dfrac{0 - 5}{7.211}$ \u2248 \u22120.69. Table: "
             f"1 \u2212 0.2451 = <b>0.7549</b>. Calculator: {C('normalcdf(0, 1E99, 5, 7.211)')} = 0.7560.")
    A("M11", "(a) 10%: 1,200 \u2264 0.10(400,000) = 40,000. Large counts: $np$ = 1,200(0.35) = 420 \u2265 10 and "
             "$n(1-p)$ = 780 \u2265 10. Both are met. (b) $\\mu_X$ = <b>420</b>; $\\sigma_X = "
             "\\sqrt{1200(0.35)(0.65)} = \\sqrt{273}$ \u2248 <b>16.52</b>. (c) $z = \\dfrac{450 - 420}{16.52}$ "
             "\u2248 1.82. Table: 1 \u2212 0.9656 = <b>0.0344</b>. Calculator: "
             f"{C('normalcdf(450, 1E99, 420, 16.52)')} = 0.0347. (The exact binomial value is 0.0376.) "
             "(d) Yes, some doubt: if 35% were readers, 450 or more would happen only about 3.5% of the time, "
             "so the true proportion may be higher than 35%.")
    A("M12", "(a) $X$ = \u2212\\$2 (0.60), \\$0 (0.25), \\$3 (0.10), \\$8 (0.05). (b) $\\mu_X$ = \u22121.20 + 0 + "
             "0.30 + 0.40 = <b>\u2212\\$0.50</b>. $\\sigma_X^2 = (-1.5)^2(0.6) + (0.5)^2(0.25)$ + "
             "$(3.5)^2(0.1) + (8.5)^2(0.05)$ = 1.35 + 0.0625 + 1.225 + 3.6125 = 6.25, so $\\sigma_X$ = "
             "<b>\\$2.50</b>. (c) Mean 100(\u22120.50) = <b>\u2212\\$50</b>; SD $\\sqrt{100(6.25)} = \\sqrt{625}$ = "
             "<b>\\$25</b>. (d) Each play gives the carnival \\$0.50 on average. Some players win on a single play, "
             "but over thousands of plays the carnival\u2019s average gain per play is very close to \\$0.50, so "
             "it earns money (law of large numbers).")
    s.append(Spacer(1, 10))
    s.append(box(None, ["<b>Coming next (Handout 7):</b> sampling distributions. We will use these ideas to "
                        "describe how a sample proportion and a sample mean vary from sample to sample."], "green"))
    return s
