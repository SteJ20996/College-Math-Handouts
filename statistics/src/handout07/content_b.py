"""Parts 4-6 of Statistics Handout 7."""
from content_a import *


def steps_box():
    return box("Normal calculation in four steps", [
        "* <b>State</b> the distribution: name the statistic, check the conditions, and give its mean and standard "
        "deviation.",
        "* <b>Draw</b> a normal curve, label the mean, and shade the area you want.",
        "* <b>Standardize</b>: $z = \\dfrac{\\mathrm{statistic} - \\mathrm{mean}}{\\mathrm{standard\\ deviation}}$, "
        "and use the z-table. Or use the calculator: "
        f"{C('normalcdf(lower, upper, mean, SD)')}.",
        "* <b>Answer</b> the question in context."], "green")


# ------------------------------------------------------------------ Part 4
def part4():
    s = part_head("p4", "Part 4. The Sampling Distribution of a Sample Proportion")
    s += [sec("4.1 Center and spread of $\\hat{p}$"),
          P("Take a simple random sample of size $n$ from a population in which a proportion $p$ have some "
            "property (a \u201csuccess\u201d). The sample proportion is"),
          disp(f"\\hat{{p}} = \\dfrac{{\\mathrm{{number\\ of\\ successes\\ in\\ the\\ sample}}}}{{n}} = "
               f"\\dfrac{{X}}{{n}}", size=12),
          P("In Handout 6 we saw that the count $X$ is (about) binomial with mean $np$ and standard deviation "
            "$\\sqrt{np(1-p)}$. Dividing by $n$ divides the mean and the standard deviation by $n$:"),
          disp("\\mu_{\\hat{p}} = \\dfrac{np}{n} = p \\qquad \\sigma_{\\hat{p}} = "
               "\\dfrac{\\sqrt{np(1-p)}}{n} = \\sqrt{\\dfrac{p(1-p)}{n}}", size=12),
          box("Sampling distribution of a sample proportion $\\hat{p}$", [
              "* <b>Center:</b> $\\mu_{\\hat{p}} = p$. So $\\hat{p}$ is an unbiased estimator of $p$.",
              "* <b>Spread:</b> $\\sigma_{\\hat{p}} = \\sqrt{\\dfrac{p(1-p)}{n}}$, as long as the "
              "<b>10% condition</b> holds: $n \\leq 0.10N$ (the sample is at most 10% of the population).",
              "* <b>Shape:</b> approximately normal when the <b>Large Counts condition</b> holds: "
              "$np \\geq 10$ and $n(1-p) \\geq 10$."], "key"),
          *bullets(["Because $n$ is under a square root, multiplying $n$ by 4 divides $\\sigma_{\\hat{p}}$ by "
                    "$\\sqrt{4}$ = 2. This is the \u201c4 times the sample, half the spread\u201d rule from Part 3.",
                    "The 10% condition matters because we usually sample <b>without replacement</b>. If the sample "
                    "is a large part of the population, the true spread is smaller than the formula says.",
                    "The Large Counts condition says we expect at least 10 successes and at least 10 failures. If "
                    "$p$ is close to 0 or 1 and $n$ is small, the distribution is skewed (Figure [[f_shapes]])."]),
          figure(F("phat_shapes"), "Sampling distribution of $\\hat{p}$ when $p$ = 0.10. With $n$ = 20 the Large Counts "
                 "condition fails and the distribution is skewed right; with $n$ = 200 it is approximately normal.",
                 width=TEXT_W * 0.92, key="f_shapes")]
    s += example("4.1", "Commuting students", [
        "At a large university with 25,000 students, 35% of students commute from home. Take a random sample of "
        "$n$ = 200 students and let $\\hat{p}$ = the proportion who commute. Describe the sampling distribution of "
        "$\\hat{p}$ (shape, center and spread), and interpret the standard deviation."], [
        labeled("Center.", "$\\mu_{\\hat{p}} = p$ = <b>0.35</b>."),
        labeled("Spread.", "10% condition: 200 \u2264 0.10(25,000) = 2,500. \u2713 So"),
        disp("\\sigma_{\\hat{p}} = \\sqrt{\\dfrac{0.35(0.65)}{200}} = \\sqrt{0.0011375} \\approx 0.0337", size=11.5),
        labeled("Shape.", "Large Counts: $np$ = 200(0.35) = 70 \u2265 10 and $n(1-p)$ = 200(0.65) = 130 \u2265 10. "
                "\u2713 So the sampling distribution of $\\hat{p}$ is <b>approximately normal</b>."),
        labeled("Interpretation.", "In many random samples of 200 students, the sample proportion who commute "
                "typically differs from the true proportion 0.35 by about <b>0.034</b>.")])
    s += example("4.2", "When the normal shape fails", [
        "A factory knows that 4% of its computer chips are defective. An inspector takes a random sample of 100 "
        "chips from a day\u2019s production of 20,000 chips. Can we use a normal distribution for $\\hat{p}$?"], [
        side([labeled("Check.", "10%: 100 \u2264 2,000. \u2713 Large Counts: $np$ = 100(0.04) = <b>4</b>, which is "
                      "less than 10. \u2717"),
              P("We expect only 4 defective chips, so $\\hat{p}$ cannot go much below 0.04 but can go well above "
                "it. The sampling distribution is <b>skewed right</b> (Figure [[f_chips]]), so a normal "
                "distribution is <b>not</b> a good model. We still know $\\mu_{\\hat{p}}$ = 0.04 and "
                "$\\sigma_{\\hat{p}} = \\sqrt{0.04(0.96)/100}$ \u2248 0.0196; only the normal shape fails.", step)],
             [figure(F("chips42"), "Exact sampling distribution of $\\hat{p}$ for $n$ = 100, $p$ = 0.04.",
                     width=TEXT_W * 0.42, key="f_chips")], TEXT_W * 0.56)])
    s += checkpoint(4, [
        ("4.1", "At a high school with 3,000 students, 70% of students play a sport. Take a random sample of 50 "
                "students.",
         ["Find the mean of the sampling distribution of $\\hat{p}$.",
          "Check the 10% condition and find the standard deviation of $\\hat{p}$.",
          "Check the Large Counts condition. What is the shape of the sampling distribution?"]),
        ("4.2", "In which of these settings is the sampling distribution of $\\hat{p}$ approximately normal? Show "
                "the Large Counts check for each.",
         ["$n$ = 40, $p$ = 0.2", "$n$ = 100, $p$ = 0.15", "$n$ = 500, $p$ = 0.01", "$n$ = 30, $p$ = 0.5"]),
        ("4.3", "A student takes a random sample of 150 students from a school of 1,200 students. Can she use "
                "$\\sqrt{p(1-p)/n}$ for the standard deviation of $\\hat{p}$? If not, is the true standard deviation "
                "larger or smaller than the formula gives?"),
        ("4.4", "Suppose $p$ = 0.5. How large must a random sample be so that $\\sigma_{\\hat{p}}$ = 0.02?"),
        ("4.5", "Take random samples of size $n$ = 100.",
         ["Find $\\sigma_{\\hat{p}}$ when $p$ = 0.5 and when $p$ = 0.1.",
          "For a fixed $n$, which value of $p$ gives the largest standard deviation? (Hint: try a few values of "
          "$p(1-p)$.)"])])
    return s


# ------------------------------------------------------------------ Part 5
def part5():
    s = part_head("p5", "Part 5. Normal Calculations with a Sample Proportion")
    s += [P("When the Large Counts condition holds, we can find probabilities about $\\hat{p}$ with a normal "
            "distribution, exactly as in Handout 2."),
          steps_box()]
    s += example("5.1", "How likely is a low sample proportion?", [
        "Use the commuting students in Example 4.1 ($p$ = 0.35, $n$ = 200). Find the probability that 30% or fewer "
        "of the students in the sample commute."], [
        side([labeled("State.", "We want $P(\\hat{p} \\leq 0.30)$. From Example 4.1, $\\hat{p}$ is approximately "
                      "normal with mean 0.35 and standard deviation 0.0337."),
              labeled("Draw.", "Figure [[f_ex51]]: shade the area to the left of 0.30.")],
             [figure(F("ex51"), "$P(\\hat{p} \\leq 0.30)$.", width=TEXT_W * 0.4, key="f_ex51")], TEXT_W * 0.58),
        labeled("Standardize.", f"$z$ = {fr('0.30 - 0.35', '0.0337')} \u2248 \u22121.48. From the table, "
                "$P(Z \\leq {-}1.48)$ = <b>0.0694</b>."),
        P(f"Calculator: {zcalc('-1E99', '0.30', '0.35', '0.0337')} = <b>0.0689</b>.", step),
        labeled("Answer.", "There is about a <b>7% chance</b> that 30% or fewer of the 200 students in the sample "
                "commute.")])
    s += example("5.2", "Is a claim believable?", [
        "A politician says that 60% of the voters in a large state support a new law. A newspaper asks a random "
        "sample of 500 voters, and only 55% of them support the law. If the politician is right, how likely is a "
        "sample result of 55% or lower? What does this suggest?"], [
        labeled("State.", "Assume $p$ = 0.60. 10%: 500 is far less than 10% of all voters in a large state. "
                "\u2713 Large Counts: 500(0.60) = 300 and 500(0.40) = 200, both \u2265 10. \u2713 So $\\hat{p}$ is "
                "approximately normal with mean 0.60 and"),
        disp("\\sigma_{\\hat{p}} = \\sqrt{\\dfrac{0.60(0.40)}{500}} = \\sqrt{0.00048} \\approx 0.0219", size=11.5),
        side([labeled("Standardize.", f"Shade the left tail (Figure [[f_ex52]]). $z$ = {fr('0.55 - 0.60', '0.0219')} \u2248 \u22122.28. Table: "
                      "$P(Z \\leq {-}2.28)$ = <b>0.0113</b>. Calculator: "
                      f"{zcalc('-1E99', '0.55', '0.60', '0.0219')} = <b>0.0112</b>."),
              labeled("Answer.", "If 60% of all voters supported the law, only about 1 sample in 100 would give "
                      "55% or less. This is very unlikely, so the poll gives <b>strong evidence</b> that fewer than "
                      "60% of voters support the law. (In Handout 8 we turn this reasoning into a formal method.)")],
             [figure(F("ex52"), "$P(\\hat{p} \\leq 0.55)$ if $p$ = 0.60.", width=TEXT_W * 0.4, key="f_ex52")],
             TEXT_W * 0.58)])
    s += checkpoint(5, [
        ("5.1", "Toss a fair coin 100 times. Find the probability that the sample proportion of heads is 0.60 or "
                "more. (First check the Large Counts condition.)"),
        ("5.2", "Use Problem 4.1 ($p$ = 0.70, $n$ = 50). Find the probability that less than 60% of the students "
                "in the sample play a sport."),
        ("5.3", "About 12% of people are left-handed. In a random sample of 400 people from a large city, find the "
                "probability that between 10% and 14% of the sample are left-handed."),
        ("5.4", "A large school district says that 85% of its students graduate on time. A reporter takes a random "
                "sample of 120 students from the district and finds that 94 graduated on time.",
         ["Find $\\hat{p}$ and check the conditions for a normal calculation.",
          "If the district\u2019s claim is true, find the probability of a sample proportion as low as or lower "
          "than this one.",
          "Does the sample give good reason to doubt the claim? Explain."]),
        ("5.5", "Use Example 4.1 ($p$ = 0.35, $n$ = 200). Find the value of $\\hat{p}$ such that 90% of all random "
                "samples have a sample proportion below it. (Hint: use the z-table backward or "
                f"{C('invNorm(area, mean, SD)')}.)")])
    return s


# ------------------------------------------------------------------ Part 6
def part6():
    s = part_head("p6", "Part 6. The Sampling Distribution of a Sample Mean", need=130)
    s += [P("Now the variable is quantitative, and the statistic is the sample mean $\\bar{x}$. Averages are less "
            "variable than single values: one very tall person can be in a sample, but the mean of 25 people is "
            "rarely very far from the population mean."),
          box("Sampling distribution of a sample mean $\\bar{x}$", [
              "Take a simple random sample of size $n$ from a population with mean $\\mu$ and standard deviation "
              "$\\sigma$.",
              "* <b>Center:</b> $\\mu_{\\bar{x}} = \\mu$. So $\\bar{x}$ is an unbiased estimator of $\\mu$.",
              "* <b>Spread:</b> $\\sigma_{\\bar{x}} = \\dfrac{\\sigma}{\\sqrt{n}}$, as long as the 10% condition "
              "$n \\leq 0.10N$ holds.",
              "* <b>Shape:</b> if the <b>population is normal</b>, then the sampling distribution of $\\bar{x}$ is "
              "<b>exactly normal</b>, for any sample size $n$."], "key"),
          P("Where does $\\sigma/\\sqrt{n}$ come from? The sum of $n$ independent values has variance "
            "$n\\sigma^2$ (Handout 6, variances add), so it has standard deviation $\\sqrt{n}\\,\\sigma$. The mean is "
            "the sum divided by $n$, so its standard deviation is $\\sqrt{n}\\,\\sigma/n = \\sigma/\\sqrt{n}$."),
          P("Figure [[f_xbar]] shows the heights of young women, which are normal with mean 64.5 inches and standard "
            "deviation 2.5 inches. The sampling distributions of $\\bar{x}$ for $n$ = 4 and $n$ = 25 are also "
            "normal with the same center, but they are 2 and 5 times narrower."),
          figure(F("xbar_normal"), "Population of heights and the sampling distributions of $\\bar{x}$ for $n$ = 4 and "
                 "$n$ = 25.", width=TEXT_W * 0.74, key="f_xbar")]
    s += example("6.1", "One woman or the mean of ten?", [
        "Heights of young women are normal with $\\mu$ = 64.5 inches and $\\sigma$ = 2.5 inches. (a) Find the "
        "probability that one randomly chosen young woman is taller than 66 inches. (b) Find the probability that "
        "the mean height of a random sample of 10 young women is more than 66 inches."], [
        labeled("(a)", f"$z$ = {fr('66 - 64.5', '2.5')} = 0.60. $P(X > 66) = P(Z > 0.60)$ = 1 \u2212 0.7257 = "
                f"<b>0.2743</b>. Calculator: {zcalc('66', '1E99', '64.5', '2.5')} = 0.2743."),
        labeled("(b)", "The population is normal, so $\\bar{x}$ is exactly normal with mean 64.5 and "),
        disp("\\sigma_{\\bar{x}} = \\dfrac{2.5}{\\sqrt{10}} \\approx 0.7906", size=11.5),
        P(f"$z$ = {fr('66 - 64.5', '0.7906')} \u2248 1.90. Table: $P(Z > 1.90)$ = 1 \u2212 0.9713 = <b>0.0287</b>. "
          f"Calculator: {zcalc('66', '1E99', '64.5', '0.7906')} = <b>0.0289</b>.", step),
        figure(F("heights61"), "The same value 66 is much less likely for a mean of 10 than for one person.",
               width=TEXT_W * 0.62, key="f_h61"),
        P("About 27% of single women are taller than 66 inches, but only about 3% of samples of 10 women have a "
          "mean above 66 inches (Figure [[f_h61]]). Means are less variable than single values.", step)],
        max_blank=330)
    s += example("6.2", "Quality control", [
        "A machine fills bottles. The amounts are normal with mean 12.1 ounces and standard deviation 0.15 ounce "
        "when the machine works properly. Every hour a worker measures a random sample of 5 bottles, and the machine "
        "is stopped if $\\bar{x}$ is below 12.0 ounces. If the machine is working properly, what is the probability "
        "that it is stopped anyway?"], [
        side([labeled("State.", "The population is normal, so $\\bar{x}$ is normal with mean 12.1 and "
                      f"$\\sigma_{{\\bar{{x}}}}$ = {fr('0.15', '\\sqrt{5}')} \u2248 0.0671."),
              labeled("Standardize.", f"Shade the left tail (Figure [[f_ex62]]). $z$ = {fr('12.0 - 12.1', '0.0671')} \u2248 \u22121.49. Table: "
                      "$P(Z < {-}1.49)$ = <b>0.0681</b>. Calculator: "
                      f"{zcalc('-1E99', '12.0', '12.1', '0.0671')} = <b>0.0681</b>."),
              labeled("Answer.", "About <b>7%</b> of the hourly checks would stop a machine that is working "
                      "properly.")],
             [figure(F("ex62"), "$P(\\bar{x} < 12.0)$.", width=TEXT_W * 0.4, key="f_ex62")], TEXT_W * 0.58)])
    s += checkpoint(6, [
        ("6.1", "A population has mean $\\mu$ = 80 and standard deviation $\\sigma$ = 12. Find the mean and "
                "standard deviation of $\\bar{x}$ for random samples of size 36."),
        ("6.2", "A population has standard deviation $\\sigma$ = 20.",
         ["What sample size makes $\\sigma_{\\bar{x}}$ = 5?",
          "What sample size cuts that standard deviation in half, to 2.5?"]),
        ("6.3", "Scores on a test are normal with mean 500 and standard deviation 100. Find the probability that the "
                "mean score of a random sample of 25 students is more than 530."),
        ("6.4", "The life of a type of battery is normal with mean 40 hours and standard deviation 5 hours.",
         ["Find the probability that one battery lasts less than 38 hours.",
          "Find the probability that the mean life of a random sample of 8 batteries is less than 38 hours.",
          "Explain why the answers to (a) and (b) are different."]),
        ("6.5", "Juice cartons have amounts that are normal with mean 250 ml and standard deviation 4 ml. A "
                "random sample of 9 cartons is checked. Find the value $c$ such that only 5% of such samples have "
                "a mean below $c$.")])
    return s
