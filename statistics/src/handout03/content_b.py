"""Parts 5-8 of Statistics Handout 3."""
from content_a import *


def output_table(pred, rows, s_, r2, r2adj):
    """Regression output in the common textbook layout."""
    mono = ParagraphStyle("mo", fontName="Mono", fontSize=9, leading=12)
    lines = [f"{'Predictor':<12}{'Coef':>10}{'SE Coef':>10}{'T':>8}{'P':>8}"]
    for name, c, se, t, p in rows:
        lines.append(f"{name:<12}{c:>10}{se:>10}{t:>8}{p:>8}")
    lines.append("")
    lines.append(f"S = {s_}   R-Sq = {r2}   R-Sq(adj) = {r2adj}")
    txt = "<br/>".join(l.replace(" ", "&nbsp;").replace("-", "\u2212") for l in lines)
    t = Table([[Paragraph(txt, mono)]], colWidths=[TEXT_W * 0.66])
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.7, GRID), ("BACKGROUND", (0, 0), (-1, -1), GRAYROW),
                           ("LEFTPADDING", (0, 0), (-1, -1), 10), ("TOPPADDING", (0, 0), (-1, -1), 6),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    t.hAlign = "CENTER"
    cap = Paragraph(f"Regression output: response <i>y</i> = {pred[1]}, explanatory <i>x</i> = {pred[0]}", caption)
    return KeepTogether([Spacer(1, 4), t, cap])


# ------------------------------------------------------------------ Part 5
def part5():
    s = part_head("p5", "Part 5. Residuals, Residual Plots, s and r-squared")
    s += [P("A regression line always gives an answer, even when a line is a poor model. In this part we learn three "
            "tools that tell us <b>whether a line is a good model</b> and <b>how good its predictions are</b>."),
          sec("5.1 Computing and interpreting residuals"),
          P("Recall: residual = actual <i>y</i> \u2212 predicted <i>y</i> = $y - \\hat{y}$. In context, a residual "
            "tells how much the actual value was above (+) or below (\u2212) the value the line predicted.")]
    s += example("5.1", "Residuals for the used cars", [
        "Use the line $\\hat{y} = 25.52 - 1.387x$ from Worked Example 4.1. (a) One car is 4 years old and its price is "
        "19.0 thousand dollars. Find and interpret its residual. (b) Another car is 5 years old and costs 19.6 thousand "
        "dollars. Find its residual."], [
        labeled("(a)", "$\\hat{y} = 25.52 - 1.387(4) = 19.972$. Residual $= 19.0 - 19.972 = -0.972$. This car's price "
                "is about <b>972 dollars less</b> than the line predicts for a 4-year-old car."),
        labeled("(b)", "$\\hat{y} = 25.52 - 1.387(5) = 18.585$. Residual $= 19.6 - 18.585 = 1.015$. This car costs "
                "about 1,015 dollars more than predicted; its point is above the line."),
        P("For a least-squares line, the residuals always add up to 0 (apart from rounding): the misses above and "
          "below the line balance.")])
    s += [sec("5.2 Residual plots"),
          P("A <b>residual plot</b> is a scatterplot of the residuals (vertical axis) against the explanatory "
            "variable <i>x</i> (horizontal axis). It turns the regression line into a flat line at 0, so it is "
            "easier to see how the points miss the line."),
          figure(F("resid_patterns"), "What residual plots can look like.", width=TEXT_W * 0.88, key="f_pat"),
          box("Reading a residual plot", [
              "* <b>No pattern</b> (random scatter above and below 0): a line is a good model for the data.",
              "* <b>A curved pattern</b>: the relationship is not linear, so a line is the wrong model. Try a curve "
              "(Part 8).",
              "* <b>A fan shape</b> (spread of residuals grows or shrinks across <i>x</i>): predictions will be less "
              "accurate where the spread is larger.",
              "* Also look for individual points with very large residuals."], "key"),
          sec("5.3 The standard deviation of the residuals, s"),
          P("How far off are the predictions, typically? We measure the size of a typical residual with"),
          disp(r"s = \sqrt{\dfrac{\sum \mathrm{residuals}^2}{n - 2}} = \sqrt{\dfrac{\sum (y_i - \hat{y}_i)^2}{n - 2}}", 12),
          P("<b>Interpretation:</b> \u201cThe actual [y] is typically about <i>s</i> [units] away from the value "
            "predicted by the line.\u201d <i>s</i> has the same units as <i>y</i>. (We divide by $n - 2$ instead of "
            "$n - 1$ for a reason that comes in Handout 10.)"),
          sec("5.4 The coefficient of determination, r\u00b2"),
          P("The values of <i>y</i> vary. Part of that variation is explained by the line: <i>y</i> changes because "
            "<i>x</i> changes. The rest is scatter around the line. The <b>coefficient of determination</b> $r^2$ is "
            "the fraction of the variation in <i>y</i> that is accounted for by the least-squares line."),
          P("<b>Interpretation:</b> \u201cAbout [$r^2$ as a percent] of the variation in [y] is accounted for by the "
            "linear model relating [y] to [x].\u201d"),
          *bullets(["$r^2$ is the square of the correlation, so it is between 0 and 1.",
                    "If you know $r^2$, then $r = \\pm\\sqrt{r^2}$. Use the sign of the slope.",
                    "$r^2 = 1$ means all points are on the line; $r^2 = 0$ means the line does not help at all."])]
    s += example("5.2", "How good is the used-car line?", [
        "For the 12 used cars, the calculator gives <i>r</i> = \u22120.978, $r^2$ = 0.957 and <i>s</i> = 0.954 "
        "(thousand dollars). The residual plot is in Figure [[f_carres]].",
        figure(F("car_residplot"), "Residual plot for the used-car data.", width=TEXT_W * 0.55, key="f_carres"),
        "(a) Is a line a good model? (b) Interpret <i>s</i>. (c) Interpret $r^2$."], [
        labeled("(a)", "<b>Yes.</b> The residuals are scattered randomly above and below 0 with no curve and no fan, "
                "so a linear model is appropriate."),
        labeled("(b)", "The actual price of a used car is typically about 0.954 thousand dollars (about <b>954 "
                "dollars</b>) away from the price predicted by the line."),
        labeled("(c)", "About <b>95.7%</b> of the variation in price is accounted for by the linear model relating "
                "price to age."),
        box("Residuals on the calculator", [
            f"After {C('LinReg(a+bx) L1, L2')}, the residuals are stored in the list {C('RESID')} "
            f"({C('2nd')} {C('STAT')}). For a residual plot, set a scatterplot in {C('STAT PLOT')} with Xlist L1 and "
            f"Ylist RESID."], "green")])
    s += checkpoint(5, [
        ("5.1", "Use the house-price line $\\hat{y} = 48 + 0.135x$ from Problem 4.1 (price in thousands of dollars, "
                "size in square feet). A house of 2,000 square feet sold for 330 thousand dollars. Find and interpret "
                "its residual."),
        ("5.2", "Find <i>r</i> or $r^2$.",
         ["A regression line has $r^2$ = 0.49 and slope \u22123.2. Find <i>r</i>.",
          "Another regression has <i>r</i> = 0.9. Find $r^2$ and say what it means in words."]),
        ("5.3", "A least-squares line predicts the highway gas mileage of a car (in miles per gallon) from its weight. "
                "For this line, <i>s</i> = 2.1 mpg and $r^2$ = 0.72. Interpret both numbers in context."),
        ("5.4", "Figure [[f_cpres]] shows three residual plots. For each one, say whether a linear model is "
                "appropriate, and explain.", [],
         [figure(F("cp_residplots"), "Residual plots for Problem 5.4.", width=TEXT_W * 0.85, key="f_cpres")]),
        ("5.5", "For the study data in Worked Example 3.1, the line is $\\hat{y} = 57.08 + 4.231x$.",
         ["Find all five residuals. Check that they add to about 0.",
          "Use the formula to find <i>s</i>, and interpret it."])])
    return s


# ------------------------------------------------------------------ Part 6
def part6():
    s = part_head("p6", "Part 6. Reading Computer Regression Output")
    s += [P("Statistics software and many tests show regression results in a table like the one below. You only "
            "need a few numbers from it now. The columns SE Coef, T and P are used for inference in Handout 10, so "
            "you can ignore them for now."),
          box("Where to find things", [
              "* <b>Constant</b> row, <b>Coef</b> column: the <i>y</i>-intercept <i>a</i>.",
              "* Row with the name of the explanatory variable, <b>Coef</b> column: the slope <i>b</i>.",
              "* <b>S</b>: the standard deviation of the residuals, <i>s</i>.",
              "* <b>R-Sq</b>: $r^2$ as a percent. (Ignore R-Sq(adj) for now.)",
              "* <i>r</i> is not shown: $r = \\pm\\sqrt{r^2}$, with the sign of the slope."], "key")]
    s += example("6.1", "Fat and calories", [
        "A nutrition website lists the fat (in grams) and the calories in 12 fast-food sandwiches. Here is the "
        "scatterplot and the regression output.",
        side([output_table(("Fat", "Calories"),
                           [("Constant", "172.42", "13.21", "13.05", "0.000"),
                            ("Fat", "10.569", "0.520", "20.33", "0.000")], "17.0152", "97.6%", "97.4%")],
             [figure(F("fat_scatter"), "Fat and calories.", width=TEXT_W * 0.33, key="f_fat")], TEXT_W * 0.67),
        "(a) Write the equation of the least-squares line. (b) Interpret the slope. (c) Find the correlation. "
        "(d) Predict the calories in a sandwich with 25 g of fat. (e) Interpret <i>s</i> and $r^2$."], [
        labeled("(a)", "$\\hat{y} = 172.42 + 10.569x$, where <i>x</i> = fat (g) and $\\hat{y}$ = predicted calories. "
                "Always define the variables in context."),
        labeled("(b)", "For each additional gram of fat, the predicted number of calories increases by about "
                "<b>10.6</b>."),
        labeled("(c)", "$r = +\\sqrt{0.976} \\approx 0.988$. It is positive because the slope is positive."),
        labeled("(d)", "$\\hat{y} = 172.42 + 10.569(25) = 172.42 + 264.23 = 436.65$, about <b>437 calories</b>."),
        labeled("(e)", "<i>s</i> = 17.0: the actual calories are typically about 17 calories away from the "
                "predicted value. $r^2$ = 97.6%: about 97.6% of the variation in calories is accounted for by the "
                "linear model relating calories to fat.")])
    s += checkpoint(6, [
        ("6.1", "Here is the output for the arm span and height data of Worked Example 2.1.", [], [
            output_table(("ArmSpan", "Height"), [("Constant", "6.894", "10.193", "0.68", "0.514"),
                                                 ("ArmSpan", "0.96359", "0.06030", "15.98", "0.000")],
                         "2.06624", "96.2%", "95.9%"),
            RP("(a)&nbsp;&nbsp;Write the equation of the least-squares line, and define the variables.", part),
            RP("(b)&nbsp;&nbsp;Find the correlation <i>r</i>.", part),
            RP("(c)&nbsp;&nbsp;One student has arm span 170 cm and height 169 cm. Find this student's residual.", part)]),
        ("6.2", "A school asked 20 students how many hours of screen time they have per day and how many hours they "
                "slept the night before.", [], [
            output_table(("Screen", "Sleep"), [("Constant", "8.4431", "0.2781", "30.36", "0.000"),
                                               ("Screen", "-0.34845", "0.04604", "-7.57", "0.000")],
                         "0.463541", "76.1%", "74.8%"),
            RP("(a)&nbsp;&nbsp;Interpret the slope in context.", part),
            RP("(b)&nbsp;&nbsp;Find the correlation. Be careful with the sign.", part),
            RP("(c)&nbsp;&nbsp;Interpret <i>s</i>.", part),
            RP("(d)&nbsp;&nbsp;Predict the hours of sleep for a student with 4 hours of screen time.", part)]),
        ("6.3", "From a regression output with Constant 12.5, slope 3.2 (for <i>x</i> = hours studied, <i>y</i> = quiz "
                "score) and R-Sq = 49%, a student wrote three statements. Explain the mistake in each one and correct "
                "it.",
         ["\u201cThe correlation is 0.49.\u201d",
          "\u201cEach extra hour of study causes the score to go up by exactly 3.2 points.\u201d",
          "\u201c49% of the predictions are correct.\u201d"]),
        ("6.4", "Output for predicting <i>y</i> from <i>x</i> shows slope 1.8 and R-Sq = 36%. You also know "
                "$\\bar{x} = 20$, $\\bar{y} = 50$ and $s_x = 5$.",
         ["Find <i>r</i>.", "Find $s_y$.", "Find the Constant (the <i>y</i>-intercept)."])])
    return s


# ------------------------------------------------------------------ Part 7
def part7():
    s = part_head("p7", "Part 7. Outliers, High-Leverage Points and Influential Points")
    s += [P("Like the mean and the standard deviation, the least-squares line and <i>r</i> are <b>not resistant</b>. "
            "A single unusual point can change them. In regression there are three kinds of unusual points."),
          box("Three kinds of unusual points", [
              "* An <b>outlier</b> is a point that does not follow the pattern of the other points. It has a "
              "<b>large residual</b> (far above or below the line).",
              "* A <b>high-leverage point</b> has an <i>x</i> value much smaller or much larger than the other "
              "<i>x</i> values. It is far to the left or right of the rest.",
              "* An <b>influential point</b> is a point that, if removed, would <b>change the regression line (slope "
              "or intercept) a lot</b>. It may also change <i>r</i>, $r^2$ and <i>s</i> a lot. High-leverage points "
              "that do not follow the pattern are usually influential."], "key")]
    s += example("7.1", "Three unusual points", [
        "Eight points have the least-squares line $\\hat{y} = 3.39 + 0.929x$ with <i>r</i> = 0.929. We add one new "
        "point at a time and recompute (Figure [[f_inf]]: dashed line = original, solid line = with the new point).",
        figure(F("influence3"), "The effect of adding one unusual point.", width=TEXT_W * 0.92, key="f_inf"),
        table([["Added point", "Line with the point", "<i>r</i>", "What happened"],
               ["None", "$\\hat{y} = 3.39 + 0.929x$", "0.929", "Original"],
               ["A (5.5, 17)", "$\\hat{y} = 4.34 + 0.929x$", "0.584", "Slope the same; <i>r</i> much weaker"],
               ["B (18, 19.5)", "$\\hat{y} = 3.58 + 0.891x$", "0.980", "Line almost the same; <i>r</i> stronger"],
               ["C (18, 6)", "$\\hat{y} = 7.79 + 0.062x$", "0.121", "Line changed a lot; <i>r</i> near 0"]],
              col_widths=[80, 130, 50, 190], caption_text=None),
        "Classify each point."], [
        labeled("A:", "An <b>outlier</b>: it is far above the line (residual about 8.5). Its <i>x</i> is near the "
                "middle, so it barely changes the slope; it only raises the line a little. It does make <i>r</i> much "
                "weaker. It is not very influential on the line."),
        labeled("B:", "A <b>high-leverage point</b> (x = 18 is far from the other x values), but it lies close to the "
                "pattern. The line hardly changes, so it is <b>not influential</b>. It makes <i>r</i> stronger, "
                "because it extends the linear pattern."),
        labeled("C:", "A <b>high-leverage point that is also an outlier</b>. It pulls the line toward itself: the "
                "slope drops from 0.929 to 0.062. It is <b>very influential</b>.")])
    s += example("7.2", "What should we do with an influential point?", [
        "In Example 7.1, a student wants to delete point C because it \u201cruins the line\u201d. Is that a good "
        "reason?"], [
        P("<b>No.</b> Never delete a point just because it does not fit. First check whether it is a mistake (for "
          "example, a typing error or a broken measuring tool). If it is a mistake, correct it or remove it and say "
          "so. If it is a real value, keep it, and report the analysis both <b>with and without</b> the point, so "
          "readers can see how much one point matters. Unusual points are often the most interesting part of the "
          "data.")])
    s += checkpoint(7, [
        ("7.1", "With point P included, the least-squares line is $\\hat{y} = 12.1 + 0.8x$ with <i>r</i> = 0.45. "
                "Without P, the line is $\\hat{y} = 3.5 + 2.1x$ with <i>r</i> = 0.91. Is P influential? Explain."),
        ("7.2", "Use Figure [[f_cp71]]. The nine blue points show a strong negative linear pattern. For each orange "
                "point A, B and C, say whether it is an outlier, a high-leverage point, or both, and whether you "
                "think it is influential.", [],
         [figure(F("cp71"), "Scatterplot for Problem 7.2.", width=TEXT_W * 0.5, key="f_cp71")]),
        ("7.3", "Use a calculator. The table gives the number of shots taken (<i>x</i>) and points scored (<i>y</i>) by "
                "8 basketball players in a game.", [], [
            table([["Shots taken, <i>x</i>", "4", "6", "7", "9", "10", "12", "13", "15"],
                   ["Points scored, <i>y</i>", "5", "8", "8", "12", "11", "15", "16", "18"]],
                  col_widths=[110] + [38] * 8, caption_text=None, header=False),
            RP("(a)&nbsp;&nbsp;Find the least-squares line and <i>r</i>.", part),
            RP("(b)&nbsp;&nbsp;A ninth player took 30 shots and scored 12 points. Add this point and find the line "
               "and <i>r</i> again.", part),
            RP("(c)&nbsp;&nbsp;Is the ninth player an influential point? Explain.", part)]),
        ("7.4", "A scatterplot shows a strong positive linear pattern. One point has a much larger <i>x</i> value than "
                "the others but lies almost exactly on the least-squares line. If this point is removed, what will "
                "happen (roughly) to the slope and to the correlation? Explain.")])
    return s


# ------------------------------------------------------------------ Part 8
def part8():
    s = part_head("p8", "Part 8. Curved Data: Transforming to a Straight Line")
    s += [P("If the scatterplot or the residual plot shows a curve, a straight line is the wrong model. A good idea is "
            "to <b>transform</b> (re-express) one or both variables, for example by taking logarithms, so that the "
            "new scatterplot is straight. Then we fit a line to the transformed data and change the predictions "
            "back."),
          sec("8.1 A quick review of logarithms"),
          P("In this handout \u201clog\u201d means the base-10 logarithm (the LOG key): $\\log y = c$ means "
            "$y = 10^c$. For example, $\\log 100 = 2$ and $\\log 1000 = 3$. Two rules are all we need:"),
          disp(r"\log(AB) = \log A + \log B \qquad\qquad \log(A^p) = p \log A", 12),
          P("(The natural log, ln, works the same way; just use $e^c$ instead of $10^c$ to change back.)"),
          sec("8.2 Two common curved models"),
          table([["Model", "Form", "What to plot", "Straight-line model"],
                 ["Exponential", "$y = a \\cdot b^x$", "log <i>y</i> against <i>x</i>",
                  "$\\log \\hat{y} = A + Bx$"],
                 ["Power", "$y = a \\cdot x^p$", "log <i>y</i> against log <i>x</i>",
                  "$\\log \\hat{y} = A + B \\log x$"]],
                col_widths=[85, 90, 140, 145], caption_text="Exponential and power models", key="t_models"),
          *bullets(["<b>Exponential</b> models describe quantities that are multiplied by the same factor <i>b</i> "
                    "in each step of <i>x</i>, such as growing populations or money with interest. Taking logs gives "
                    "$\\log y = \\log a + x \\log b$, a straight line in <i>x</i>.",
                    "<b>Power</b> models describe things like area or weight as a power of length. Taking logs gives "
                    "$\\log y = \\log a + p \\log x$, a straight line in log <i>x</i>.",
                    "To choose, try both. Pick the transformation that makes the scatterplot most nearly straight "
                    "and whose <b>residual plot</b> shows no pattern."])]
    s += example("8.1", "Growing bacteria (exponential model)", [
        "A biologist counted bacteria (in thousands) in a dish every hour:",
        table([["Time <i>t</i> (hours)", "0", "1", "2", "3", "4", "5", "6", "7"],
               ["Bacteria (thousands)", "2.1", "3.6", "4.8", "8.9", "12.5", "22.0", "31.0", "56.5"],
               ["log(bacteria)", "0.322", "0.556", "0.681", "0.949", "1.097", "1.342", "1.491", "1.752"]],
              col_widths=[120] + [40] * 8, caption_text=None, header=False),
        "(a) Why is a line not a good model for the original data? (b) Fit a line to log(bacteria) against time. "
        "(c) Predict the number of bacteria after 4.5 hours."], [
        figure(F("bac"), "(a) A line through the original data. (b) Its residual plot shows a clear curve. "
               "(c) After taking logs of <i>y</i>, the points lie on a straight line.", width=TEXT_W * 0.95,
               key="f_bac"),
        labeled("(a)", "Even though <i>r</i> = 0.900, the residual plot (Figure [[f_bac]]b) has a clear U-shaped "
                "curve: the line is too high in the middle and too low at both ends. The counts grow faster and "
                "faster, which suggests an exponential model."),
        labeled("(b)", f"Put the times in L1 and the counts in L3, then store the logs in L2 with {C('log(L3)')} "
                f"{C('STO')} {C('L2')}. {C('LinReg(a+bx) L1, L2')} gives"),
        disp(r"\log \hat{y} = 0.323 + 0.200t \qquad r = 0.998", 12),
        P("The transformed points are very close to a line, and the residual plot for this line (not shown) has no "
          "pattern."),
        labeled("(c)", "$\\log \\hat{y} = 0.323 + 0.200(4.5) = 1.223$, so $\\hat{y} = 10^{1.223} \\approx 16.7$. "
                "About <b>16.7 thousand</b> bacteria. (With the unrounded calculator values you get about 16.8; "
                "small differences from rounding are normal.)"),
        P("<b>Back to the exponential form:</b> $\\hat{y} = 10^{0.323} \\cdot (10^{0.200})^t \\approx 2.10(1.585)^t$. "
          "The number of bacteria is multiplied by about 1.585 each hour: it grows by about 58.5% per hour.")], head_n=0)
    s += example("8.2", "Fish length and weight (power model)", [
        "A biologist measured the length (cm) and weight (g) of 7 fish of one species.",
        table([["Length (cm)", "10", "15", "20", "25", "30", "35", "40"],
               ["Weight (g)", "11", "44", "90", "200", "305", "540", "745"]],
              col_widths=[100] + [42] * 7, caption_text=None, header=False),
        "(a) Which transformation works best? (b) Fit the model and predict the weight of a fish 28 cm long."], [
        figure(F("fish"), "(a) Weight curves upward as length grows. (b) log y against x is still curved. "
               "(c) log y against log x is straight.", width=TEXT_W * 0.95, key="f_fish"),
        labeled("(a)", "Taking the log of weight only (b) still leaves a curve. Taking logs of <b>both</b> variables "
                "(c) gives a straight line, so a <b>power model</b> fits best. This makes sense: weight depends on the "
                "volume of the fish, which grows about like length cubed."),
        labeled("(b)", "Regress log(weight) on log(length):"),
        disp(r"\log \hat{y} = -1.959 + 3.026 \log x \qquad r = 0.999", 12),
        P("For <i>x</i> = 28: $\\log 28 \\approx 1.4472$, so $\\log \\hat{y} = -1.959 + 3.026(1.4472) \\approx 2.420$ "
          "and $\\hat{y} = 10^{2.420} \\approx 263$. The predicted weight is about <b>263 grams</b>."),
        P("The slope 3.026 is close to 3, so weight is roughly proportional to length cubed: "
          "$\\hat{y} = 10^{-1.959} x^{3.026} \\approx 0.011 x^{3.026}$.")], head_n=0)
    s += checkpoint(8, [
        ("8.1", "A model is $\\log \\hat{y} = 0.48 + 0.11x$. Predict <i>y</i> when <i>x</i> = 5."),
        ("8.2", "A model is $\\log \\hat{y} = -1.2 + 2.5 \\log x$. Predict <i>y</i> when (a) <i>x</i> = 10 and "
                "(b) <i>x</i> = 4."),
        ("8.3", "Which model (linear, exponential or power) is suggested in each case? Explain.",
         ["The scatterplot of <i>y</i> against <i>x</i> is curved, the plot of log <i>y</i> against <i>x</i> is "
          "straight, and its residual plot has no pattern.",
          "The plot of log <i>y</i> against <i>x</i> is curved, but the plot of log <i>y</i> against log <i>x</i> is "
          "straight.",
          "The plot of <i>y</i> against <i>x</i> is straight and its residual plot has no pattern."]),
        ("8.4", "A model for an amount <i>y</i> that grows over time <i>x</i> is $\\log \\hat{y} = 0.301 + 0.204x$.",
         ["Write the model in the form $\\hat{y} = a \\cdot b^x$. (Hint: $a = 10^{0.301}$ and $b = 10^{0.204}$.)",
          "By what percent does the predicted amount grow for each increase of 1 in <i>x</i>?"]),
        ("8.5", "Use a calculator. The number of users of a new app (in thousands) at the end of each month was:", [], [
            table([["Month", "1", "2", "3", "4", "5", "6", "7", "8"],
                   ["Users (thousands)", "3.0", "4.6", "5.9", "9.2", "12.5", "19.4", "26.1", "40.3"]],
                  col_widths=[110] + [40] * 8, caption_text=None, header=False),
            RP("(a)&nbsp;&nbsp;Find log(users) for each month and fit a line to log(users) against month.", part),
            RP("(b)&nbsp;&nbsp;Use your model to predict the number of users at the end of month 9.", part),
            RP("(c)&nbsp;&nbsp;Would you trust a prediction for month 24? Explain.", part)])])
    return s
