"""Parts 7-9 of Statistics Handout 7."""
from content_b import *


# ------------------------------------------------------------------ Part 7
def part7():
    s = part_head("p7", "Part 7. The Central Limit Theorem")
    s += [P("What if the population is <b>not</b> normal? Many populations are skewed: incomes, waiting times, "
            "house prices. Figure [[f_clt]] shows a simulation. The population (call lengths with mean 4 minutes) is "
            "strongly skewed right. As the sample size grows, the sampling distribution of $\\bar{x}$ becomes less "
            "skewed and closer and closer to a normal curve (in red)."),
          figure(F("clt"), "Simulated sampling distributions of $\\bar{x}$ from a strongly skewed population. By "
                 "$n$ = 30 the shape is very close to normal.", width=TEXT_W, key="f_clt"),
          box("The central limit theorem (CLT)", [
              "When $n$ is large, the sampling distribution of the sample mean $\\bar{x}$ is <b>approximately "
              "normal</b>, whatever the shape of the population.",
              "The mean is still $\\mu$ and the standard deviation is still $\\sigma/\\sqrt{n}$; the CLT is about the "
              "<b>shape</b>."], "key"),
          box("Normal/Large Sample condition for $\\bar{x}$", [
              "We may use a normal distribution for $\\bar{x}$ if <b>either</b>",
              "* the population distribution is normal (any $n$), <b>or</b>",
              "* the sample size is large: $n \\geq 30$ (a common rule of thumb).",
              "If the population is not normal (or its shape is unknown) and $n$ < 30, we cannot use a normal "
              "distribution for $\\bar{x}$. A very skewed population or one with outliers may need even more than "
              "30."], "green"),
          P("A common mistake: the CLT does <b>not</b> say that a large sample makes the <b>data</b> normal. The "
            "data in a sample look like the population, skewed or not. It is the distribution of the <b>sample "
            "mean</b> that becomes normal."),
          P("Totals: the CLT also lets us work with a total $T = n\\bar{x}$. A question about a total is a question "
            "about the mean: $T > t$ is the same as $\\bar{x} > t/n$ (Example 7.2).")]
    s += example("7.1", "Help line calls", [
        "The lengths of calls to a help line are strongly skewed right, with mean $\\mu$ = 4 minutes and standard "
        "deviation $\\sigma$ = 4 minutes. (a) Can we find the probability that one call lasts more than 5 minutes "
        "with a normal distribution? (b) Find the probability that the mean length of a random sample of 50 calls "
        "is more than 5 minutes."], [
        labeled("(a)", "<b>No.</b> The population is strongly skewed, not normal, so a normal model for a single "
                "call would give a wrong answer."),
        side([labeled("(b)", "10%: 50 is far less than 10% of all calls. \u2713 $n$ = 50 \u2265 30, so by the CLT "
                      "$\\bar{x}$ is approximately normal with mean 4 and "
                      f"$\\sigma_{{\\bar{{x}}}}$ = {fr(4, '\\sqrt{50}')} \u2248 0.5657."),
              P(f"Shade the right tail (Figure [[f_ex71]]). $z$ = {fr('5 - 4', '0.5657')} \u2248 1.77. Table: $P(Z > 1.77)$ = 1 \u2212 0.9616 = "
                f"<b>0.0384</b>. Calculator: {zcalc('5', '1E99', '4', '0.5657')} = <b>0.0386</b>.", step),
              P("Only about 4% of random samples of 50 calls have a mean longer than 5 minutes.", step)],
             [figure(F("ex71"), "$P(\\bar{x} > 5)$.", width=TEXT_W * 0.4, key="f_ex71")], TEXT_W * 0.58)])
    s += example("7.2", "Will the ferry be overloaded?", [
        "A ferry carries 40 cars. The weights of cars that use the ferry are skewed right with mean 3,300 pounds "
        "and standard deviation 600 pounds. The ferry\u2019s safe load for the cars is 140,000 pounds. Assume the "
        "40 cars are a random sample of all cars. Find the probability that the total weight of the 40 cars is more "
        "than 140,000 pounds."], [
        labeled("Change to a mean.", f"Total > 140,000 is the same as $\\bar{{x}}$ > {fr('140{,}000', 40)} = "
                "3,500 pounds."),
        side([labeled("State.", "$n$ = 40 \u2265 30, so by the CLT $\\bar{x}$ is approximately normal with mean "
                      f"3,300 and $\\sigma_{{\\bar{{x}}}}$ = {fr(600, '\\sqrt{40}')} \u2248 94.87."),
              labeled("Standardize.", f"Shade the right tail (Figure [[f_ex72]]). $z$ = {fr('3500 - 3300', '94.87')} \u2248 2.11. Table: $P(Z > 2.11)$ = "
                      "1 \u2212 0.9826 = <b>0.0174</b>. Calculator: "
                      f"{zcalc('3500', '1E99', '3300', '94.87')} = <b>0.0175</b>."),
              labeled("Answer.", "There is less than a 2% chance that 40 randomly chosen cars weigh more than "
                      "140,000 pounds in total.")],
             [figure(F("ex72"), "$P(\\bar{x} > 3{,}500)$.", width=TEXT_W * 0.4, key="f_ex72")], TEXT_W * 0.58)])
    s += checkpoint(7, [
        ("7.1", "Can we use a normal distribution for $\\bar{x}$ in each case? Explain.",
         ["The population is normal and $n$ = 5.",
          "The population is strongly skewed and $n$ = 8.",
          "The shape of the population is unknown and $n$ = 60.",
          "The shape of the population is unknown, $n$ = 12, and a dotplot of the sample is strongly skewed."]),
        ("7.2", "The number of people in a household in a large city has mean 2.6 and standard deviation 1.4, and "
                "the distribution is skewed right. Describe the shape, center and spread of the sampling "
                "distribution of $\\bar{x}$ for random samples of 100 households."),
        ("7.3", "A student says: \u201cBy the central limit theorem, if I take a sample of 100 people, the 100 "
                "incomes in my sample will be approximately normal.\u201d Explain the mistake."),
        ("7.4", "Restaurant bills at a busy restaurant are skewed right with mean \\$32 and standard deviation \\$18. "
                "Find the probability that the mean of a random sample of 45 bills is more than \\$35."),
        ("7.5", "Checked bags on an airline have weights with mean 42 pounds and standard deviation 10 pounds. A "
                "plane carries 160 bags, which we treat as a random sample. Find the probability that the total "
                "weight of the bags is more than 7,000 pounds.")])
    return s


# ------------------------------------------------------------------ Part 8
def part8():
    s = part_head("p8", "Part 8. The Difference of Two Sample Proportions")
    s += [P("Often we compare two groups: two schools, two treatments, two cities. Take independent random samples "
            "of sizes $n_1$ and $n_2$ from two populations with proportions $p_1$ and $p_2$. The statistic "
            "$\\hat{p}_1 - \\hat{p}_2$ estimates the difference $p_1 - p_2$."),
          box("Sampling distribution of $\\hat{p}_1 - \\hat{p}_2$", [
              "* <b>Center:</b> $\\mu_{\\hat{p}_1 - \\hat{p}_2} = p_1 - p_2$.",
              "* <b>Spread:</b> $\\sigma_{\\hat{p}_1 - \\hat{p}_2} = \\sqrt{\\dfrac{p_1(1-p_1)}{n_1} + "
              "\\dfrac{p_2(1-p_2)}{n_2}}$, when the samples are independent and the 10% condition holds for "
              "<b>both</b> samples.",
              "* <b>Shape:</b> approximately normal when all four counts $n_1p_1$, $n_1(1-p_1)$, $n_2p_2$, "
              "$n_2(1-p_2)$ are at least 10."], "key"),
          P("The spread formula comes from Handout 6: for independent random variables, <b>variances add</b>, even "
            "for a difference. So we add the two variances $p(1-p)/n$ and then take the square root. Never subtract "
            "the variances. Figure [[f_dprop]] shows this with the numbers of Example 8.1."),
          figure(F("diff_props"), "The difference is more spread out than either sample proportion.", width=TEXT_W * 0.8, key="f_dprop")]
    s += example("8.1", "Comparing two states", [
        "In State A, 52% of adults support a new tax for parks; in State B, 44% do. A poll takes independent random "
        "samples of 300 adults in State A and 250 adults in State B. Find the probability that the sample "
        "proportion in State A is <b>less</b> than the sample proportion in State B."], [
        labeled("Center.", "$\\mu$ = 0.52 \u2212 0.44 = <b>0.08</b>."),
        labeled("Spread.", "Both samples are far less than 10% of the adults in a state. \u2713"),
        disp("\\sigma = \\sqrt{\\dfrac{0.52(0.48)}{300} + \\dfrac{0.44(0.56)}{250}} = \\sqrt{0.000832 + 0.0009856} "
             "\\approx 0.0426", size=11),
        side([labeled("Shape.", "300(0.52) = 156, 300(0.48) = 144, 250(0.44) = 110, 250(0.56) = 140; all \u2265 10. "
                      "\u2713 Approximately normal."),
              labeled("Probability.", "\u201cA less than B\u201d means $\\hat{p}_A - \\hat{p}_B < 0$ (Figure [[f_ex81]]). "
                      f"$z$ = {fr('0 - 0.08', '0.0426')} \u2248 \u22121.88. Table: <b>0.0301</b>. Calculator: "
                      f"{zcalc('-1E99', '0', '0.08', '0.0426')} = <b>0.0302</b>."),
              labeled("Answer.", "There is only about a 3% chance that the poll shows less support in State A, even "
                      "though support there is really 8 points higher.")],
             [figure(F("ex81"), "$P(\\hat{p}_A - \\hat{p}_B < 0)$.", width=TEXT_W * 0.4, key="f_ex81")],
             TEXT_W * 0.58)])
    s += checkpoint(8, [
        ("8.1", "Population 1 has $p_1$ = 0.6 and population 2 has $p_2$ = 0.5. Independent random samples of "
                "$n_1$ = 100 and $n_2$ = 100 are taken from two large populations. Find the mean and standard "
                "deviation of $\\hat{p}_1 - \\hat{p}_2$ and check that its shape is approximately normal."),
        ("8.2", "Samples of $n_1$ = 50 with $p_1$ = 0.9 and $n_2$ = 80 with $p_2$ = 0.7 are taken. Is the "
                "sampling distribution of $\\hat{p}_1 - \\hat{p}_2$ approximately normal? Explain."),
        ("8.3", "Machine 1 makes 5% defective parts and Machine 2 makes 3% defective parts. An inspector takes "
                "independent random samples of 400 parts from each machine\u2019s large output. Find the probability "
                "that the sample from Machine 1 has a proportion of defective parts that is <b>no larger</b> than "
                "Machine 2\u2019s."),
        ("8.4", "Suppose two large high schools have the <b>same</b> proportion of students who bike to school, "
                "$p_1 = p_2$ = 0.4. Independent random samples of 150 students are taken at each school.",
         ["Find the mean and standard deviation of $\\hat{p}_1 - \\hat{p}_2$.",
          "Find the probability that $\\hat{p}_1 - \\hat{p}_2$ is 0.12 or more.",
          "A study finds $\\hat{p}_1 - \\hat{p}_2$ = 0.12. Does this suggest the two schools really differ? "
          "Explain."])])
    return s


# ------------------------------------------------------------------ Part 9
def part9():
    s = part_head("p9", "Part 9. The Difference of Two Sample Means")
    s += [P("For a quantitative variable we compare two groups with $\\bar{x}_1 - \\bar{x}_2$, which estimates "
            "$\\mu_1 - \\mu_2$. The rules are the same as in Part 8: means subtract and variances add."),
          box("Sampling distribution of $\\bar{x}_1 - \\bar{x}_2$", [
              "Take independent random samples of sizes $n_1$ and $n_2$ from populations with means $\\mu_1$, "
              "$\\mu_2$ and standard deviations $\\sigma_1$, $\\sigma_2$.",
              "* <b>Center:</b> $\\mu_{\\bar{x}_1 - \\bar{x}_2} = \\mu_1 - \\mu_2$.",
              "* <b>Spread:</b> $\\sigma_{\\bar{x}_1 - \\bar{x}_2} = \\sqrt{\\dfrac{\\sigma_1^2}{n_1} + "
              "\\dfrac{\\sigma_2^2}{n_2}}$, when the 10% condition holds for both samples.",
              "* <b>Shape:</b> normal if both populations are normal; approximately normal if both samples are "
              "large: $n_1 \\geq 30$ and $n_2 \\geq 30$."], "key"),
          P("Notice that we add $\\sigma^2/n$, the <b>variances</b> of the two sample means, not the standard "
            "deviations.")]
    s += example("9.1", "Apples from two orchards", [
        "Apples from Orchard A have weights that are normal with mean 150 grams and standard deviation 20 grams. "
        "Apples from Orchard B are normal with mean 140 grams and standard deviation 25 grams. Take independent "
        "random samples of 25 apples from A and 30 apples from B. Find the probability that the sample mean weight "
        "for A is less than the sample mean weight for B."], [
        labeled("Center.", "$\\mu_{\\bar{x}_A - \\bar{x}_B}$ = 150 \u2212 140 = <b>10 grams</b>."),
        labeled("Spread.", "Each orchard has thousands of apples, so the 10% condition holds."),
        disp("\\sigma = \\sqrt{\\dfrac{20^2}{25} + \\dfrac{25^2}{30}} = \\sqrt{16 + 20.8333} \\approx 6.0690",
             size=11.5),
        side([labeled("Shape.", "Both populations are normal, so $\\bar{x}_A - \\bar{x}_B$ is normal (the samples "
                      "do not need to be 30 or more)."),
              labeled("Probability.", f"We want $\\bar{{x}}_A - \\bar{{x}}_B < 0$ (Figure [[f_ex91]]). $z$ = {fr('0 - 10', '6.0690')} \u2248 \u22121.65. Table: "
                      "$P(Z < {-}1.65)$ = <b>0.0495</b>. Calculator: "
                      f"{zcalc('-1E99', '0', '10', '6.0690')} = <b>0.0497</b>."),
              labeled("Answer.", "There is about a 5% chance that the sample from A has the lower mean.")],
             [figure(F("ex91"), "$P(\\bar{x}_A - \\bar{x}_B < 0)$.", width=TEXT_W * 0.4, key="f_ex91")],
             TEXT_W * 0.58)])
    s += checkpoint(9, [
        ("9.1", "Population 1 is normal with $\\mu_1$ = 50 and $\\sigma_1$ = 8; population 2 is normal with "
                "$\\mu_2$ = 45 and $\\sigma_2$ = 6. Independent random samples have $n_1$ = 16 and $n_2$ = 9. Find "
                "the shape, mean and standard deviation of $\\bar{x}_1 - \\bar{x}_2$."),
        ("9.2", "Two populations have unknown shapes. Samples of $n_1$ = 40 and $n_2$ = 20 are taken. Can we use a "
                "normal distribution for $\\bar{x}_1 - \\bar{x}_2$? Explain."),
        ("9.3", "Commute times in City X have mean 30 minutes and standard deviation 12 minutes; in City Y the mean "
                "is 26 minutes and the standard deviation is 10 minutes. Independent random samples of 50 workers "
                "from X and 60 workers from Y are taken. Find the probability that $\\bar{x}_X - \\bar{x}_Y$ is more "
                "than 6 minutes."),
        ("9.4", "Two large classes of students have test scores with the <b>same</b> mean 70 and the same standard "
                "deviation 10. Independent random samples of 40 students are taken from each class. Find the "
                "probability that the two sample means differ by 5 points or more (in either direction).")])
    return s
