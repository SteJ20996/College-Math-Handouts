"""Mixed practice, summary and answers for Statistics Handout 3."""
from content_b import *


# ------------------------------------------------------------------ Mixed practice
def mixed():
    s = [CondPageBreak(200), Marker("mx"), Paragraph("Mixed Practice", h_part),
         P("These problems mix the ideas of the whole handout and go from easier to harder. Use a calculator where "
           "the problem has a data table.")]
    probs = [
        ("M1", "A driving school recorded whether each of 200 students took its practice course and whether the "
               "student passed the driving test on the first try.", [], [
            table([["Practice course", "Passed", "Failed", "Total"], ["Yes", "72", "18", "90"],
                   ["No", "66", "44", "110"], ["<b>Total</b>", "<b>138</b>", "<b>62</b>", "<b>200</b>"]],
                  col_widths=[110, 70, 70, 70], caption_text=None),
            RP("(a)&nbsp;&nbsp;What percent of all the students passed on the first try?", part),
            RP("(b)&nbsp;&nbsp;Find the percent who passed among students who took the course and among those who "
               "did not.", part),
            RP("(c)&nbsp;&nbsp;Is there an association between taking the course and passing? Does this prove that "
               "the course causes students to pass? Explain.", part)]),
        ("M2", "For each pair, name the explanatory and response variables and say whether you expect a positive or "
               "negative association.",
         ["The altitude of a town and its average air temperature.",
          "The number of hours a store is open each week and its weekly sales.",
          "The number of days a student is absent and the student's final grade."]),
        ("M3", "For a group of adults, the correlation between height (in cm) and weight (in kg) is <i>r</i> = 0.72.",
         ["What is the correlation if height is measured in inches and weight in pounds?",
          "What is the correlation if weight is used as <i>x</i> and height as <i>y</i>?",
          "A student says, \u201cThis means taller people weigh 72% more.\u201d Explain the mistake."]),
        ("M4", "A study of adults gives the line $\\hat{y} = 82.4 - 0.65x$, where <i>x</i> is hours of exercise per "
               "week (from 0 to 12 in the data) and $\\hat{y}$ is the predicted resting heart rate in beats per "
               "minute.",
         ["Interpret the slope.", "Interpret the <i>y</i>-intercept. Does it make sense here?",
          "Predict the resting heart rate of someone who exercises 6 hours per week."]),
        ("M5", "A line that predicts test score from the number of days absent has a negative slope, $r^2$ = 0.81 and "
               "<i>s</i> = 4.2 points.",
         ["Find the correlation <i>r</i>.", "Interpret $r^2$.", "Interpret <i>s</i>."]),
        ("M6", "At a gym, the minutes spent on a treadmill (<i>x</i>) and the calories burned (<i>y</i>) have "
               "$\\bar{x} = 30$, $s_x = 8$, $\\bar{y} = 290$, $s_y = 70$ and <i>r</i> = 0.92.",
         ["Find the least-squares regression line.",
          "Predict the calories burned in 40 minutes.",
          "A person who exercised for 40 minutes burned 350 calories. Find and interpret the residual."]),
        ("M7", "A student measured the height of a sunflower (cm) on several days after planting.", [], [
            output_table(("Days", "Height"), [("Constant", "3.42", "2.105", "1.62", "0.123"),
                                              ("Days", "2.1800", "0.1610", "13.54", "0.000")],
                         "4.6", "91.2%", "90.7%"),
            RP("(a)&nbsp;&nbsp;Write the equation of the least-squares line.", part),
            RP("(b)&nbsp;&nbsp;Predict the height on day 30.", part),
            RP("(c)&nbsp;&nbsp;Find the correlation.", part)]),
        ("M8", "Figure [[f_speed]] shows the speed of a car and its stopping distance, with the least-squares line and "
               "the residual plot.", [], [
            figure(F("speedstop"), "Speed and stopping distance for Problem M8.", width=TEXT_W * 0.8,
                   key="f_speed"),
            RP("(a)&nbsp;&nbsp;The correlation is <i>r</i> = 0.991. Does this show that a line is a good model? "
               "Explain using the residual plot.", part),
            RP("(b)&nbsp;&nbsp;Stopping distance grows roughly like speed squared. What transformation would you try?",
               part)]),
        ("M9", "A scatterplot of 15 points shows a moderate positive linear association with <i>r</i> = 0.62. One "
               "point has an <i>x</i> value much larger than all the others and lies far <b>below</b> the line. If "
               "this point is removed, what happens to the slope and to <i>r</i>? Explain."),
        ("M10", "The population <i>y</i> (in thousands) of a town is modeled by $\\log \\hat{y} = 1.2 + 0.08x$, "
                "where <i>x</i> is years since 2000.",
         ["Predict the population in 2015.",
          "By what percent does the predicted population grow each year?"]),
        ("M11", "Ten students recorded the distance from home to school and their commute time.", [], [
            table([["Distance (miles)", "1.2", "2.5", "3.0", "4.1", "5.0", "5.6", "6.8", "7.5", "8.9", "10.0"],
                   ["Time (minutes)", "6", "10", "13", "14", "17", "22", "21", "26", "28", "33"]],
                  col_widths=[100] + [36] * 10, caption_text=None, header=False),
            RP("(a)&nbsp;&nbsp;Make a scatterplot and describe the relationship.", part),
            RP("(b)&nbsp;&nbsp;Find the least-squares line, <i>r</i> and $r^2$. Interpret the slope.", part),
            RP("(c)&nbsp;&nbsp;Find the residual for the student who lives 5.6 miles away.", part),
            RP("(d)&nbsp;&nbsp;Make a residual plot. Is a line a good model?", part)]),
        ("M12", "For fathers and their adult sons, heights have $\\bar{x} = 175$ cm (fathers), $\\bar{y} = 177$ cm "
                "(sons), $s_x = s_y = 7$ cm and <i>r</i> = 0.5.",
         ["Find the least-squares line for predicting a son's height from his father's height.",
          "Predict the height of the son of a father who is 189 cm tall, and of a father who is 161 cm tall.",
          "Each of these fathers is 2 standard deviations from the mean. How many standard deviations from the mean "
          "are the predicted sons? Explain why this is called regression to the mean."])]
    for pr in probs:
        s += problem_flow(*pr)
    return s


# ------------------------------------------------------------------ Summary
def summary():
    s = [PageBreak(), Marker("sm"), Paragraph("Summary of Key Ideas", h_part)]
    rows = [["Idea", "What to remember"],
            ["Two-way table", "Counts for two categorical variables. Marginal distribution: totals \u00f7 grand total. "
                              "Joint relative frequency: cell \u00f7 grand total."],
            ["Conditional distribution", "One variable within one group: cells in that row (or column) \u00f7 its "
                                         "total. Different conditional distributions mean an association."],
            ["Scatterplot", "Explanatory <i>x</i> on the horizontal axis, response <i>y</i> on the vertical axis. "
                            "Describe direction, form, strength and unusual features, in context."],
            ["Correlation <i>r</i>", "$r = \\dfrac{1}{n-1}\\sum z_x z_y$. Between \u22121 and 1; sign = direction, size = "
                                     "strength of a <b>linear</b> relationship. No units; not resistant; "
                                     "correlation is not causation."],
            ["Regression line", "$\\hat{y} = a + bx$ with $b = r\\,\\dfrac{s_y}{s_x}$ and $a = \\bar{y} - b\\,\\bar{x}$. "
                                "Passes through ($\\bar{x}$, $\\bar{y}$). Slope: predicted change in <i>y</i> per 1 "
                                "unit of <i>x</i>."],
            ["Extrapolation", "Predicting far outside the range of the <i>x</i> data. Not reliable."],
            ["Residual", "$y - \\hat{y}$ (actual \u2212 predicted). Positive: point above the line. The least-squares "
                         "line makes the sum of squared residuals as small as possible."],
            ["Residual plot", "Residuals against <i>x</i>. No pattern: line is good. Curve: wrong form. Fan: "
                              "predictions less precise where spread is larger."],
            ["<i>s</i> and $r^2$", "<i>s</i>: typical prediction error, in units of <i>y</i>. $r^2$: fraction of the "
                                   "variation in <i>y</i> accounted for by the line. $r = \\pm\\sqrt{r^2}$ (sign of "
                                   "slope)."],
            ["Computer output", "Constant = <i>a</i>; Coef of the <i>x</i> variable = <i>b</i>; S = <i>s</i>; "
                                "R-Sq = $r^2$."],
            ["Unusual points", "Outlier: large residual. High leverage: extreme <i>x</i>. Influential: removing it "
                               "changes the line a lot (often high leverage and off the pattern)."],
            ["Transformations", "Exponential $y = a \\cdot b^x$: plot log <i>y</i> against <i>x</i>. Power "
                                "$y = a \\cdot x^p$: plot log <i>y</i> against log <i>x</i>. Fit a line, then "
                                "change back with $10^{(\\ldots)}$."]]
    s.append(table(rows, col_widths=[120, TEXT_W - 130], align_left_cols=(0, 1), caption_text=None))
    s.append(box(None, ["<b>Coming next (Handout 4):</b> collecting data: sampling, surveys, observational studies "
                        "and experiments."], "green"))
    return s


# ------------------------------------------------------------------ Answers
def ah(t):
    return [CondPageBreak(80), Paragraph(t, h_sec)]


def answers():
    s = [PageBreak(), Marker("an"), Paragraph("Answers with Steps", h_part),
         P("Answers from formulas use the rounded numbers shown; calculator answers are given with more decimal "
           "places. Small differences in the last decimal place are expected. Descriptions of graphs may be worded "
           "differently, as long as they say the same thing.")]
    A = lambda num, text, *extra: s.extend(answer(num, text, extra))

    s.extend(ah("Checkpoint 1"))
    A("1.1", "(a) $\\dfrac{78}{240} = 0.325$. (b) $\\dfrac{96}{240} = 0.40$. (c) Under 40: $\\dfrac{120}{240} = 50\\%$; "
             "40 and over: $\\dfrac{120}{240} = 50\\%$.")
    A("1.2", "(a) Under 40: online $\\dfrac{96}{120} = 80\\%$, print $\\dfrac{24}{120} = 20\\%$. 40 and over: online "
             "$\\dfrac{66}{120} = 55\\%$, print $\\dfrac{54}{120} = 45\\%$. (b) <b>Yes.</b> The conditional "
             "distributions differ: younger adults are much more likely to prefer online news (80% compared with "
             "55%). (c) $\\dfrac{54}{78} \\approx 0.692$, about <b>69.2%</b>.")
    A("1.3", "(a) <b>School C</b> (40% answered No). (b) Almost the same: about 50% Yes, 30% Sometimes and 20% No at "
             "both schools. (c) <b>Yes</b>, there is an association, because the distribution for School C is "
             "different: fewer students there eat breakfast every day (30% compared with about 50%).")
    A("1.4", "(a) Hot: 40, 100, 60, total 200. Cold: 20, 50, 30, total 100. Size totals: small 60, medium 150, large "
             "90; grand total 300. (b) Hot: $\\dfrac{40}{200} = 20\\%$ small, $\\dfrac{100}{200} = 50\\%$ medium, "
             "$\\dfrac{60}{200} = 30\\%$ large. Cold: $\\dfrac{20}{100} = 20\\%$, $\\dfrac{50}{100} = 50\\%$, "
             "$\\dfrac{30}{100} = 30\\%$. (c) <b>No association</b>: the conditional distributions are exactly the same, "
             "so knowing the type of drink does not help predict its size.")
    A("1.5", "(a) Music: $0.45 \\times 800 = 360$ students; sport $0.60 \\times 360 = 216$, no sport 144. Not music: "
             "440 students; sport $0.40 \\times 440 = 176$, no sport 264. Totals: sport 392, no sport 408, grand total "
             "800. (b) $\\dfrac{216}{392} \\approx 0.551$, about <b>55.1%</b>. (c) <b>Yes</b>: 60% of music students play "
             "a sport, compared with 40% of the other students.")

    s.extend(ah("Checkpoint 2"))
    A("2.1", "(a) Explanatory: amount of fertilizer; response: plant height. (b) Explanatory: hours practiced; "
             "response: number of errors. (c) No natural choice; either could be explanatory.")
    A("2.2", "(a) Temperature is explanatory (it helps predict sales), so it goes on the <i>x</i> axis. See the "
             "scatterplot below. (b) There is a <b>strong, negative, linear</b> association between temperature and "
             "hot drinks sold: on warmer days the caf\u00e9 tends to sell fewer hot drinks. There are no outliers.",
      figure(F("ans_hotdrinks"), "Scatterplot for Problem 2.2.", width=TEXT_W * 0.45))
    A("2.3", "(a) There is a <b>moderately strong, negative, linear</b> association: heavier cars tend to get lower "
             "highway gas mileage. (b) One car is an <b>outlier</b>: about 3.1 thousand pounds with 50 mpg, much higher than "
             "other cars of its weight. It might be a hybrid or electric-assisted car.")
    A("2.4", "(a) <b>Negative, curved, strong.</b> The time drops quickly over the first few attempts and then levels "
             "off at about 3 to 4 minutes. (b) Kai learns fast at the start, but there is a limit to how fast "
             "anyone can solve the puzzle, so later attempts improve only a little.")
    A("2.5", "(a) There are <b>two clusters</b>: children (about 120 to 135 cm and 22 to 32 kg) and parents (about 160 "
             "to 181 cm and 63 to 82 kg). Over the whole group there is a strong positive association; inside each "
             "cluster the association is weaker but still positive. (b) The clusters come from two very different "
             "groups of people (children and adults). Over the whole group the association is <b>positive</b>: taller "
             "people tend to weigh more.")

    s.extend(ah("Checkpoint 3"))
    A("3.1", "A: <i>r</i> = 0.75 (moderately strong, uphill). B: <i>r</i> = \u22120.4 (weak, downhill). C: <i>r</i> = "
             "\u22120.95 (very strong, downhill). D: <i>r</i> = 0.1 (almost no linear pattern).")
    A("3.2", "(a) <b>False.</b> The size of <i>r</i> shows strength; |\u22120.9| = 0.9 is larger than 0.5, so "
             "<i>r</i> = \u22120.9 is <b>stronger</b>. (b) <b>False.</b> Changing units or scale does not change "
             "<i>r</i>. (c) <b>False.</b> <i>r</i> = 0 means no <b>linear</b> relationship; there could be a strong "
             "curved one. (d) <b>False.</b> <i>r</i> has no units.")
    A("3.3", "No. A lurking variable is <b>age</b> (or grade level). Older children have bigger feet, and older "
             "children have also had more years of practice in reading. Age makes both variables go up together.")
    A("3.4", "(a) <i>r</i> = 0.943. (b) With (12, 2), <i>r</i> = \u22120.040. (c) One outlier changed a strong "
             "positive correlation into a correlation near 0. Correlation is <b>not resistant</b>; always look at a "
             "scatterplot.")
    A("3.5", "$s_x = \\sqrt{\\dfrac{4 + 1 + 0 + 1 + 4}{4}} = \\sqrt{2.5} \\approx 1.581$ and "
             "$s_y = \\sqrt{\\dfrac{9 + 1 + 4 + 4 + 16}{4}} = \\sqrt{8.5} \\approx 2.915$.",
      "Deviations: $x - \\bar{x}$ = \u22122, \u22121, 0, 1, 2 and $y - \\bar{y}$ = \u22123, \u22121, \u22122, 2, 4. "
      "Since $z_x z_y = \\dfrac{(x - \\bar{x})(y - \\bar{y})}{s_x s_y}$, add the products of deviations: "
      "$6 + 1 + 0 + 2 + 8 = 17$.",
      "$r = \\dfrac{1}{4} \\times \\dfrac{17}{1.581 \\times 2.915} = \\dfrac{17}{18.44} \\approx 0.922$. A calculator "
      "gives <i>r</i> = 0.9220.")

    s.extend(ah("Checkpoint 4"))
    A("4.1", "(a) For each additional square foot, the predicted price goes up by 0.135 thousand dollars, that is, "
             "<b>135 dollars</b>. (b) <b>No.</b> The intercept would be the price of a house with 0 square feet, which "
             "is impossible and far outside the data (900 to 3,200 square feet). (c) $\\hat{y} = 48 + 0.135(1800) = "
             "48 + 243 = 291$, about <b>291,000 dollars</b>.")
    A("4.2", "(a) $\\hat{y} = 76 + 6.2(8) = 125.6$ cm. (b) $\\hat{y} = 76 + 6.2(30) = 262$ cm, more than 2.6 meters! "
             "This is <b>extrapolation</b>: the data only cover ages 3 to 10, and people stop growing in their late "
             "teens, so the line does not apply to adults.")
    A("4.3", "(a) $b = -0.8 \\times \\dfrac{6}{4} = -1.2$ and $a = 50 - (-1.2)(20) = 50 + 24 = 74$, so "
             "$\\hat{y} = 74 - 1.2x$. (b) $\\hat{y} = 74 - 1.2(25) = 74 - 30 = 44$ bowls.")
    A("4.4", "(a) $\\hat{y} = 150.14 - 1.379x$ (calculator: a = 150.1429, b = \u22121.3786; <i>r</i> = \u22120.987), "
             "where <i>x</i> = temperature (\u00b0F) and $\\hat{y}$ = predicted hot drinks sold. (b) For each 1 \u00b0F "
             "increase in temperature, the predicted number of hot drinks sold <b>decreases by about 1.38</b>. "
             "(c) $\\hat{y} = 150.14 - 1.379(62) \\approx 64.6$ (64.7 with the calculator values), about <b>65 hot drinks</b>.")
    A("4.5", "(a) $a = \\bar{y} - b\\,\\bar{x} = 30 - 2(10) = 10$. (b) $b = r\\,\\dfrac{s_y}{s_x}$ gives "
             "$2 = 0.5 \\times \\dfrac{s_y}{3}$, so $s_y = \\dfrac{2 \\times 3}{0.5} = 12$.")

    s.extend(ah("Checkpoint 5"))
    A("5.1", "$\\hat{y} = 48 + 0.135(2000) = 318$. Residual $= 330 - 318 = 12$. The house sold for about <b>12,000 "
             "dollars more</b> than the line predicts for a house of its size.")
    A("5.2", "(a) $r = -\\sqrt{0.49} = -0.7$ (negative, like the slope). (b) $r^2 = 0.9^2 = 0.81$: about 81% of the "
             "variation in <i>y</i> is accounted for by the linear model relating <i>y</i> to <i>x</i>.")
    A("5.3", "<i>s</i> = 2.1: the actual highway mileage of a car is typically about 2.1 mpg away from the mileage "
             "predicted by the line. $r^2$ = 0.72: about 72% of the variation in highway mileage is accounted for by "
             "the linear model relating mileage to weight.")
    A("5.4", "A: <b>Not appropriate.</b> The residuals form a curve (an upside-down U), so the relationship is not "
             "linear. B: There is no curve, so the linear form is reasonable, but the residuals make a <b>fan</b> "
             "that gets narrower as <i>x</i> grows: predictions are less precise for small <i>x</i>. C: "
             "<b>Appropriate.</b> The residuals are randomly scattered around 0 with no pattern.")
    A("5.5", "(a) Predicted values: 61.31, 65.54, 74.00, 82.47, 86.70. Residuals: $60 - 61.31 = -1.31$, "
             "$68 - 65.54 = 2.46$, $72 - 74.00 = -2.00$, $84 - 82.47 = 1.53$, $86 - 86.70 = -0.70$. Sum: "
             "$-1.31 + 2.46 - 2.00 + 1.53 - 0.70 = -0.02 \\approx 0$ (rounding).",
      "(b) Sum of squares $\\approx 1.716 + 6.052 + 4.000 + 2.341 + 0.490 = 14.599$, so "
      "$s = \\sqrt{\\dfrac{14.599}{5 - 2}} \\approx \\sqrt{4.866} \\approx 2.21$. Students' actual scores are typically "
      "about 2.2 points away from the scores predicted by the line.")

    s.extend(ah("Checkpoint 6"))
    A("6.1", "(a) $\\hat{y} = 6.894 + 0.96359x$, where <i>x</i> = arm span (cm) and $\\hat{y}$ = predicted height (cm). "
             "(b) $r = +\\sqrt{0.962} \\approx 0.981$. (c) $\\hat{y} = 6.894 + 0.96359(170) \\approx 170.70$ cm, so the "
             "residual is $169 - 170.70 = -1.70$ cm: the student is 1.7 cm shorter than predicted.")
    A("6.2", "(a) For each additional hour of screen time per day, the predicted sleep goes <b>down</b> by about "
             "0.348 hours (about 21 minutes). (b) $r = -\\sqrt{0.761} \\approx {-}0.872$, negative because the slope is "
             "negative. (c) The actual hours of sleep are typically about 0.46 hours (about 28 minutes) away from "
             "the predicted value. (d) $\\hat{y} = 8.4431 - 0.34845(4) \\approx 7.05$ hours.")
    A("6.3", "(a) R-Sq is $r^2$, not <i>r</i>. The correlation is $r = +\\sqrt{0.49} = 0.7$. (b) A regression line "
             "describes a <b>predicted</b> change, not a guaranteed one, and it does not show cause and effect: "
             "\u201cFor each extra hour of study, the <b>predicted</b> score goes up by 3.2 points.\u201d (c) $r^2$ is "
             "about variation, not correct predictions: \u201cAbout 49% of the variation in quiz scores is accounted "
             "for by the linear model relating score to hours studied.\u201d")
    A("6.4", "(a) $r = +\\sqrt{0.36} = 0.6$ (the slope is positive). (b) $1.8 = 0.6 \\times \\dfrac{s_y}{5}$, so "
             "$s_y = \\dfrac{1.8 \\times 5}{0.6} = 15$. (c) $a = 50 - 1.8(20) = 50 - 36 = 14$.")

    s.extend(ah("Checkpoint 7"))
    A("7.1", "<b>Yes.</b> Removing P changes the slope from 0.8 to 2.1, the intercept from 12.1 to 3.5, and <i>r</i> "
             "from 0.45 to 0.91. Removing one point changes the line a lot, so P is influential.")
    A("7.2", "A: an <b>outlier</b> (far above the pattern: the line predicts about 36 at x = 7, but y = 47), but not "
             "high leverage, since its <i>x</i> is in the middle. It would make <i>r</i> weaker but barely change the "
             "slope, so it is not very influential on the line. B: <b>high leverage</b> (x = 22 is far from the "
             "rest) but it follows the pattern, so it is <b>not influential</b>; it makes <i>r</i> stronger. C: "
             "<b>high leverage and an outlier</b>: it is far from the pattern and would pull the right end of the line "
             "up, so it is <b>influential</b>. (With C, the slope changes from \u22122.05 to \u22120.52.)")
    A("7.3", "(a) $\\hat{y} = 0.332 + 1.189x$, <i>r</i> = 0.988 (calculator: a = 0.3316, b = 1.1888). (b) "
             "$\\hat{y} = 8.586 + 0.262x$, <i>r</i> = 0.477. (c) <b>Yes.</b> The ninth player has very high leverage "
             "(30 shots) and is far below the pattern. Adding this one point drops the slope from about 1.19 to "
             "0.26 and <i>r</i> from 0.988 to 0.477.")
    A("7.4", "The <b>slope</b> stays about the same, because the point lies on the line. The <b>correlation</b> "
             "gets weaker (closer to 0). The far-out point made the pattern look long and thin; without it, the "
             "scatter around the line looks bigger compared with the spread of the data.")

    s.extend(ah("Checkpoint 8"))
    A("8.1", "$\\log \\hat{y} = 0.48 + 0.11(5) = 1.03$, so $\\hat{y} = 10^{1.03} \\approx 10.7$.")
    A("8.2", "(a) $\\log \\hat{y} = -1.2 + 2.5\\log 10 = -1.2 + 2.5 = 1.3$, so $\\hat{y} = 10^{1.3} \\approx 20.0$. "
             "(b) $\\log 4 \\approx 0.602$, so $\\log \\hat{y} = -1.2 + 2.5(0.602) = 0.305$ and "
             "$\\hat{y} = 10^{0.305} \\approx 2.02$.")
    A("8.3", "(a) <b>Exponential</b>: log <i>y</i> against <i>x</i> is straight. (b) <b>Power</b>: log <i>y</i> against "
             "log <i>x</i> is straight. (c) <b>Linear</b>: no transformation is needed.")
    A("8.4", "(a) $a = 10^{0.301} \\approx 2.00$ and $b = 10^{0.204} \\approx 1.60$, so $\\hat{y} = 2.00(1.60)^x$. "
             "(b) Each increase of 1 in <i>x</i> multiplies the prediction by 1.60, a growth of about <b>60%</b>.")
    A("8.5", "(a) log(users): 0.477, 0.663, 0.771, 0.964, 1.097, 1.288, 1.417, 1.605. The line is "
             "$\\log \\hat{y} = 0.320 + 0.159x$ (calculator: a = 0.3199, b = 0.1589; <i>r</i> = 0.999). "
             "(b) $\\log \\hat{y} = 0.320 + 0.159(9) = 1.751$, so $\\hat{y} = 10^{1.751} \\approx 56.4$, about <b>56 "
             "thousand users</b> (56.3 with unrounded values). (c) <b>No.</b> Month 24 is far outside the data "
             "(extrapolation). Growth like this cannot go on for long; the number of new users will slow down.")

    s.extend(ah("Mixed Practice"))
    A("M1", "(a) $\\dfrac{138}{200} = 69\\%$. (b) Course: $\\dfrac{72}{90} = 80\\%$; no course: "
            "$\\dfrac{66}{110} = 60\\%$. (c) There is an association: students who took the course passed more often. "
            "But this does not prove cause and effect. Students chose whether to take the course; the students who "
            "took it may have been more careful or practiced more in other ways (a lurking variable).")
    A("M2", "(a) Explanatory: altitude; response: temperature; <b>negative</b>. (b) Explanatory: hours open; "
            "response: weekly sales; <b>positive</b>. (c) Explanatory: days absent; response: final grade; "
            "<b>negative</b>.")
    A("M3", "(a) Still <b>0.72</b> (units do not affect <i>r</i>). (b) Still <b>0.72</b> (switching <i>x</i> and "
            "<i>y</i> does not change <i>r</i>). (c) <i>r</i> is not a percent and says nothing about how much more "
            "anyone weighs. It only says there is a fairly strong positive linear association.")
    A("M4", "(a) For each additional hour of exercise per week, the predicted resting heart rate goes down by 0.65 "
            "beats per minute. (b) A person who does not exercise (0 hours) has a predicted resting heart rate of "
            "82.4 beats per minute. This makes sense, because 0 hours is inside the data. (c) $\\hat{y} = 82.4 - "
            "0.65(6) = 78.5$ beats per minute.")
    A("M5", "(a) $r = -\\sqrt{0.81} = -0.9$. (b) About 81% of the variation in test scores is accounted for by the "
            "linear model relating score to days absent. (c) Actual test scores are typically about 4.2 points away "
            "from the scores predicted by the line.")
    A("M6", "(a) $b = 0.92 \\times \\dfrac{70}{8} = 8.05$ and $a = 290 - 8.05(30) = 290 - 241.5 = 48.5$, so "
            "$\\hat{y} = 48.5 + 8.05x$. (b) $\\hat{y} = 48.5 + 8.05(40) = 370.5$ calories. (c) Residual "
            "$= 350 - 370.5 = -20.5$: this person burned about 20.5 calories <b>fewer</b> than predicted.")
    A("M7", "(a) $\\hat{y} = 3.42 + 2.18x$, where <i>x</i> = days after planting and $\\hat{y}$ = predicted height "
            "(cm). (b) $\\hat{y} = 3.42 + 2.18(30) = 68.82$ cm. (c) $r = +\\sqrt{0.912} \\approx 0.955$.")
    A("M8", "(a) <b>No.</b> A high <i>r</i> does not prove that a line is the right model. The residual plot shows a "
            "clear U-shaped curve (positive, then negative, then positive), so the relationship is curved. (b) A "
            "<b>power</b> model: plot log(distance) against log(speed) and fit a line.")
    A("M9", "The point is high leverage and below the line, so it pulls the right end of the line down. Removing it "
            "makes the slope <b>larger</b> (steeper), and <i>r</i> gets <b>stronger</b> (closer to 1), because the "
            "point does not follow the pattern.")
    A("M10", "(a) <i>x</i> = 15: $\\log \\hat{y} = 1.2 + 0.08(15) = 2.4$, so $\\hat{y} = 10^{2.4} \\approx 251$, "
             "about <b>251 thousand</b> people. (b) Each year the prediction is multiplied by $10^{0.08} \\approx 1.202$, so it grows by about <b>20.2%</b> per year.")
    A("M11", "(a) A <b>strong, positive, linear</b> association: students who live farther away tend to have longer "
             "commutes. No outliers. (b) $\\hat{y} = 2.912 + 2.947x$ (calculator: a = 2.9123, b = 2.9465), "
             "<i>r</i> = 0.987, $r^2$ = 0.975. For each additional mile, the predicted commute time goes up by about "
             "2.95 minutes. (c) $\\hat{y} = 2.912 + 2.947(5.6) \\approx 19.42$, so the residual is "
             "$22 - 19.42 = 2.58$ minutes (2.59 with the calculator values). (d) The residual plot shows no pattern, so a line is a good model.",
      figure(F("ans_commute"), "Answer to Problem M11.", width=TEXT_W * 0.78))
    A("M12", "(a) $b = 0.5 \\times \\dfrac{7}{7} = 0.5$ and $a = 177 - 0.5(175) = 89.5$, so $\\hat{y} = 89.5 + 0.5x$. "
             "(b) Father 189 cm: $\\hat{y} = 89.5 + 0.5(189) = 184$ cm. Father 161 cm: $\\hat{y} = 89.5 + 0.5(161) "
             "= 170$ cm. (c) The fathers are 2 standard deviations above and below the mean "
             "($\\dfrac{189 - 175}{7} = 2$ and $\\dfrac{161 - 175}{7} = -2$). The predicted sons are only 1 standard "
             "deviation from their mean ($\\dfrac{184 - 177}{7} = 1$ and $\\dfrac{170 - 177}{7} = -1$), that is, "
             "$r \\times 2 = 1$. Predictions are pulled back toward the mean: very tall fathers tend to have sons who "
             "are tall, but less extreme.")
    return s
