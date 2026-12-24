"""Parts 5-8 of Statistics Handout 2."""
from content_a import *


# ------------------------------------------------------------------ Part 5
def part5():
    s = part_head("p5", "Part 5. Normal Distributions and the 68–95–99.7 Rule")
    s += [sec("5.1 Normal curves"),
          P("The most important density curves in statistics are the <b>normal curves</b>. Their distributions are "
            "called <b>normal distributions</b>. Many real measurements are close to normal: heights of people of one "
            "sex and age group, weights of eggs, scores on many standardized tests, and repeated measurements of "
            "the same quantity."),
          box("Normal distribution", [
              "A normal curve is <b>symmetric</b>, <b>single-peaked</b> and <b>bell-shaped</b>. It is described "
              "completely by two numbers:",
              "* its mean $\\mu$, which is at the center (the mean and the median are equal), and",
              "* its standard deviation $\\sigma$, which controls how spread out the curve is.",
              "We write $N(\\mu, \\sigma)$. For example, N(162, 6) is the normal distribution with mean 162 and "
              "standard deviation 6."], "key"),
          figure(F("normal_family"), "Changing $\\mu$ moves a normal curve; changing $\\sigma$ makes it wider or "
                 "narrower. A larger $\\sigma$ gives a lower, wider curve, because the area must stay 1.",
                 width=TEXT_W * 0.88),
          P("You can see $\\sigma$ on the curve. Near the center the curve bends downward like an upside-down cup; "
            "farther out it bends upward. The points where the bending changes are called <b>inflection points</b>, "
            "and they are exactly one standard deviation from the mean: at $\\mu - \\sigma$ and $\\mu + \\sigma$."),
          figure(F("inflection"), "The inflection points of a normal curve are at $\\mu - \\sigma$ and $\\mu + \\sigma$",
                 width=TEXT_W * 0.70),
          sec("5.2 The 68–95–99.7 rule"),
          P("Every normal distribution has the same areas within 1, 2 and 3 standard deviations of the mean. This is "
            "called the <b>68–95–99.7 rule</b> (or the <b>empirical rule</b>):"),
          *bullets(["About <b>68%</b> of the values fall within <b>1</b> standard deviation of the mean, between "
                    "$\\mu - \\sigma$ and $\\mu + \\sigma$.",
                    "About <b>95%</b> fall within <b>2</b> standard deviations: between $\\mu - 2\\sigma$ and "
                    "$\\mu + 2\\sigma$.",
                    "About <b>99.7%</b> fall within <b>3</b> standard deviations: between $\\mu - 3\\sigma$ and "
                    "$\\mu + 3\\sigma$."]),
          figure(F("empirical"), "The 68–95–99.7 rule. The smaller numbers are the areas of the single pieces.",
                 width=TEXT_W * 0.80, key="f_emp"),
          box("How to get the pieces", [
              "Because the curve is symmetric, each half of a band has half its area: 68% \u00f7 2 = <b>34%</b> from "
              "$\\mu$ to $\\mu + \\sigma$. From $\\mu + \\sigma$ to $\\mu + 2\\sigma$: (95% \u2212 68%) \u00f7 2 = "
              "<b>13.5%</b>. From $\\mu + 2\\sigma$ to $\\mu + 3\\sigma$: (99.7% \u2212 95%) \u00f7 2 = <b>2.35%</b>. "
              "Beyond $\\mu + 3\\sigma$: (100% \u2212 99.7%) \u00f7 2 = <b>0.15%</b>.",
              "Also: each half of the curve has 50%. So the area above $\\mu + \\sigma$ is 50% \u2212 34% = 16%, and "
              "the area above $\\mu + 2\\sigma$ is 50% \u2212 47.5% = 2.5%.",
              "<b>Always draw a sketch.</b> Mark the mean and the values 1, 2 and 3 standard deviations on each "
              "side, then add up the pieces you need."], "green")]
    s += example("5.1", "Using the rule", [
        "The heights of adult women in a country are approximately normal with mean 162 cm and standard deviation "
        "6 cm, that is N(162, 6). Between which heights do the middle 68%, 95% and 99.7% of women fall?"], [
        labeled("68%:", "$162 - 6 = 156$ to $162 + 6 = 168$ cm."),
        labeled("95%:", "$162 - 2(6) = 150$ to $162 + 2(6) = 174$ cm."),
        labeled("99.7%:", "$162 - 3(6) = 144$ to $162 + 3(6) = 180$ cm."),
        figure(F("heights_rule"), "Heights of women, N(162, 6), with the middle 68% shaded", width=TEXT_W * 0.66)])
    s += example("5.2", "Adding up pieces", [
        "Use N(162, 6) for the heights of women. About what percent of women are (a) taller than 168 cm? (b) between "
        "150 and 168 cm? (c) shorter than 150 cm? (d) What is the percentile of a woman who is 174 cm tall?"], [
        figure(F("heights_parts"), "Sketches for Worked Example 5.2", width=TEXT_W * 0.95),
        labeled("(a)", "168 is $\\mu + \\sigma$. The area above it is 50% \u2212 34% = <b>16%</b>."),
        labeled("(b)", "150 is $\\mu - 2\\sigma$ and 168 is $\\mu + \\sigma$. From 150 to 162: 47.5% (half of 95%). "
                "From 162 to 168: 34%. Total: 47.5% + 34% = <b>81.5%</b>."),
        labeled("(c)", "150 is $\\mu - 2\\sigma$. The area below it is 50% \u2212 47.5% = <b>2.5%</b>."),
        labeled("(d)", "174 is $\\mu + 2\\sigma$. The area below it is 50% + 47.5% = 97.5%, so she is at about "
                "the <b>97.5th percentile</b>.")])
    s.append(box("Watch out", [
        "The 68–95–99.7 rule is only for distributions that are <b>approximately normal</b>. For a skewed distribution "
        "the percentages can be far off (see Part 8).",
        "The rule only works for values that are a whole number of standard deviations from the mean. For a value "
        "like 170 cm (1.33 standard deviations above the mean) we need Part 6."], "note"))
    s += checkpoint(5, [
        ("5.1", "Scores on a placement test are approximately normal with mean 500 and standard deviation 100.",
         ["Between which two scores do the middle 95% of the scores fall?",
          "What percent of the scores are above 600?",
          "What percent of the scores are below 300?",
          "What percent of the scores are between 500 and 800?"]),
        ("5.2", "The battery life of a phone model is approximately N(30, 2) hours. What percent of these phones "
                "have a battery life (a) between 26 and 34 hours? (b) between 28 and 36 hours? (c) less than 24 hours?"),
        ("5.3", "Figure [[f_read]] shows a normal curve. The dots mark its inflection points.",
         ["Find the mean and the standard deviation.", "About what percent of the values are above 55?"],
         [figure(F("read_curve"), "Normal curve for Problem 5.3", width=TEXT_W * 0.58, key="f_read")]),
        ("5.4", "The household incomes in a town have mean 68,000 dollars and standard deviation 40,000 dollars. A "
                "student says: \u201cBy the 68–95–99.7 rule, about 2.5% of households earn less than "
                "$68{,}000 - 2(40{,}000)$ dollars.\u201d Compute that value and explain what is wrong with the "
                "student's reasoning."),
        ("5.5", "A variable has a normal distribution. 16% of its values are above 74, and 2.5% of its values are "
                "below 50. Find its mean and standard deviation.")])
    return s


# ------------------------------------------------------------------ Part 6
def z_excerpt():
    cols = ["0.03", "0.04", "0.05", "0.06"]
    rows = [("1.1", ["0.8708", "0.8729", "0.8749", "0.8770"]),
            ("1.2", ["0.8907", "0.8925", "0.8944", "0.8962"]),
            ("1.3", ["0.9082", "0.9099", "0.9115", "0.9131"])]
    hs = ParagraphStyle("zh", parent=cellh)
    cs = ParagraphStyle("zc", parent=cell, fontName="Serif")
    data = [[Paragraph("z", hs)] + [Paragraph(c, hs) for c in cols]]
    for r, vals in rows:
        data.append([Paragraph(f"<b>{r}</b>", cs)] + [Paragraph(v if not (r == "1.2" and i == 2) else f"<b>{v}</b>", cs)
                                                     for i, v in enumerate(vals)])
    t = Table(data, colWidths=[46, 58, 58, 58, 58], hAlign="CENTER")
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, GRID), ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                           ("BACKGROUND", (0, 1), (0, -1), GRAYROW),
                           ("BACKGROUND", (1, 2), (-1, 2), colors.HexColor("#FFF4E5")),
                           ("BACKGROUND", (3, 1), (3, -1), colors.HexColor("#FFF4E5")),
                           ("BACKGROUND", (3, 2), (3, 2), colors.HexColor("#F7C98B")),
                           ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("TOPPADDING", (0, 0), (-1, -1), 3), ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    CNT.tab += 1
    REFS["t_excerpt"] = CNT.tab
    return KeepTogether([Spacer(1, 4), t, Paragraph(f"Table {CNT.tab}. Part of the standard normal table: row 1.2 "
                                                    f"and column 0.05 give the area to the left of z = 1.25", caption)])


def part6():
    s = part_head("p6", "Part 6. Finding Normal Proportions")
    s += [sec("6.1 The standard normal distribution"),
          P("If a variable has a normal distribution $N(\\mu, \\sigma)$ and we standardize every value with "
            "$z = \\dfrac{x - \\mu}{\\sigma}$, the z-scores have mean 0 and standard deviation 1 (Part 3), and their "
            "shape is still normal. This special distribution N(0, 1) is called the <b>standard normal "
            "distribution</b>."),
          P("This is why one table works for <b>every</b> normal distribution: we change the values into z-scores "
            "and then look up areas for N(0, 1)."),
          sec("6.2 Using the standard normal table"),
          P("The table in the Appendix gives the <b>area to the left of z</b> under the standard normal curve, for z "
            "from \u22123.49 to 3.49. Find the row for the first two digits of z (the ones digit and the first "
            "decimal place) and the column for the second decimal place."),
          figure(F("table_area"), "Every entry in the table is an area to the left", width=TEXT_W * 0.38),
          z_excerpt(),
          P("For other areas, use the fact that the total area is 1:"),
          *bullets(["Area to the <b>left</b> of z: read it from the table.",
                    "Area to the <b>right</b> of z: 1 \u2212 (area to the left of z).",
                    "Area <b>between</b> $z_1$ and $z_2$: (area to the left of $z_2$) \u2212 (area to the left of "
                    "$z_1$)."]),
          box("Using a calculator instead (TI-83/84)", [
              f"{C('normalcdf(lower, upper, μ, σ)')} gives the area between two values for N(\u03bc, \u03c3). "
              f"With no lower end, use a very negative number such as {C('-1E99')}; with no upper end, use "
              f"{C('1E99')}. (If you leave out \u03bc and \u03c3, the calculator uses 0 and 1.)",
              "The calculator does not round z, so its answers can differ from table answers in the third or fourth "
              "decimal place. Both are correct. On a written test, show the inputs in words, for example "
              "\u201carea between 16.2 and 16.5 under N(16.3, 0.2)\u201d, not only the calculator command."], "green")]
    s += example("6.1", "Areas under the standard normal curve", [
        "Find the proportion of z-values that are (a) less than 1.25, (b) greater than \u22120.68, (c) between "
        "\u22121.10 and 0.47."], [
        figure(F("ex61"), "Sketches for Worked Example 6.1", width=TEXT_W * 0.96),
        labeled("(a)", "Row 1.2, column 0.05: <b>0.8944</b>. Calculator: "
                f"{C('normalcdf(-1E99, 1.25, 0, 1)')} = 0.8944."),
        labeled("(b)", "The table gives 0.2483 for the area to the left of \u22120.68. The area to the right is "
                "1 \u2212 0.2483 = <b>0.7517</b>. Calculator: " + C("normalcdf(-0.68, 1E99, 0, 1)") + " = 0.7517."),
        labeled("(c)", "Area left of 0.47 is 0.6808; area left of \u22121.10 is 0.1357. Between: "
                "0.6808 \u2212 0.1357 = <b>0.5451</b>. Calculator: " + C("normalcdf(-1.10, 0.47, 0, 1)") +
                " = 0.5452 (the difference is rounding in the table).")])
    s += [sec("6.3 Normal calculations in four steps"),
          box("Four steps for any normal proportion", [
              "<b>1. State</b> the distribution and the values you want: \u201cWeights are N(16.3, 0.2). Find the "
              "proportion of boxes that weigh less than 16 ounces.\u201d",
              "<b>2. Draw</b> a normal curve, mark the mean and the values, and shade the area you want.",
              "<b>3. Compute.</b> Either standardize ($z = \\dfrac{x - \\mu}{\\sigma}$, rounded to two decimal "
              "places) and use the table, or use " + C("normalcdf") + " with the original values.",
              "<b>4. Answer</b> the question in a sentence, in context."], "key")]
    s += example("6.2", "Area to the left", [
        "The weights of cereal boxes filled by a machine are approximately normal with mean 16.3 ounces and standard "
        "deviation 0.2 ounces. The label says 16 ounces. What proportion of boxes weigh less than the label weight?"], [
        labeled("State:", "Weights are N(16.3, 0.2); we want the proportion of weights below 16."),
        labeled("Draw:", "see Figure [[f_cer1]]."),
        figure(F("cereal_low"), "Boxes lighter than 16 ounces", width=TEXT_W * 0.62, key="f_cer1"),
        labeled("Compute:", "$z = \\dfrac{16 - 16.3}{0.2} = \\dfrac{-0.3}{0.2} = -1.50$. Table: area left of "
                "\u22121.50 is <b>0.0668</b>. Calculator: " + C("normalcdf(-1E99, 16, 16.3, 0.2)") + " = 0.0668."),
        labeled("Answer:", "About 6.7% of the boxes weigh less than 16 ounces.")])
    s += example("6.3", "Area between two values", [
        "For the same cereal boxes, N(16.3, 0.2), what proportion weigh between 16.2 and 16.5 ounces?"], [
        figure(F("cereal_between"), "Boxes between 16.2 and 16.5 ounces", width=TEXT_W * 0.62),
        labeled("Compute:", "$z_1 = \\dfrac{16.2 - 16.3}{0.2} = -0.50$ and $z_2 = \\dfrac{16.5 - 16.3}{0.2} = 1.00$."),
        P("Table: area left of 1.00 is 0.8413 and area left of \u22120.50 is 0.3085. Between: "
          "0.8413 \u2212 0.3085 = <b>0.5328</b>. Calculator: " + C("normalcdf(16.2, 16.5, 16.3, 0.2)") + " = 0.5328."),
        labeled("Answer:", "About 53% of the boxes weigh between 16.2 and 16.5 ounces.")])
    s += example("6.4", "Area to the right, and table versus calculator", [
        "Heights of women are N(162, 6). What proportion of women are taller than 170 cm?"], [
        figure(F("height_above"), "Women taller than 170 cm", width=TEXT_W * 0.62),
        labeled("Compute:", "$z = \\dfrac{170 - 162}{6} = \\dfrac{8}{6} \\approx 1.33$. Table: area left of 1.33 is "
                "0.9082, so the area to the right is 1 \u2212 0.9082 = <b>0.0918</b>."),
        P("Calculator: " + C("normalcdf(170, 1E99, 162, 6)") + " = 0.0912. The small difference comes from rounding "
          "z = 1.3333... to 1.33 for the table."),
        labeled("Answer:", "About 9% of women are taller than 170 cm.")])
    s += checkpoint(6, [
        ("6.1", "For the standard normal distribution, find the proportion of z-values that are",
         ["less than 2.17", "greater than \u22121.32", "between \u22120.50 and 1.50",
          "either less than \u22122 or greater than 2"]),
        ("6.2", "Resting pulse rates of adults are approximately N(72, 8) beats per minute. What proportion of adults "
                "have a pulse rate",
         ["below 60?", "above 90?", "between 66 and 82?"]),
        ("6.3", "Maria's drive to work takes a time that is approximately N(28, 6) minutes. She leaves home 35 "
                "minutes before work starts. On what proportion of days is she late?"),
        ("6.4", "Lee used the table and got 0.1210 for Problem 6.3, while Sam used a calculator and got 0.1217. Who is "
                "wrong? Explain why the answers are different."),
        ("6.5", "The weights of apples from an orchard are approximately N(150, 12) grams. Apples under 130 g are "
                "sold for juice, and apples over 175 g are sold as \u201cjumbo\u201d.",
         ["What proportion of the apples are sold for juice?", "What proportion are sold as jumbo?",
          "Out of 5,000 apples, about how many are neither juice nor jumbo?"])])
    return s


# ------------------------------------------------------------------ Part 7
def part7():
    s = part_head("p7", "Part 7. Working Backward: From a Proportion to a Value")
    s += [P("In Part 6 we started with a value and found a proportion. Now we do the opposite: we know a proportion "
            "(or a percentile) and want the value. This is often called an <b>inverse normal</b> problem."),
          sec("7.1 Finding a value from a proportion"),
          box("Steps for working backward", [
              "<b>1.</b> Draw the curve and shade the given area. Find the <b>area to the left</b> of the value you "
              "want (if you are given an area to the right, subtract it from 1).",
              "<b>2.</b> Table: look <b>inside</b> the table for the area closest to that number, and read off z from "
              "its row and column. Calculator: " + C("invNorm(area to the left, μ, σ)") + " gives the value directly.",
              "<b>3.</b> Change z back to a value: $x = \\mu + z\\sigma$.",
              "<b>4.</b> Answer in context."], "key")]
    s += example("7.1", "A percentile of a normal distribution", [
        "Heights of women are N(162, 6). How tall must a woman be to be at the 90th percentile?"], [
        figure(F("p90"), "The 90th percentile has area 0.90 to its left", width=TEXT_W * 0.62),
        labeled("Step 1:", "The area to the left is 0.90."),
        labeled("Step 2:", "Inside the table, the closest area to 0.9000 is 0.8997, in row 1.2 and column 0.08. "
                "So z = 1.28."),
        labeled("Step 3:", "$x = 162 + 1.28(6) = 162 + 7.68 = 169.68$ cm."),
        P("Calculator: " + C("invNorm(0.90, 162, 6)") + " = 169.69 cm."),
        labeled("Answer:", "A woman must be about 169.7 cm tall to be at the 90th percentile.")])
    s += example("7.2", "Given a small area in the left tail", [
        "The life of a battery is N(42, 5) hours. The company wants to set a warranty time so that only 3% of "
        "batteries die before the warranty ends. What warranty time should it use?"], [
        figure(F("warranty"), "Only 3% of the area is to the left of the warranty time", width=TEXT_W * 0.62),
        labeled("Step 1:", "Area to the left = 0.03."),
        labeled("Step 2:", "The closest table area to 0.0300 is 0.0301, at z = \u22121.88."),
        labeled("Step 3:", "$x = 42 + (-1.88)(5) = 42 - 9.4 = 32.6$ hours. Calculator: "
                + C("invNorm(0.03, 42, 5)") + " = 32.60 hours."),
        labeled("Answer:", "A warranty of about 32.6 hours (or 32 hours, to be safe) means only about 3% of "
                "batteries fail during the warranty.")])
    s += example("7.3", "The middle part of a distribution", [
        "Heights of women are N(162, 6). Between which two heights are the middle 80% of women?"], [
        figure(F("middle80"), "The middle 80% leaves 10% in each tail", width=TEXT_W * 0.62),
        labeled("Step 1:", "The middle 80% leaves 20% outside, so 10% in each tail. The lower value has area 0.10 to "
                "its left; the upper value has area 0.90 to its left."),
        labeled("Step 2:", "From Example 7.1, area 0.90 gives z = 1.28. By symmetry, area 0.10 gives z = \u22121.28."),
        labeled("Step 3:", "$162 - 1.28(6) = 154.32$ and $162 + 1.28(6) = 169.68$. Calculator: "
                + C("invNorm(0.10, 162, 6)") + " = 154.31 and " + C("invNorm(0.90, 162, 6)") + " = 169.69."),
        labeled("Answer:", "The middle 80% of women are between about 154.3 cm and 169.7 cm tall.")])
    s += [sec("7.2 Finding an unknown mean or standard deviation"),
          P("Sometimes we know the proportion and the value, but the mean or the standard deviation is unknown. We "
            "still find z from the area. Then we put everything into $z = \\dfrac{x - \\mu}{\\sigma}$ and solve for "
            "the unknown.")]
    s += example("7.4", "Solving for the mean", [
        "A drink machine pours an amount that is approximately normal with standard deviation 0.3 ounces. The cups "
        "hold 16 ounces. At what mean should the machine be set so that only 2% of the cups overflow?"], [
        figure(F("cups"), "Only 2% of the pours should be more than 16 ounces", width=TEXT_W * 0.62),
        labeled("Step 1:", "Overflow means more than 16 ounces. Area to the right of 16 is 0.02, so the area to the "
                "left of 16 is 0.98."),
        labeled("Step 2:", "Closest table area to 0.9800 is 0.9798, at z = 2.05. (Calculator: "
                + C("invNorm(0.98, 0, 1)") + " = 2.054.)"),
        labeled("Step 3:", "Solve $2.05 = \\dfrac{16 - \\mu}{0.3}$: multiply by 0.3 to get $0.615 = 16 - \\mu$, so "
                "$\\mu = 16 - 0.615 = 15.385$ ounces. (With z = 2.054: $\\mu = 15.384$.)"),
        labeled("Answer:", "Set the machine to a mean of about 15.38 ounces.")])
    s.append(box("When the area is exactly halfway between two table entries", [
        "An area of 0.95 is halfway between 0.9495 (z = 1.64) and 0.9505 (z = 1.65). In this case use the number "
        "halfway between: <b>z = 1.645</b>. In the same way, an area of 0.05 gives z = \u22121.645."], "note"))
    s += checkpoint(7, [
        ("7.1", "For the standard normal distribution, find the value of z that has",
         ["area 0.20 to its left", "area 0.15 to its right", "the middle 60% of the area between \u2212z and z"]),
        ("7.2", "Scores on a placement test are approximately N(500, 100). What score does a student need to be in the "
                "top 10%?"),
        ("7.3", "Resting pulse rates are approximately N(72, 8). Find the first quartile, the third quartile and the "
                "IQR of this distribution."),
        ("7.4", "Bags of chips are labeled 50 g. The filling machine has mean 52 g, and the weights are approximately "
                "normal. How small must the standard deviation be so that only 1% of bags weigh less than 50 g?"),
        ("7.5", "A bike delivery company's delivery times are approximately normal with standard deviation 6 minutes. "
                "The company wants 95% of deliveries to take less than 45 minutes. What mean delivery time does it "
                "need?")])
    return s


# ------------------------------------------------------------------ Part 8
def part8():
    from figures import EGGS
    s = part_head("p8", "Part 8. Is the Distribution Close to Normal?")
    s += [P("Everything in Parts 5 to 7 assumes that the distribution is approximately normal. With real data we "
            "must check this first. Here are three checks, from simplest to best."),
          sec("8.1 Graph the data and compare with the rule"),
          *bullets(["<b>Graph it.</b> A dotplot, stemplot or histogram should look roughly symmetric and "
                    "single-peaked, with no strong skew and no outliers.",
                    "<b>Compare the mean and the median.</b> For normal data they are close.",
                    "<b>Count against the 68–95–99.7 rule.</b> Find $\\bar{x} \\pm s$, $\\bar{x} \\pm 2s$ and "
                    "$\\bar{x} \\pm 3s$, and count what percent of the data fall in each interval. For normal data the "
                    "percents are close to 68%, 95% and 99.7%."])]
    s += example("8.1", "Checking egg masses", [
        "The masses (in grams) of 30 eggs from one farm are shown below, in order. Their mean is "
        "$\\bar{x} \\approx 58.0$ g, their standard deviation is $s \\approx 3.5$ g and their median is 58.45 g. "
        "Are the data approximately normal?",
        table([[f"{v}" for v in EGGS[i:i + 10]] for i in (0, 10, 20)], header=False, zebra=False,
              col_widths=[40] * 10, caption_text="Masses of 30 eggs (grams)", key="t_eggs")], [
        labeled("Graph:", "The histogram in Figure [[f_eggs]] is roughly symmetric and single-peaked, with no outliers."),
        figure(F("eggs"), "Histogram and normal probability plot of the 30 egg masses", width=TEXT_W * 0.86,
               key="f_eggs"),
        labeled("Mean and median:", "58.0 and 58.45 are close."),
        labeled("Counts:", "$\\bar{x} \\pm s$ is 54.5 to 61.5 g. Counting in the table, 20 of the 30 eggs are in "
                "this interval: $\\dfrac{20}{30} \\approx 67\\%$ (normal: 68%). $\\bar{x} \\pm 2s$ is 51.0 to 65.0 g: "
                "29 of 30 eggs, about 97% (normal: 95%). $\\bar{x} \\pm 3s$ is 47.5 to 68.5 g: all 30 eggs, 100% "
                "(normal: 99.7%)."),
        labeled("Conclusion:", "All the checks agree with a normal distribution, so a normal model N(58.0, 3.5) is "
                "reasonable for these egg masses.")])
    s += [sec("8.2 Normal probability plots"),
          P("The best graph for judging normality is a <b>normal probability plot</b>. Each data value is plotted "
            "against the z-score it would be <b>expected</b> to have if the data were exactly normal. (For the "
            "<i>i</i>th smallest of <i>n</i> values, the expected z-score is the z with area $\\dfrac{i - 0.5}{n}$ "
            "to its left. For example, the smallest of the 30 eggs gets area $\\dfrac{0.5}{30} \\approx 0.017$, so "
            "its expected z-score is about \u22122.13.) Calculators and computer programs make these plots for "
            "you, so you mainly need to <b>read</b> them."),
          box("How to read a normal probability plot", [
              "* If the points lie close to a <b>straight line</b>, the data are approximately normal (Figure "
              "[[f_eggs]], right side).",
              "* A <b>curved</b> pattern means the data are skewed. A point far from the line made by the others is "
              "an outlier.",
              "* In this handout the data values are on the horizontal axis. With data on this axis, a plot that "
              "<b>flattens out on the right</b> (the largest values are spread far apart) means <b>skewed right</b>, "
              "and a plot that <b>flattens out on the left</b> (the smallest values are spread far apart) means "
              "<b>skewed left</b>. Some programs swap the axes, so always check which axis is which."], "key"),
          figure(F("npp_shapes"), "Normal probability plots for four kinds of data sets", width=TEXT_W * 0.98,
                 key="f_shapes")]
    s += example("8.2", "Reading the four plots", [
        "Describe what each plot in Figure [[f_shapes]] tells you about the shape of the data."], [
        labeled("Roughly normal:", "the points follow a straight line with small random wiggles."),
        labeled("Skewed right:", "the points bend: on the right, the largest values are spread out far apart while "
                "their expected z-scores go up only a little. This is a long right tail."),
        labeled("Skewed left:", "the mirror image: the smallest values are spread out far to the left. This is a long "
                "left tail."),
        labeled("One high outlier:", "the points follow a straight line except one point far to the right of the "
                "others.")])
    s += checkpoint(8, [
        ("8.1", "Each plot in Figure [[f_abc_npp]] is a normal probability plot (data values on the horizontal axis). "
                "Which plot shows data that are approximately normal? Which shows skewed-right data? Which shows "
                "skewed-left data?", [],
         [figure(F("npp_abc"), "Normal probability plots for Problem 8.1", width=TEXT_W * 0.9, key="f_abc_npp")]),
        ("8.2", "Kim's data set of 15 values is strongly skewed right. Kim changes every value into a z-score and "
                "says: \u201cNow the data have mean 0 and standard deviation 1, so they are standard normal, and I can "
                "use the z-table.\u201d Is Kim right? Explain."),
        ("8.3", "A data set of 40 values has mean 50, standard deviation 10, median 49, minimum 24 and maximum 78. "
                "Do these numbers give any evidence against a normal distribution? What else should you look at "
                "before deciding?"),
        ("8.4", "The times (in minutes) that 20 customers spent in a store were: 3, 4, 5, 5, 6, 7, 8, 8, 9, 10, 11, 12, "
                "14, 15, 18, 21, 25, 30, 38, 51. Their mean is 15.0 minutes, their standard deviation is about 12.5 "
                "minutes, and their median is 10.5 minutes.",
         ["Compare the mean and the median. What does this suggest about the shape?",
          "What percent of the times are within one standard deviation of the mean? Within two?",
          "Compute $\\bar{x} - 2s$. Why does this value show that a normal model is a poor fit?",
          "Is a normal distribution a good model for these times? Give two reasons."])
    ])
    return s
