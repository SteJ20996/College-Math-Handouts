"""Parts 8-10 of Statistics Handout 6."""
from content_b import *


# ------------------------------------------------------------------ Part 8
def part8():
    s = part_head("p8", "Part 8. Binomial Probabilities with a Calculator", need=110)
    s += [sec("8.1 binompdf and binomcdf"),
          P("The formula is fine for one or two values. For questions such as \u201cat most 7\u201d or \u201cat least "
            "10\u201d out of 20, we would have to add many terms, so we use the calculator (TI-83/84, DISTR menu):"),
          box("Binomial commands", [
              f"* {C('binompdf(n, p, k)')} gives $P(X = k)$, the probability of <b>exactly</b> $k$ successes.",
              f"* {C('binomcdf(n, p, k)')} gives $P(X \\leq k)$, the probability of <b>at most</b> $k$ successes "
              "(it adds the probabilities from 0 up to $k$).",
              "On newer calculators a menu asks for \u201ctrials\u201d ($n$), \u201cp\u201d and \u201cx value\u201d "
              "($k$)."], "key"),
          P("Every other kind of question can be turned into $P(X \\leq k)$:"),
          table([["Question", "Rewrite as", "Calculator"],
                 ["$P(X \\leq k)$ (at most $k$)", "$P(X \\leq k)$", C("binomcdf(n, p, k)")],
                 ["$P(X < k)$ (fewer than $k$)", "$P(X \\leq k - 1)$", C("binomcdf(n, p, k \u2212 1)")],
                 ["$P(X \\geq k)$ (at least $k$)", "$1 - P(X \\leq k - 1)$", C("1 \u2212 binomcdf(n, p, k \u2212 1)")],
                 ["$P(X > k)$ (more than $k$)", "$1 - P(X \\leq k)$", C("1 \u2212 binomcdf(n, p, k)")],
                 ["$P(a \\leq X \\leq b)$", "$P(X \\leq b) - P(X \\leq a - 1)$",
                  C("binomcdf(n, p, b) \u2212 binomcdf(n, p, a \u2212 1)")]],
                col_widths=[130, 145, 200], align_left_cols=(0, 1, 2),
                caption_text="Turning binomial questions into calculator commands.", key="t_cmd"),
          box(None, ["<b>Show your work.</b> On a test, do not write only calculator words. Name the distribution, "
                     "give $n$ and $p$, and write the probability you want, for example: \u201c$X$ is binomial "
                     "with $n$ = 20, $p$ = 0.25; $P(X \\geq 10) = 1 - P(X \\leq 9)$ = 0.0139.\u201d"], "note")]
    s += example("8.1", "A longer quiz", [
        "A student guesses on all 20 questions of a multiple-choice test (4 choices each). Let $X$ = the number "
        "correct. Find (a) $P(X = 5)$, (b) $P(X \\leq 3)$, (c) $P(4 \\leq X \\leq 7)$ and (d) the probability "
        "that the student passes, which needs at least 10 correct."], [
        side([P("$X$ is binomial with $n$ = 20 and $p$ = 0.25.", step),
              labeled("(a)", f"$P(X = 5)$ = {C('binompdf(20, 0.25, 5)')} \u2248 <b>0.2023</b>."),
              labeled("(b)", f"$P(X \\leq 3)$ = {C('binomcdf(20, 0.25, 3)')} \u2248 <b>0.2252</b>."),
              labeled("(c)", f"$P(4 \\leq X \\leq 7) = P(X \\leq 7) - P(X \\leq 3)$ = 0.8982 \u2212 0.2252 = "
                      "<b>0.6730</b> (the orange bars in Figure [[f_ex81]]).")],
             [figure(F("ex81"), "Distribution of the number of correct guesses out of 20.", width=TEXT_W * 0.44,
                     key="f_ex81")], TEXT_W * 0.54),
        labeled("(d)", f"$P(X \\geq 10) = 1 - P(X \\leq 9)$ = 1 \u2212 {C('binomcdf(20, 0.25, 9)')} = "
                "1 \u2212 0.9861 = <b>0.0139</b>. Guessing almost never passes this test.")], max_blank=320)
    s += [sec("8.2 The shape of a binomial distribution"),
          P("Figure [[f_shapes]] shows three binomial distributions with $n$ = 10. When $p$ is less than 0.5 the "
            "distribution is <b>skewed right</b>, when $p$ = 0.5 it is <b>symmetric</b>, and when $p$ is more than "
            "0.5 it is <b>skewed left</b>. For a fixed $p$, the distribution becomes more symmetric as $n$ gets "
            "larger (Part 9)."),
          figure(F("binshapes"), "Binomial distributions with n = 10 and three values of p.", width=TEXT_W * 0.96,
                 key="f_shapes")]
    s += example("8.2", "A complete binomial distribution", [
        "About 30% of the customers at a caf\u00e9 order tea. Four customers come in, and their choices are "
        "independent. Let $X$ = the number who order tea. Find the probability distribution of $X$ and describe "
        "its shape."], [
        P(f"$X$ is binomial with $n$ = 4 and $p$ = 0.3. For example, $P(X = 1) = {bn(4, 1)}(0.3)^1(0.7)^3$ = "
          f"4(0.3)(0.343) = 0.4116 and $P(X = 2) = {bn(4, 2)}(0.3)^2(0.7)^2$ = 6(0.09)(0.49) = 0.2646. All five "
          f"values (or {C('binompdf(4, 0.3)')}, which lists every value at once):", step),
        dtable([0, 1, 2, 3, 4], ["0.2401", "0.4116", "0.2646", "0.0756", "0.0081"], xlab="Number of tea "
               "orders $x$", caption_text="Number of tea orders among 4 customers.", key="t_tea"),
        P("The probabilities add to 1. The distribution is <b>skewed right</b> ($p$ = 0.3 is less than 0.5): the "
          "most likely value is 1, and 3 or 4 tea orders are rare.", step)])
    s += checkpoint(8, [
        ("8.1", "Describe the shape of the binomial distribution with:",
         ["$n$ = 20, $p$ = 0.1", "$n$ = 20, $p$ = 0.5", "$n$ = 20, $p$ = 0.9"]),
        ("8.2", "$X$ is binomial with $n$ = 15 and $p$ = 0.4. Write each probability as a calculator command, then "
                "find it.",
         ["$P(X = 6)$", "$P(X \\leq 6)$", "$P(X < 6)$", "$P(X \\geq 6)$", "$P(X > 6)$"]),
        ("8.3", "A basketball player makes 75% of her free throws, and her shots are independent. She shoots 12 free "
                "throws. Find the probability that she makes from 8 to 10 of them (8 and 10 included)."),
        ("8.4", "A small plane has 10 seats. The airline sells 12 tickets, because each passenger shows up with "
                "probability 0.85, independently of the others.",
         ["Let $X$ = the number of passengers who show up. Explain why $X$ is binomial.",
          "Find the probability that more passengers show up than there are seats."]),
        ("8.5", "A company claims that 80% of its customers are satisfied. A reporter asks a random sample of "
                "25 customers, and only 15 say they are satisfied.",
         ["If the claim is true, find the probability that 15 or fewer of 25 customers are satisfied.",
          "Does this sample give convincing evidence that the claim is too high? Explain."])])
    return s


# ------------------------------------------------------------------ Part 9
def part9():
    s = part_head("p9", "Part 9. Mean and Standard Deviation of a Binomial Distribution")
    s += [sec("9.1 Formulas for the mean and standard deviation"),
          P("If a student guesses on 20 questions with $p$ = 0.25, we expect about 20 \u00d7 0.25 = 5 correct. "
            "This simple idea gives the mean of any binomial distribution."),
          box("Mean and standard deviation of a binomial random variable", [
              "If $X$ is binomial with $n$ trials and success probability $p$:",
              disp("\\mu_X = np \\qquad\\qquad \\sigma_X = \\sqrt{np(1-p)}", size=13),
              "<b>Use these formulas only for binomial random variables.</b>"], "key"),
          P("<b>Why it works.</b> Think of each trial as a random variable that is 1 for a success and 0 for a "
            "failure. Each one has mean $p$ and variance $p(1-p)$ (as in Example 6.1, where $p$ = 0.5). $X$ is the "
            "sum of $n$ of these independent variables, so by Part 6 the means add to $np$ and the variances add to "
            "$np(1-p)$.")]
    s += example("9.1", "Mean and standard deviation of correct guesses", [
        "Find and interpret the mean and standard deviation of $X$ = the number of correct guesses out of 20 "
        "($n$ = 20, $p$ = 0.25)."], [
        P("$\\mu_X$ = 20(0.25) = <b>5</b> and $\\sigma_X = \\sqrt{20(0.25)(0.75)} = \\sqrt{3.75}$ \u2248 "
          "<b>1.936</b>.", step),
        P("<b>Interpretation:</b> if many students guessed on this test, they would get an average of 5 correct "
          "answers. The number correct would typically differ from 5 by about 1.9 answers.", step)])
    s += [sec("9.2 Sampling without replacement: the 10% condition"),
          P("When we choose people for a sample, we choose them <b>without replacement</b> (nobody is chosen twice). "
            "Then the trials are not exactly independent. But if the population is much bigger than the sample, "
            "removing a few people hardly changes the probabilities."),
          box("10% condition", [
              "When we take a random sample of size $n$ without replacement from a population of size $N$, we may "
              "treat the trials as independent (and use the binomial distribution) if",
              disp("n \\leq 0.10 \\, N", size=12),
              "that is, the sample is at most 10% of the population."], "key")]
    s += example("9.2", "Checking the 10% condition", [
        "(a) A school has 1,000 students, and 30% have a part-time job. Choose 50 students at random; $X$ = the "
        "number with a job. (b) A class has 30 students. Choose 10 at random; $Y$ = the number who have a "
        "sister. Can we use a binomial model?"], [
        labeled("(a)", "50 \u2264 10% of 1,000 = 100, so the 10% condition holds. $X$ is approximately binomial "
                "with $n$ = 50, $p$ = 0.3."),
        labeled("(b)", "10% of 30 is only 3, and 10 > 3. The sample is a large part of the class, so the "
                "binomial model is <b>not</b> appropriate.")])
    s += [sec("9.3 A normal approximation"),
          P("When $n$ is large, a binomial distribution is close to a normal distribution (Figure [[f_napp]]). We use "
            "this idea a lot in later handouts."),
          box("Large counts condition", [
              "If $np \\geq 10$ and $n(1-p) \\geq 10$, the binomial distribution of $X$ is approximately normal "
              "with mean $np$ and standard deviation $\\sqrt{np(1-p)}$."], "key"),
          figure(F("normapprox"), "The binomial distribution with n = 500 and p = 0.6 is very close to a normal curve.",
                 width=TEXT_W * 0.64, key="f_napp")]
    s += example("9.3", "A large survey", [
        "In a large city, 60% of adults support a new bus line. A poll asks a random sample of 500 adults. Let "
        "$X$ = the number who support it. Use a normal approximation to find $P(X \\leq 280)$."], [
        P("10% condition: 500 is far less than 10% of the adults in a large city. Large counts: "
          "$np$ = 500(0.6) = 300 \u2265 10 and $n(1-p)$ = 500(0.4) = 200 \u2265 10.", step),
        P("$\\mu_X$ = 300 and $\\sigma_X = \\sqrt{500(0.6)(0.4)} = \\sqrt{120}$ \u2248 10.954.", step),
        disp("z = \\dfrac{280 - 300}{10.954} \\approx -1.83", size=11.5),
        P("<b>Table:</b> <b>0.0336</b>. <b>Calculator:</b> "
          f"{C('normalcdf(-1E99, 280, 300, 10.954)')} = 0.0339. The exact binomial answer, "
          f"{C('binomcdf(500, 0.6, 280)')} = 0.0380, is close.", step)])
    s += checkpoint(9, [
        ("9.1", "$X$ is binomial with $n$ = 50 and $p$ = 0.2. Find $\\mu_X$ and $\\sigma_X$."),
        ("9.2", "Is the 10% condition met? Explain.",
         ["Choose 5 students at random from a class of 40.",
          "Choose 100 households at random from a town of 25,000 households.",
          "Deal 30 cards from a standard deck of 52 cards."]),
        ("9.3", f"A fair die is rolled $n$ times. Let $X$ = the number of sixes. The expected number of sixes is 15. "
                "Find $n$ and the standard deviation of $X$."),
        ("9.4", "A player makes 80% of her free throws. In a season she shoots 40 free throws (independent shots).",
         ["Find and interpret the mean and standard deviation of the number she makes.",
          "She makes only 26. How many standard deviations below the mean is this? Is it unusual?",
          "Find $P(X \\leq 26)$ with the calculator. Does it agree with (b)?"]),
        ("9.5", "In a large town, 30% of adults have a library card. A survey asks 200 randomly chosen adults.",
         ["Check the large counts condition.",
          "Find the mean and standard deviation of the number $X$ who have a card.",
          "Use a normal approximation to find $P(X \\geq 70)$.",
          "The exact binomial answer is 0.0728. Why is the normal answer a little different?"])])
    return s


# ------------------------------------------------------------------ Part 10
def part10():
    s = part_head("p10", "Part 10. The Geometric Distribution")
    s += [sec("10.1 The geometric setting"),
          P("Sometimes we repeat a trial <b>until the first success</b>: roll a die until a 6 appears, or buy cereal "
            "until you find a prize. The trials are still binary, independent and have the same $p$, but now the "
            "number of trials is <b>not</b> fixed. Instead, the number of trials is the random variable."),
          box("Geometric random variable", [
              "In a geometric setting, let $X$ = the number of the trial on which the <b>first success</b> happens. "
              "$X$ has a <b>geometric distribution</b> with success probability $p$. Its possible values are "
              "1, 2, 3, ... (there is no largest value).",
              "To get the first success on trial $k$, the first $k - 1$ trials must all be failures and trial $k$ a "
              "success:",
              disp("P(X = k) = (1-p)^{k-1} \\, p", size=13),
              "The first success comes <b>after</b> trial $k$ only if the first $k$ trials all fail, so",
              disp("P(X > k) = (1-p)^k \\qquad\\qquad P(X \\leq k) = 1 - (1-p)^k", size=12),
              f"<b>Calculator:</b> {C('geometpdf(p, k)')} = $P(X = k)$ and {C('geometcdf(p, k)')} = "
              "$P(X \\leq k)$."], "key"),
          box("Mean and standard deviation of a geometric random variable", [
              disp("\\mu_X = \\dfrac{1}{p} \\qquad\\qquad \\sigma_X = \\dfrac{\\sqrt{1-p}}{p}", size=13),
              f"Example: if $p$ = {fr(1, 6)}, we wait an average of 6 trials for the first success."], "key"),
          side([P("A geometric distribution is always <b>skewed right</b>, and its most likely value is always 1. "
                  "Figure [[f_geo]] shows the number of rolls needed to get the first 6 with a fair die. The "
                  "bars get shorter and shorter, but they never reach 0.")],
               [figure(F("geom_die"), "Geometric distribution with p = 1/6 (only the values 1 to 20 are shown).", width=TEXT_W * 0.56, key="f_geo")], TEXT_W * 0.42)]
    s += example("10.1", "Waiting for a six", [
        "Roll a fair die until you get a 6. Let $X$ = the number of rolls. Find (a) $P(X = 3)$, "
        "(b) $P(X \\leq 3)$ and (c) the mean of $X$, and interpret the mean."], [
        P("$X$ is geometric with $p = \\frac{1}{6}$.", step),
        labeled("(a)", f"Two non-sixes, then a six: $P(X = 3) = \\left(\\dfrac{{5}}{{6}}\\right)^2 "
                f"\\left(\\dfrac{{1}}{{6}}\\right) = \\dfrac{{25}}{{216}}$ \u2248 <b>0.1157</b>. "
                f"({C('geometpdf(1/6, 3)')})"),
        labeled("(b)", f"$P(X \\leq 3) = 1 - \\left(\\dfrac{{5}}{{6}}\\right)^3 = 1 - \\dfrac{{125}}{{216}} = "
                f"\\dfrac{{91}}{{216}}$ \u2248 <b>0.4213</b>. ({C('geometcdf(1/6, 3)')})"),
        labeled("(c)", f"$\\mu_X = \\dfrac{{1}}{{p}} = \\dfrac{{1}}{{1/6}}$ = <b>6 rolls</b>. Over many tries, it takes an average of 6 "
                "rolls to get the first 6 (the dashed line in Figure [[f_geo]]).")])
    s += example("10.2", "Waiting for a three-pointer", [
        "A player makes 40% of her three-point shots, and her shots are independent. Let $X$ = the number of the "
        "shot on which she makes her first three-pointer. Find (a) $P(X > 4)$ and (b) the mean and standard "
        "deviation of $X$."], [
        side([labeled("(a)", "She needs more than 4 shots only if she misses the first 4: "
                      "$P(X > 4) = 0.6^4$ = <b>0.1296</b>. (Or 1 \u2212 "
                      f"{C('geometcdf(0.4, 4)')} = 1 \u2212 0.8704.)"),
              labeled("(b)", "$\\mu_X = \\dfrac{1}{0.4}$ = <b>2.5 shots</b> and "
                      "$\\sigma_X = \\dfrac{\\sqrt{0.6}}{0.4}$ \u2248 <b>1.936 shots</b>.")],
             [figure(F("geom_ex102"), "X > 4 in orange.", width=TEXT_W * 0.4, key="f_g102")], TEXT_W * 0.58)])
    s += [sec("10.2 Binomial or geometric?"),
          P("Both settings have binary, independent trials with the same $p$. The difference is what we count. "
            "<b>Binomial:</b> the number of trials is fixed and we count the successes. <b>Geometric:</b> we count "
            "the trials until the first success. Figure [[f_which]] gives a quick way to decide."),
          figure(F("which_model"), "Choosing a model for a count.", width=TEXT_W * 0.7, key="f_which")]
    s += checkpoint(10, [
        ("10.1", "Is $X$ binomial, geometric or neither?",
         ["Toss a coin until you get heads; $X$ = the number of tosses.",
          "Toss a coin 10 times; $X$ = the number of heads.",
          "Draw cards without replacement until you get an ace; $X$ = the number of cards drawn.",
          "A telemarketer calls random numbers until someone answers; each call is answered with probability "
          "0.2; $X$ = the number of calls."]),
        ("10.2", "Toss a fair coin until the first head. Let $X$ = the number of tosses. Find:",
         ["$P(X = 4)$", "$P(X \\leq 3)$", "the mean of $X$"]),
        ("10.3", "20% of the boxes of a cereal have a prize inside (independent of other boxes). You buy boxes until "
                 "you get a prize. Let $X$ = the number of boxes you buy.",
         ["Find $P(X = 5)$.", "Find $P(X > 6)$.", "Find the mean and standard deviation of $X$.",
          "Find the probability that you get a prize within the first 10 boxes."]),
        ("10.4", "About 7% of blood donors have type O-negative blood. Donors arrive one at a time.",
         ["On average, how many donors arrive up to and including the first O-negative donor?",
          "Find the probability that the first O-negative donor is one of the first 10 donors."]),
        ("10.5", "Each attempt at a task succeeds with probability 0.2, independently. What is the smallest number of "
                 "attempts $n$ so that the probability of at least one success in $n$ attempts is at least 0.95?")])
    return s
