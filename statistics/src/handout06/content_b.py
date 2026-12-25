"""Parts 5-7 of Statistics Handout 6."""
from content_a import *


def bn(n, k):
    """Full-size binomial coefficient (math, no dollar signs)."""
    return f"\\genfrac{{(}}{{)}}{{0}}{{0}}{{{n}}}{{{k}}}"


# ------------------------------------------------------------------ Part 5
def part5():
    s = part_head("p5", "Part 5. Transforming a Random Variable", need=120)
    s += [sec("5.1 Adding a constant and multiplying by a constant"),
          P("In Handout 2 we saw what happens to the mean and standard deviation of a <b>data set</b> when we add a "
            "constant to every value or multiply every value by a constant. The same rules hold for random "
            "variables. Changing units (inches to centimeters, \u00b0C to \u00b0F) or working out a profit from a "
            "count are examples."),
          *bullets(["<b>Adding a constant</b> $a$ to $X$ moves the whole distribution: the mean goes up by $a$, but "
                    "the spread does not change.",
                    "<b>Multiplying</b> $X$ by a constant $b$ stretches the distribution: the mean and the standard "
                    "deviation are both multiplied by $b$ (the standard deviation by $|b|$, since it cannot be "
                    "negative)."]),
          box("Linear transformation of a random variable", [
              "If $Y = a + bX$, then",
              disp("\\mu_Y = a + b\\mu_X \\qquad\\qquad \\sigma_Y = |b| \\, \\sigma_X "
                   "\\qquad\\qquad \\sigma_Y^2 = b^2 \\sigma_X^2", size=12),
              "The <b>shape</b> of the distribution does not change (if $b$ is negative, the histogram is flipped "
              "left to right). The constant $a$ affects the mean but <b>not</b> the standard deviation."], "key")]
    s += example("5.1", "From passengers to profit", [
        "A boat company runs a harbor tour. The number of passengers $X$ on a randomly chosen tour has this "
        "distribution:",
        dtable([2, 3, 4, 5, 6], ["0.10", "0.20", "0.35", "0.25", "0.10"], xlab="Passengers $x$",
               caption_text="Number of passengers on a harbor tour.", key="t_tours"),
        "The mean is $\\mu_X$ = 4.05 and the standard deviation is $\\sigma_X$ \u2248 1.1169 (check with "
        f"{C('1-Var Stats L1, L2')}). The company charges \\$40 per passenger, and each tour costs \\$90 to run. "
        "Find the mean and standard deviation of (a) the money $R$ collected on a tour and (b) the profit "
        "$V$ = 40$X$ \u2212 90."], [
        labeled("(a)", "$R$ = 40$X$. $\\mu_R$ = 40(4.05) = <b>\\$162</b> and $\\sigma_R$ = 40(1.1169) "
                "\u2248 <b>\\$44.68</b>."),
        labeled("(b)", "$\\mu_V$ = 40(4.05) \u2212 90 = 162 \u2212 90 = <b>\\$72</b>. Subtracting \\$90 does not "
                "change the spread, so $\\sigma_V$ = $\\sigma_R$ \u2248 <b>\\$44.68</b>."),
        P("<b>Interpretation:</b> over many tours, the company makes an average profit of \\$72 per tour, and the "
          "profit on a tour typically differs from \\$72 by about \\$44.68. Figure [[f_tours]] shows that the "
          "shape stays the same.", step),
        figure(F("tours"), "The distributions of X and V = 40X \u2212 90 have the same shape.",
               width=TEXT_W * 0.72, key="f_tours")], max_blank=320)
    s += example("5.2", "Changing units", [
        "In April, the daily high temperature $C$ in a city (in \u00b0C) is approximately normal with mean 20 and "
        "standard deviation 3. Find the mean and standard deviation in \u00b0F, using $F$ = 32 + 1.8$C$."], [
        side([P("Here $a$ = 32 and $b$ = 1.8.", step),
              P("$\\mu_F$ = 32 + 1.8(20) = <b>68 \u00b0F</b>", step),
              P("$\\sigma_F$ = 1.8(3) = <b>5.4 \u00b0F</b>", step),
              P("Adding 32 does not change the standard deviation. Figure [[f_temps]] shows that changing units "
                "only relabels the axis: the shape stays normal.", step)],
             [figure(F("temps"), "The same distribution in \u00b0C (bottom scale) and \u00b0F (top scale).",
                     width=TEXT_W * 0.44, key="f_temps")], TEXT_W * 0.54)])
    s += checkpoint(5, [
        ("5.1", "A random variable $X$ has mean $\\mu_X$ = 10 and standard deviation $\\sigma_X$ = 2. Find the mean "
                "and standard deviation of:",
         ["$X + 5$", "$3X$", "$4 - 2X$", f"{fr('X - 10', 2)}"]),
        ("5.2", "Lengths $L$ of bolts from a machine have mean 12.5 inches and standard deviation 0.4 inches.",
         ["Find the mean and standard deviation in centimeters (1 inch = 2.54 cm).",
          "If the distribution of $L$ is skewed right, what is the shape of the distribution in centimeters?"]),
        ("5.3", "A scholarship gives each student \\$200 plus \\$500 for each grade point. Let $S$ = 200 + 500$Y$, "
                "where $Y$ is the grade points in Table [[t_grades]] ($\\mu_Y$ = 2.55, $\\sigma_Y$ \u2248 1.0712). "
                "Find the mean and standard deviation of $S$."),
        ("5.4", "In Table [[t_coins]], $X$ = the number of heads in 3 tosses, with $\\mu_X$ = 1.5 and "
                "$\\sigma_X$ \u2248 0.866. In a game you pay \\$4 to play and get \\$5 for each head. Let "
                "$W$ = 5$X$ \u2212 4 be your net winnings. Find $\\mu_W$ and $\\sigma_W$. Is the game fair?"),
        ("5.5", "Daily high temperatures $F$ in a town have mean 59 \u00b0F and standard deviation 9 \u00b0F.",
         [f"Find the mean and standard deviation in \u00b0C, using $C$ = {fr(5, 9)}($F$ \u2212 32).",
          f"A student says the standard deviation in \u00b0C is {fr(5, 9)}(9 \u2212 32). Explain the mistake."])])
    return s


# ------------------------------------------------------------------ Part 6
def part6():
    s = part_head("p6", "Part 6. Combining Random Variables")
    s += [sec("6.1 Means of sums and differences"),
          P("Many quantities are sums or differences of random variables: the total time of a trip with two parts, "
            "the total weight of a package and its box, or the difference between two runners\u2019 times."),
          box("Mean of a sum or difference", [
              "For any two random variables $X$ and $Y$:",
              disp("\\mu_{X+Y} = \\mu_X + \\mu_Y \\qquad\\qquad \\mu_{X-Y} = \\mu_X - \\mu_Y", size=12),
              "Means add and subtract just as you would expect."], "key"),
          sec("6.2 Variances add (for independent random variables)"),
          P("Spread works differently. Two random variables are <b>independent</b> if knowing the value of one does "
            "not change the probabilities for the other (Handout 5). The next example shows what happens to the spread when we add.")]
    s += example("6.1", "Why variances add", [
        "Toss a dime and a nickel. Let $X$ = the number of heads on the dime (0 or 1) and $Y$ = the number on the "
        "nickel. Show that the variance of $X + Y$ equals $\\sigma_X^2 + \\sigma_Y^2$, but the standard deviation "
        "does not equal $\\sigma_X + \\sigma_Y$."], [
        P("$X$ is 0 or 1, each with probability 0.5, so $\\mu_X$ = 0.5 and "
          "$\\sigma_X^2 = (0 - 0.5)^2(0.5) + (1 - 0.5)^2(0.5)$ = 0.25. The same holds for $Y$.",
          step),
        P("$X + Y$ is the total number of heads: 0, 1 or 2 with probabilities 0.25, 0.5, 0.25. Its mean is 1, and",
          step),
        disp("\\sigma_{X+Y}^2 = (0-1)^2(0.25) + (1-1)^2(0.5) + (2-1)^2(0.25) = 0.5", size=11.5),
        P("This equals 0.25 + 0.25. The standard deviation is $\\sqrt{0.5}$ \u2248 0.7071, but "
          "$\\sigma_X + \\sigma_Y$ = 0.5 + 0.5 = 1. Adding standard deviations gives the wrong answer.", step),
        figure(F("coinsum"), "The variance of the total is the sum of the two variances.", width=TEXT_W * 0.86,
               key="f_coinsum")], max_blank=300)
    s += [
          box("Variance of a sum or difference", [
              "If $X$ and $Y$ are <b>independent</b>:",
              disp("\\sigma_{X+Y}^2 = \\sigma_X^2 + \\sigma_Y^2 \\qquad\\qquad "
                   "\\sigma_{X-Y}^2 = \\sigma_X^2 + \\sigma_Y^2", size=12),
              "So $\\sigma_{X+Y} = \\sigma_{X-Y} = \\sqrt{\\sigma_X^2 + \\sigma_Y^2}$.",
              "* <b>Variances add, standard deviations do not.</b> Always add the variances first, then take the "
              "square root.",
              "* <b>Variances add even for a difference.</b> Subtracting a random variable adds more uncertainty; "
              "it never cancels it.",
              "* These rules need independence. If $X$ and $Y$ are not independent, we cannot use them."], "key")]
    s += example("6.2", "Two tours in one day", [
        "The morning harbor tour has $X$ passengers, with $\\mu_X$ = 4.05 and $\\sigma_X$ \u2248 1.1169 (Example "
        "5.1). The afternoon tour has $Y$ passengers, with $\\mu_Y$ = 3.8 and $\\sigma_Y$ = 1.1. The two tours are "
        "independent. Find the mean and standard deviation of (a) the total $T = X + Y$ and (b) the difference "
        "$D = X - Y$."], [
        labeled("(a)", "$\\mu_T$ = 4.05 + 3.8 = <b>7.85 passengers</b>. "
                "$\\sigma_T^2 = 1.1169^2 + 1.1^2$ = 1.2475 + 1.21 = 2.4575, so "
                "$\\sigma_T = \\sqrt{2.4575}$ \u2248 <b>1.568 passengers</b>."),
        labeled("(b)", "$\\mu_D$ = 4.05 \u2212 3.8 = <b>0.25 passengers</b>. The variances still add, so "
                "$\\sigma_D$ \u2248 <b>1.568 passengers</b>, the same as for the total.")])
    s += [sec("6.3 Combining normal random variables"),
          box("Sums and differences of normal random variables", [
              "If $X$ and $Y$ are independent and each has a <b>normal</b> distribution, then $X + Y$ and "
              "$X - Y$ also have normal distributions. Find the mean and standard deviation with the rules above, "
              "then use the z-table or the calculator as in Handout 2."], "key")]
    s += example("6.3", "Weight of a packed box", [
        "The weight of a bag of chips is approximately normal with mean 300 g and standard deviation 5 g. Its box "
        "has weight approximately normal with mean 40 g and standard deviation 2 g, independent of the chips. Find "
        "the probability that a packed box weighs more than 350 g."], [
        side([P("Let $T$ = chips + box. $\\mu_T$ = 300 + 40 = 340 g and $\\sigma_T = \\sqrt{5^2 + 2^2} = "
                "\\sqrt{29}$ \u2248 5.385 g, and $T$ is normal.", step),
              P("$z = \\dfrac{350 - 340}{5.385}$ \u2248 1.86. <b>Table:</b> 1 \u2212 0.9686 = <b>0.0314</b>. "
                f"<b>Calculator:</b> {C('normalcdf(350, 1E99, 340, 5.385)')} = 0.0317. About 3% of packed boxes "
                "weigh more than 350 g.", step)],
             [figure(F("chips"), "Total weight T.", width=TEXT_W * 0.4, key="f_chips")], TEXT_W * 0.58)],
        max_blank=300)
    s += example("6.4", "Who wins the race?", [
        "Ana\u2019s time $A$ for a 400-meter run is approximately normal with mean 62 s and standard deviation "
        "1.5 s. Bella\u2019s time $B$ is approximately normal with mean 63.5 s and standard deviation 2 s, "
        "independent of Ana\u2019s. Find the probability that Ana wins (has the shorter time)."], [
        side([P("Ana wins when $A < B$, that is, when $D = A - B < 0$.", step),
              P("$\\mu_D$ = 62 \u2212 63.5 = \u22121.5 s and $\\sigma_D = \\sqrt{1.5^2 + 2^2} = \\sqrt{6.25}$ = "
                "2.5 s. $D$ is normal.", step),
              disp("z = \\dfrac{0 - (-1.5)}{2.5} = 0.60", size=11.5),
              P("<b>Table:</b> $P(D < 0)$ = <b>0.7257</b>. <b>Calculator:</b> "
                f"{C('normalcdf(-1E99, 0, -1.5, 2.5)')} = 0.7257. Ana wins about 73% of such races.", step)],
             [figure(F("race"), "The difference D = A \u2212 B.", width=TEXT_W * 0.4, key="f_race")],
             TEXT_W * 0.58)], max_blank=300)
    s += checkpoint(6, [
        ("6.1", "$X$ has mean 20 and standard deviation 3. $Y$ has mean 15 and standard deviation 4. $X$ and $Y$ are "
                "independent.",
         ["Find the mean and standard deviation of $X + Y$.", "Find the mean and standard deviation of $X - Y$.",
          "A student says the standard deviation of $X + Y$ is 3 + 4 = 7. Explain the mistake."]),
        ("6.2", "Leah walks to the bus stop and then rides the bus to school. Her walking time has mean 6 minutes "
                "and standard deviation 1.5 minutes. The bus ride has mean 20 minutes and standard deviation "
                "4 minutes. The two times are independent. Find the mean and standard deviation of her total time."),
        ("6.3", "A bakery makes sourdough loaves and rye loaves. The weights $S$ of sourdough loaves are "
                "approximately normal with mean 820 grams and standard deviation 15 grams. The weights $R$ of rye "
                "loaves are approximately normal with mean 790 grams and standard deviation 20 grams. Choose one "
                "loaf of each kind at random, independently. Find the probability that the rye loaf is heavier than "
                "the sourdough loaf."),
        ("6.4", "At a chili cook-off, each chili gets a taste score $T$ with mean 7 and standard deviation 1, and a "
                "look score $L$ with mean 6 and standard deviation 2. The two scores are independent and "
                "approximately normal. Taste counts more, so the final score is $F = 3T + 2L$.",
         ["Find the mean and standard deviation of $F$.",
          "Find the probability that a chili gets a final score between 30 and 40.",
          "If the rule were $F = 2T + 3L$ instead, would the standard deviation be larger or smaller? Explain."]),
        ("6.5", "Roll a fair six-sided die. Its value $X$ has mean 3.5 and variance "
                f"{fr(35, 12)} \u2248 2.9167.",
         ["Roll two dice independently and let $S = X_1 + X_2$. Find $\\mu_S$ and $\\sigma_S$.",
          "Roll one die and double it: $2X$. Find $\\mu_{2X}$ and $\\sigma_{2X}$.",
          "Both have mean 7. Explain why $2X$ has the larger standard deviation."])])
    return s


# ------------------------------------------------------------------ Part 7
def part7():
    s = part_head("p7", "Part 7. The Binomial Setting and the Binomial Formula")
    s += [sec("7.1 The binomial setting"),
          P("Many chance processes repeat the same trial several times and count how many times something happens: "
            "the number of free throws made in 10 shots, the number of correct guesses on a quiz, the number of "
            "people in a sample who own a pet. We call the outcome we count a <b>success</b> (it does not have "
            "to be a good thing) and the other outcome a <b>failure</b>."),
          figure(F("bins"), "The four conditions of a binomial setting. Remember them as BINS.",
                 width=TEXT_W * 0.98, key="f_bins"),
          box("Binomial random variable", [
              "In a binomial setting (Figure [[f_bins]]), let $X$ = the number of successes in the $n$ trials. Then "
              "$X$ is a <b>binomial random variable</b>, and its distribution is the <b>binomial distribution</b> "
              "with parameters $n$ (the number of trials) and $p$ (the probability of success on each trial). The "
              "possible values of $X$ are 0, 1, 2, ..., $n$."], "key")]
    s += example("7.1", "Binomial or not?", [
        "Is $X$ a binomial random variable? If it is, give $n$ and $p$. If it is not, say which condition fails.",
        "(a) Toss a fair coin 10 times; $X$ = the number of heads. (b) Roll a die until you get a 6; $X$ = the "
        "number of rolls. (c) Deal 5 cards from a shuffled deck; $X$ = the number of hearts. (d) Roll a die 20 "
        "times; $X$ = the number of sixes."], [
        labeled("(a)", "<b>Binomial</b>, $n$ = 10 and $p$ = 0.5. Each toss is heads or not, tosses are "
                "independent, there are 10 tosses, and $P$(heads) = 0.5 each time."),
        labeled("(b)", "<b>Not binomial.</b> The number of trials is not fixed: we keep rolling until a 6. (This is "
                "a geometric setting, Part 10.)"),
        labeled("(c)", f"<b>Not binomial.</b> The cards are dealt without replacement, so the trials are not "
                f"independent: $P$(heart) is {fr(13, 52)} for the first card, but {fr(12, 51)} for the second card "
                "if the first was a heart."),
        labeled("(d)", f"<b>Binomial</b>, $n$ = 20 and $p$ = {fr(1, 6)}.")])
    s += [sec("7.2 Counting arrangements"),
          P("Suppose a student guesses on a 5-question quiz where each question has 4 choices, so the chance of "
            "guessing right is 0.25. What is the probability of exactly 2 correct answers? One way is CCWWW (C = "
            "correct, W = wrong). By the multiplication rule for independent events, this has probability "
            "(0.25)(0.25)(0.75)(0.75)(0.75) = $0.25^2 \\times 0.75^3$. But the 2 correct answers can be in other "
            "places too. Figure [[f_arr]] shows all 10 arrangements."),
          figure(F("arrange"), "The 10 ways to get exactly 2 correct (orange) and 3 wrong answers in 5 questions.",
                 width=TEXT_W * 0.74, key="f_arr"),
          box("Binomial coefficient", [
              f"The number of ways to arrange $k$ successes among $n$ trials is "
              f"${bn('n', 'k')} = \\dfrac{{n!}}{{k! \\, (n-k)!}}$",
              "We read it \u201c$n$ choose $k$.\u201d Here $n!$ (\u201c$n$ factorial\u201d) means "
              "$n \\times (n-1) \\times \\cdots \\times 2 \\times 1$, and 0! = 1.",
              f"Example: ${bn(5, 2)} = \\dfrac{{5!}}{{2! \\, 3!}} = \\dfrac{{120}}{{2 \\times 6}} = 10$. "
              f"<b>Calculator:</b> 5 {C('nCr')} 2 = 10 (MATH, PRB menu)."], "key"),
          box("Binomial probability formula", [
              "If $X$ has a binomial distribution with $n$ trials and success probability $p$, then for "
              "$k$ = 0, 1, 2, ..., $n$:",
              disp(f"P(X = k) = {bn('n', 'k')} \\, p^k \\, (1-p)^{{n-k}}", size=13),
              f"In words: (number of arrangements) \u00d7 (probability of one arrangement)."], "key")]
    s += example("7.2", "Guessing on a quiz", [
        "A student guesses on all 5 questions of a multiple-choice quiz (4 choices each). Let $X$ = the number "
        "correct. Find (a) $P(X = 2)$, (b) $P(X = 0)$ and (c) $P(X \\geq 1)$."], [
        P("$X$ is binomial with $n$ = 5 and $p$ = 0.25.", step),
        labeled("(a)", f"$P(X = 2) = {bn(5, 2)}(0.25)^2(0.75)^3$ = 10(0.0625)(0.421875) \u2248 <b>0.2637</b>."),
        labeled("(b)", f"$P(X = 0) = {bn(5, 0)}(0.25)^0(0.75)^5$ = 1(1)(0.2373) \u2248 <b>0.2373</b>."),
        labeled("(c)", "Use the complement: $P(X \\geq 1)$ = 1 \u2212 $P(X = 0)$ = 1 \u2212 0.2373 = "
                "<b>0.7627</b>.")])
    s += checkpoint(7, [
        ("7.1", "Is $X$ binomial? If yes, give $n$ and $p$. If no, name the condition that fails.",
         ["A basketball player who makes 80% of her free throws shoots 10 free throws (independent shots); "
          "$X$ = the number made.",
          "A class has 20 students, 8 of them boys. Choose 3 students at random; $X$ = the number of boys.",
          "Draw a card from a deck, note whether it is an ace, and put it back. Repeat until you get an ace; "
          "$X$ = the number of draws.",
          "Choose 50 adults at random from a large city where 30% own a bike; $X$ = the number who own a bike."]),
        ("7.2", "Find each value by hand and check with your calculator.",
         [f"${bn(4, 2)}$ (list the arrangements of SSFF)", f"${bn(6, 1)}$", f"${bn(10, 3)}$", f"${bn(7, 0)}$",
          f"${bn(8, 5)}$"]),
        ("7.3", "$X$ is binomial with $n$ = 6 and $p$ = 0.3. Use the formula to find:",
         ["$P(X = 0)$", "$P(X = 2)$"]),
        ("7.4", "About 10% of people are left-handed. Choose 8 people at random. Let $X$ = the number who are "
                "left-handed.",
         ["Find $P(X = 0)$.", "Find $P(X = 1)$.", "Find $P(X \\leq 1)$."]),
        ("7.5", "A seed has a 0.85 chance to sprout, and seeds sprout independently. You plant 5 seeds. Find the "
                "probability that at least 4 of them sprout.")])
    return s
