"""Front matter and Parts 1-4 of Statistics Handout 3."""
import os
from lib import *

F = lambda n: os.path.join(FIGDIR, n + ".png")


def C(s):
    """Calculator command in monospace."""
    return f'<font name="Mono" size="9.5">{s}</font>'


def part_head(key, title):
    return [CondPageBreak(160), Marker(key), Paragraph(title, h_part)]


def sec(t):
    return Paragraph(rich(t, 12.5), h_sec)


# ------------------------------------------------------------------ front
def front(m):
    title_st = ParagraphStyle("t", fontName="Sans-Bold", fontSize=24, leading=30, textColor=NAVY, alignment=TA_CENTER)
    pre_st = ParagraphStyle("pre", fontName="Sans", fontSize=12, leading=16, textColor=BLUE, alignment=TA_CENTER)
    sub_st = ParagraphStyle("sub", fontName="Sans", fontSize=11.5, leading=15, textColor=BLUE, alignment=TA_CENTER)
    s = [Spacer(1, 18), Paragraph("Statistics Handout 3", pre_st), Spacer(1, 6),
         Paragraph("Two-Variable Data and Regression", title_st), Spacer(1, 4),
         Paragraph("Two-way tables, scatterplots, correlation, regression lines, residuals and transformations",
                   sub_st),
         Spacer(1, 16)]
    s.append(box("What you will learn", [
        "* How to read a two-way table and decide whether two categorical variables are associated",
        "* How to make and describe a scatterplot (direction, form, strength, unusual points)",
        "* What the correlation <i>r</i> measures, how to compute it, and what it does <b>not</b> tell you",
        "* How to find, interpret and use the least-squares regression line, and why extrapolation is risky",
        "* How to use residuals, residual plots, $r^2$ and <i>s</i> to judge how well a line fits",
        "* How to read regression output from a computer",
        "* How outliers and high-leverage points can change a regression",
        "* How to straighten curved data with logarithms"], "key"))
    s.append(box("How to use this handout", [
        "Read each part in order. After each new idea there is a <b>Worked Example</b> with every step shown, "
        "followed by a <b>Checkpoint</b> of practice problems that go from easy to hard. Try every problem before you "
        "look at the answers.",
        "This handout uses ideas from Handouts 1 and 2: mean $\\bar{x}$, standard deviation $s_x$, and z-scores. "
        "Some problems ask you to use a graphing calculator; hand steps are shown where they help you understand. "
        "At the end there is a <b>Mixed Practice</b> set, a one-page <b>Summary</b>, and full <b>Answers</b> with "
        "steps."], "green"))
    head = Paragraph("Contents", ParagraphStyle("ch", fontName="Sans-Bold", fontSize=13, textColor=BLUE,
                                                spaceBefore=4, spaceAfter=6))
    s.append(head)
    toc = [("p1", "Part 1. Two Categorical Variables: Two-Way Tables"),
           ("p2", "Part 2. Two Quantitative Variables: Scatterplots"),
           ("p3", "Part 3. Correlation"), ("p4", "Part 4. The Least-Squares Regression Line"),
           ("p5", "Part 5. Residuals, Residual Plots, s and r-squared"),
           ("p6", "Part 6. Reading Computer Regression Output"),
           ("p7", "Part 7. Outliers, High-Leverage Points and Influential Points"),
           ("p8", "Part 8. Curved Data: Transforming to a Straight Line"), ("mx", "Mixed Practice"),
           ("sm", "Summary of Key Ideas"), ("an", "Answers with Steps")]
    for k, t in toc:
        s.append(TOCLine(t, m.get(k, 0)))
    s.append(PageBreak())
    return s


# ------------------------------------------------------------------ Part 1
def tw_table(rows, widths, caption_text, key=None):
    return table(rows, col_widths=widths, caption_text=caption_text, key=key)


def part1():
    s = part_head("p1", "Part 1. Two Categorical Variables: Two-Way Tables")
    s += [sec("1.1 Looking at two variables at once"),
          P("In Handouts 1 and 2 we studied <b>one variable</b> at a time. Many questions in statistics are about "
            "<b>two variables</b>: Do older students get to school differently from younger ones? Do students who "
            "study longer score higher? To answer such questions we look at the two variables <b>together</b>, for "
            "the same individuals."),
          P("When both variables are <b>categorical</b> (they put each individual into a group), we organize the "
            "data in a <b>two-way table</b>. Each <b>cell</b> of the table counts the individuals who are in one "
            "row group and one column group. The <b>row totals</b>, <b>column totals</b> and <b>grand total</b> are "
            "written around the edge.")]
    s.append(tw_table([
        ["School level", "Walk or bike", "Bus", "Car", "Total"],
        ["Middle school", "60", "90", "50", "200"],
        ["High school", "45", "105", "150", "300"],
        ["<b>Total</b>", "<b>105</b>", "<b>195</b>", "<b>200</b>", "<b>500</b>"]],
        [110, 80, 70, 70, 70], "How 500 students usually get to school", key="t_transport"))
    s += [P("For example, the cell \u201cHigh school, Car\u201d says that 150 of the 500 students are high school "
            "students who usually come to school by car."),
          sec("1.2 Marginal and joint distributions"),
          P("The totals at the edge (the margins) of the table describe <b>one variable at a time</b>."),
          *bullets(["The <b>marginal distribution</b> of a variable lists each of its categories with the proportion "
                    "(or percent) of <b>all</b> individuals in that category. Use a row or column of totals and divide "
                    "by the grand total.",
                    "A <b>joint relative frequency</b> is one cell divided by the grand total. It gives the proportion "
                    "of all individuals who are in <b>both</b> groups."])]
    s += example("1.1", "Marginal distributions", [
        "Use Table [[t_transport]]. (a) Find the marginal distribution of transport. (b) Find the marginal "
        "distribution of school level. (c) What proportion of all students are high school students who come by "
        "car?"], [
        side([labeled("(a)", "Divide each column total by 500: walk or bike $\\dfrac{105}{500} = 0.21$, bus "
                      "$\\dfrac{195}{500} = 0.39$, car $\\dfrac{200}{500} = 0.40$. So 21% walk or bike, 39% take "
                      "the bus and 40% come by car. The percents add to 100%."),
              labeled("(b)", "Middle school $\\dfrac{200}{500} = 0.40$ (40%); high school "
                      "$\\dfrac{300}{500} = 0.60$ (60%)."),
              labeled("(c)", "This is a joint relative frequency: $\\dfrac{150}{500} = 0.30$. 30% of all students "
                      "are high school students who come by car.")],
             [figure(F("bar_marginal"), "Bar graph of the marginal distribution of transport.",
                     width=TEXT_W * 0.40)], TEXT_W * 0.58)])
    s += [sec("1.3 Conditional distributions and association"),
          P("Marginal distributions describe each variable alone. They do <b>not</b> tell us whether the two "
            "variables are related. For that we compare groups using <b>conditional distributions</b>."),
          P("A <b>conditional distribution</b> describes one variable for only the individuals in <b>one group</b> "
            "of the other variable. For example, the conditional distribution of transport <b>among middle school "
            "students</b> uses only the middle school row, and divides by the row total, 200."),
          box("Association between categorical variables", [
              "Two categorical variables have an <b>association</b> if knowing the value of one variable helps "
              "predict the value of the other. In a two-way table, there is an association when the conditional "
              "distributions are <b>different</b> from group to group.",
              "If the conditional distributions are the <b>same</b> (or nearly the same) for every group, there is "
              "<b>no association</b>."], "key")]
    s += example("1.2", "Conditional distributions and association", [
        "Use Table [[t_transport]]. (a) Find the conditional distribution of transport for middle school students "
        "and for high school students. (b) Draw a graph to compare them. (c) Is there an association between "
        "school level and transport? (d) Among students who come by car, what percent are in high school?"], [
        labeled("(a)", "Divide each cell by its <b>row</b> total."),
        table([["Group", "Walk or bike", "Bus", "Car", "Total"],
               ["Middle school", "$\\dfrac{60}{200} = 30\\%$", "$\\dfrac{90}{200} = 45\\%$",
                "$\\dfrac{50}{200} = 25\\%$", "100%"],
               ["High school", "$\\dfrac{45}{300} = 15\\%$", "$\\dfrac{105}{300} = 35\\%$",
                "$\\dfrac{150}{300} = 50\\%$", "100%"]],
              col_widths=[100, 85, 85, 85, 55], caption_text=None),
        labeled("(b)", "A <b>segmented bar chart</b> draws one bar of height 100% for each group and splits it into "
                "the percents of the conditional distribution. A <b>mosaic plot</b> is the same, but the width of "
                "each bar shows how big the group is (here 40% and 60% of the students)."),
        side([figure(F("segmented"), "Segmented bar chart of transport by school level.", width=TEXT_W * 0.49,
                     key="f_seg")],
             [figure(F("mosaic"), "Mosaic plot of the same data.", width=TEXT_W * 0.49)], TEXT_W * 0.5),
        labeled("(c)", "<b>Yes.</b> The conditional distributions are clearly different. Half of the high school "
                "students come by car (50%), compared with only a quarter of the middle school students (25%). Middle "
                "school students are more likely to walk, bike or take the bus. Knowing a student's school level helps "
                "us predict how the student gets to school."),
        labeled("(d)", "Now we condition on the <b>column</b> \u201cCar\u201d: $\\dfrac{150}{200} = 0.75$. 75% of the "
                "students who come by car are high school students.")])
    s.append(box("Be careful", [
        "* Always ask: <b>percent of what?</b> \u201cPercent of high school students who come by car\u201d "
        "($\\dfrac{150}{300} = 50\\%$) is not the same as \u201cpercent of car riders who are in high school\u201d "
        "($\\dfrac{150}{200} = 75\\%$).",
        "* An association does not prove that one variable <b>causes</b> the other. High school students do not come "
        "by car <i>because</i> they are in high school; other things (such as having a driver's license) explain "
        "it."], "note"))
    s += checkpoint(1, [
        ("1.1", "A survey asked 240 adults whether they prefer to read the news online or in print.", [], [
            table([["Age group", "Online", "Print", "Total"], ["Under 40", "96", "24", "120"],
                   ["40 and over", "66", "54", "120"], ["<b>Total</b>", "<b>162</b>", "<b>78</b>", "<b>240</b>"]],
                  col_widths=[100, 70, 70, 70], caption_text="News survey for Problems 1.1 and 1.2",
                  key="t_news"),
            RP("(a)&nbsp;&nbsp;What proportion of all the adults prefer print?", part),
            RP("(b)&nbsp;&nbsp;What proportion of all the adults are under 40 <b>and</b> prefer online news?", part),
            RP("(c)&nbsp;&nbsp;Give the marginal distribution of age group.", part)]),
        ("1.2", "Use Table [[t_news]].",
         ["Find the conditional distribution of preferred format for each age group.",
          "Is there an association between age group and preferred format? Explain using your answer to (a).",
          "Of the adults who prefer print, what percent are 40 and over?"]),
        ("1.3", "Students at three schools were asked whether they eat breakfast every day. Use Figure [[f_bfast]].",
         [], [side([RP(f"({l})&nbsp;&nbsp;{t}", part) for l, t in zip("abc", [
             "Which school has the highest percent of students who answered \u201cNo\u201d?",
             "Compare the distributions for School A and School B.",
             "Is there an association between school and breakfast habit? Explain."])],
             [figure(F("breakfast"), "Segmented bar chart for Problem 1.3.", width=TEXT_W * 0.5,
                     key="f_bfast")], TEXT_W * 0.47)]),
        ("1.4", "A caf\u00e9 recorded the size and type of 300 drink orders: hot drinks were 40 small, 100 medium and "
                "60 large; cold drinks were 20 small, 50 medium and 30 large.",
         ["Make a two-way table with totals.",
          "Find the conditional distribution of size for hot drinks and for cold drinks.",
          "Is there an association between drink type and size? Explain."]),
        ("1.5", "A school has 800 students. 45% of them are in the music program. Among the music students, 60% also "
                "play a sport. Among the students who are not in the music program, 40% play a sport.",
         ["Make a two-way table (music: yes or no; sport: yes or no) with all totals.",
          "What percent of the students who play a sport are in the music program?",
          "Is there an association between being in music and playing a sport? Explain."])])
    return s


# ------------------------------------------------------------------ Part 2
def part2():
    s = part_head("p2", "Part 2. Two Quantitative Variables: Scatterplots")
    s += [sec("2.1 Explanatory and response variables"),
          P("Now both variables are <b>quantitative</b> (they are numbers we can measure). Often we hope that one "
            "variable helps explain or predict the other."),
          *bullets(["The <b>explanatory variable</b> (written <i>x</i>) is the variable that may help explain or "
                    "predict changes in the other variable.",
                    "The <b>response variable</b> (written <i>y</i>) is the variable that measures an outcome.",
                    "Sometimes there is no natural choice. For the height and weight of adults, either variable could "
                    "be <i>x</i>."]),
          P("For example, if we study how the age of a used car relates to its price, age is the explanatory variable "
            "and price is the response variable: we use age to predict price."),
          sec("2.2 Making a scatterplot"),
          P("A <b>scatterplot</b> shows two quantitative variables measured on the same individuals. Each individual "
            "is one point."),
          *bullets(["Put the explanatory variable on the horizontal axis (<i>x</i>) and the response variable on the "
                    "vertical axis (<i>y</i>). If there is no natural choice, either way is fine.",
                    "Label both axes with the variable name and units. Use an even scale on each axis; an axis does "
                    "not have to start at 0.",
                    "Plot one point for each individual, at (<i>x</i>, <i>y</i>)."]),
          sec("2.3 Describing a scatterplot"),
          P("Describe a scatterplot the way you described a histogram in Handout 1, but with four features. Always "
            "describe them <b>in context</b> (use the names of the variables)."),
          box("Four features of a scatterplot", [
              "* <b>Direction.</b> <b>Positive association</b>: larger values of <i>x</i> tend to go with larger "
              "values of <i>y</i> (the points go uphill from left to right). <b>Negative association</b>: larger "
              "values of <i>x</i> tend to go with smaller values of <i>y</i> (downhill). Or no clear direction.",
              "* <b>Form.</b> Do the points follow a straight line (<b>linear</b>), a curve (<b>curved</b> or "
              "nonlinear), or do they fall into groups (<b>clusters</b>)?",
              "* <b>Strength.</b> How closely do the points follow the form? <b>Strong</b> (close to the form), "
              "<b>moderate</b>, or <b>weak</b> (widely scattered).",
              "* <b>Unusual features.</b> <b>Outliers</b> (points far from the overall pattern) and clusters."],
              "key"),
          P("\u201cPositive association\u201d describes a <b>tendency</b>. It does not mean that every point with "
            "a larger <i>x</i> has a larger <i>y</i>.")]
    s += example("2.1", "Arm span and height", [
        "A class measured the arm span (fingertip to fingertip) and the height of 12 students, in centimeters. "
        "Make a scatterplot and describe it."], [
        table([["Arm span (cm)"] + [str(v) for v in [152, 156, 160, 162, 165, 167, 170, 173, 175, 178, 181, 186]],
               ["Height (cm)"] + [str(v) for v in [155, 157, 159, 165, 163, 170, 169, 175, 174, 180, 179, 188]]],
              col_widths=[78] + [33] * 12, caption_text=None, header=False, font_size=9),
        side([P("Arm span can be used to predict height, so arm span is <i>x</i> and height is <i>y</i>. The axes "
                "go from about 150 to 190 cm because that is where the data are."),
              P("<b>Description:</b> There is a <b>strong, positive, linear</b> association between arm span and "
                "height. Students with longer arm spans tend to be taller. There are no clear outliers.")],
             [figure(F("arm_scatter"), "Scatterplot of height against arm span.", width=TEXT_W * 0.46,
                     key="f_arm")], TEXT_W * 0.52)])
    s += example("2.2", "Describing four scatterplots", [
        "Describe each scatterplot in Figure [[f_desc4]] in context."], [
        figure(F("describe4"), "Four scatterplots for Worked Example 2.2.", width=TEXT_W * 0.82, key="f_desc4"),
        labeled("A:", "<b>Strong, negative, linear.</b> On colder days (lower temperature) a home uses more gas for "
                "heating. No outliers."),
        labeled("B:", "<b>Curved.</b> Fuel use goes down as speed rises to about 70 km/h and then goes up again. The "
                "pattern is quite strong, but there is no single direction, so we do not call it positive or "
                "negative."),
        labeled("C:", "<b>No association.</b> Knowing a student's shoe size does not help predict the math score."),
        labeled("D:", "<b>Moderate, positive, linear</b>: students who studied more hours tended to score higher. "
                "There is one <b>outlier</b>: a student who studied 9 hours but scored only about 42.")])
    s += checkpoint(2, [
        ("2.1", "For each pair, say which variable is explanatory and which is response, or say that either could be "
                "explanatory.",
         ["The amount of fertilizer given to a plant and the plant's height after a month.",
          "The number of errors a pianist makes in a recital and the hours the pianist practiced.",
          "The heights of a set of adult brothers and sisters (brother's height and sister's height)."]),
        ("2.2", "A caf\u00e9 recorded the temperature at noon and the number of hot drinks sold on 8 days.", [], [
            table([["Temperature (\u00b0F)", "40", "45", "50", "55", "60", "65", "70", "75"],
                   ["Hot drinks sold", "95", "85", "86", "72", "70", "58", "55", "46"]],
                  col_widths=[110] + [40] * 8, caption_text="Caf\u00e9 data for Problems 2.2 and 4.4", header=False,
                  key="t_cafe"),
            RP("(a)&nbsp;&nbsp;Which variable is explanatory? Make a scatterplot.", part),
            RP("(b)&nbsp;&nbsp;Describe the association in context.", part)]),
        ("2.3", "Figure [[f_carw]] shows the weight and the highway gas mileage of 19 cars.", [],
         [side([RP(f"({l})&nbsp;&nbsp;{t}", part) for l, t in zip("ab", [
             "Describe the relationship between the weight of a car and its highway gas mileage.",
             "Comment on any unusual point and suggest a reason for it."])],
             [figure(F("cp_carweight"), "Scatterplot for Problem 2.3.", width=TEXT_W * 0.46, key="f_carw")],
             TEXT_W * 0.52)]),
        ("2.4", "Kai solved the same type of puzzle 12 times and recorded his time on each attempt "
                "(Figure [[f_puz]]).", [], [side([RP(f"({l})&nbsp;&nbsp;{t}", part) for l, t in zip("ab", [
                    "Describe the direction, form and strength of the relationship.",
                    "Explain in words why the pattern has this form."])],
                    [figure(F("cp_puzzle"), "Scatterplot for Problem 2.4.", width=TEXT_W * 0.46, key="f_puz")],
                    TEXT_W * 0.52)]),
        ("2.5", "Figure [[f_clu]] shows the heights and weights of a group of second graders and their parents.", [],
         [side([RP(f"({l})&nbsp;&nbsp;{t}", part) for l, t in zip("ab", [
             "Describe the scatterplot. Be sure to mention the clusters.",
             "Why do the points fall into two clusters? Within the whole group, is the association positive or "
             "negative?"])],
             [figure(F("cp_clusters"), "Scatterplot for Problem 2.5.", width=TEXT_W * 0.46, key="f_clu")],
             TEXT_W * 0.52)])])
    return s


# ------------------------------------------------------------------ Part 3
def part3():
    s = part_head("p3", "Part 3. Correlation")
    s += [sec("3.1 What correlation measures"),
          P("Words like \u201cstrong\u201d and \u201cweak\u201d are not exact, and our eyes can be fooled by the scales "
            "of a graph. The <b>correlation</b> <i>r</i> is a number that measures the <b>direction</b> and "
            "<b>strength</b> of a <b>linear</b> relationship between two quantitative variables."),
          *bullets(["<i>r</i> is always between \u22121 and 1.",
                    "The <b>sign</b> gives the direction: <i>r</i> &gt; 0 for a positive association and <i>r</i> "
                    "&lt; 0 for a negative association.",
                    "The <b>size</b> gives the strength: values near 1 or \u22121 mean the points lie close to a "
                    "straight line; values near 0 mean a weak linear relationship. <i>r</i> = 1 or <i>r</i> = \u22121 "
                    "only when all points lie exactly on a line."]),
          figure(F("r_gallery"), "Scatterplots with different correlations. As <i>r</i> moves away from 0, the points "
                 "lie closer to a line.", width=TEXT_W * 0.8, key="f_gallery"),
          sec("3.2 Computing r"),
          P("Correlation uses z-scores from Handout 2. For <i>n</i> individuals with values "
            "($x_1$, $y_1$), ($x_2$, $y_2$), \u2026, ($x_n$, $y_n$):")]
    s.append(disp(r"r = \dfrac{1}{n-1}\sum \left(\dfrac{x_i - \bar{x}}{s_x}\right)\left(\dfrac{y_i - \bar{y}}{s_y}\right)", 12.5))
    s += [P("In words: change every <i>x</i> and every <i>y</i> into a z-score, multiply the two z-scores for each "
            "individual, add the products, and divide by $n - 1$.")]
    s += example("3.1", "Computing r by hand", [
        "Five students recorded the hours they studied for a test and their score:",
        table([["Hours studied, <i>x</i>", "1", "2", "4", "6", "7"],
               ["Test score, <i>y</i>", "60", "68", "72", "84", "86"]],
              col_widths=[120, 45, 45, 45, 45, 45], caption_text=None, header=False),
        "Find the correlation <i>r</i>."], [
        labeled("Step 1.", "Means and standard deviations (as in Handout 1): $\\bar{x} = 4$, $s_x \\approx 2.550$, "
                "$\\bar{y} = 74$, $s_y \\approx 10.954$."),
        side([labeled("Step 2.", "Find each z-score and multiply (see the table at right). For the first "
                      "student:"),
              RP("$z_x = \\dfrac{1 - 4}{2.550} \\approx {-}1.176$&nbsp;&nbsp;&nbsp;and&nbsp;&nbsp;&nbsp;"
                 "$z_y = \\dfrac{60 - 74}{10.954} \\approx {-}1.278$", step),
              P("Do the same for the other four students."),
              labeled("Step 3.", "$r = \\dfrac{3.937}{5 - 1} = \\dfrac{3.937}{4} \\approx 0.984$"),
              P("There is a very strong, positive, linear relationship between hours studied and test score. A calculator "
                "gives <i>r</i> = 0.9847. The small difference comes from rounding the z-scores to three decimal places.")],
             [table([["<i>x</i>", "<i>y</i>", "<i>z<sub>x</sub></i>", "<i>z<sub>y</sub></i>",
                     "<i>z<sub>x</sub></i> \u00b7 <i>z<sub>y</sub></i>"],
               ["1", "60", "\u22121.176", "\u22121.278", "1.503"],
               ["2", "68", "\u22120.784", "\u22120.548", "0.430"],
               ["4", "72", "0", "\u22120.183", "0"],
               ["6", "84", "0.784", "0.913", "0.716"],
               ["7", "86", "1.176", "1.095", "1.288"],
               ["", "", "", "<b>Sum</b>", "<b>3.937</b>"]],
              col_widths=[34, 34, 56, 56, 64], caption_text=None)], TEXT_W * 0.50),
        box("On a graphing calculator (TI-83/84)", [
            f"Put the <i>x</i> values in L1 and the <i>y</i> values in L2. Turn on {C('DiagnosticOn')} once (press "
            f"{C('2nd')} {C('0')} for the catalog). Then press {C('STAT')}, choose {C('CALC')}, then "
            f"{C('8:LinReg(a+bx)')}, and enter L1, L2. The screen shows <i>r</i> (and other numbers we use in Part "
            "4)."], "green")])
    s += [side([P("<b>Why it works.</b> Look back at the table in Worked Example 3.1. A point that is above the mean in both variables has two positive z-scores, so "
                  "its product is positive. A point below the mean in both variables has two negative z-scores, and "
                  "the product is again positive. Points in the other two corners give negative products."),
                P("When most points are in the \u201cboth above\u201d and \u201cboth below\u201d corners, the sum is "
                  "positive and <i>r</i> &gt; 0. When most are in the other two corners, <i>r</i> &lt; 0.")],
               [figure(F("quadrants"), "The lines $x = \\bar{x}$ and $y = \\bar{y}$ split the plot into four "
                       "corners.", width=TEXT_W * 0.45, key="f_quad")], TEXT_W * 0.53)]
    s += [sec("3.3 Facts about correlation"),
          *bullets(["<i>r</i> has <b>no units</b>. Changing units (for example centimeters to inches, or \u00b0C to "
                    "\u00b0F) does <b>not</b> change <i>r</i>, because z-scores do not change.",
                    "Switching <i>x</i> and <i>y</i> does <b>not</b> change <i>r</i>.",
                    "<i>r</i> measures only <b>linear</b> relationships. A strong curved relationship can have "
                    "<i>r</i> near 0. Always look at the scatterplot first.",
                    "<i>r</i> is <b>not resistant</b>: one outlier can change it a lot (like the mean).",
                    "<i>r</i> is a number with no direct percent meaning: <i>r</i> = 0.5 does not mean \u201c50% of "
                    "the points\u201d or \u201chalf as strong as 1\u201d."]),
          figure(F("r_cautions"), "Two warnings. Left: the points follow a perfect curve, yet <i>r</i> = 0. Right: "
                 "the 14 points on the left have <i>r</i> = 0, but one outlier makes <i>r</i> = 0.81.",
                 width=TEXT_W * 0.8, key="f_caut"),
          box("Correlation does not mean causation", [
              "A strong correlation shows that two variables move together. It does not prove that changes in "
              "<i>x</i> <b>cause</b> changes in <i>y</i>.",
              "Often a <b>lurking variable</b> (a variable not in the study) affects both. Across a summer, ice cream "
              "sales and the number of swimming accidents are positively correlated. Ice cream does not cause "
              "accidents: hot weather increases both. Only a well-designed experiment (Handout 4) can show cause "
              "and effect."], "note")]
    s += example("3.2", "Using the facts about r", [
        "(a) For the students in Worked Example 2.1, <i>r</i> = 0.981 for arm span and height measured in "
        "centimeters. What is <i>r</i> if both are measured in inches? (b) For the speed and fuel data in panel B "
        "of Figure [[f_desc4]], <i>r</i> \u2248 0.08. Does that mean speed and fuel use are not related? "
        "(c) In a town, the number of firefighters sent to a fire and the amount of damage have <i>r</i> = 0.8. "
        "Does sending more firefighters cause more damage?"], [
        labeled("(a)", "Still <b>0.981</b>. Changing units does not change <i>r</i>."),
        labeled("(b)", "<b>No.</b> The relationship is strong but curved. <i>r</i> only measures how close the points "
                "are to a <b>straight line</b>, so it is near 0 here."),
        labeled("(c)", "<b>No.</b> A lurking variable explains it: <b>the size of the fire</b>. Bigger fires cause more "
                "damage and also cause more firefighters to be sent.")])
    s += checkpoint(3, [
        ("3.1", "Match each scatterplot in Figure [[f_match]] with its correlation: "
                "<i>r</i> = \u22120.95, \u22120.4, 0.1, 0.75.", [],
         [figure(F("cp_match"), "Scatterplots for Problem 3.1.", width=TEXT_W * 0.85, key="f_match")]),
        ("3.2", "Say whether each statement is true or false, and explain.",
         ["<i>r</i> = \u22120.9 shows a weaker linear relationship than <i>r</i> = 0.5.",
          "If every <i>x</i> value is doubled, the correlation doubles.",
          "If <i>r</i> = 0, there is no relationship of any kind between <i>x</i> and <i>y</i>.",
          "The correlation between weight in kilograms and height in centimeters is measured in kg per cm."]),
        ("3.3", "For the children in an elementary school, shoe size and reading score have a strong positive "
                "correlation. Does having bigger feet make a child read better? Name a lurking variable and explain "
                "how it affects both variables."),
        ("3.4", "Use a calculator.",
         [], [table([["<i>x</i>", "1", "2", "3", "4", "5", "6"], ["<i>y</i>", "2", "3", "5", "4", "6", "7"]],
                    col_widths=[60, 40, 40, 40, 40, 40, 40], caption_text=None, header=False),
              RP("(a)&nbsp;&nbsp;Find the correlation <i>r</i>.", part),
              RP("(b)&nbsp;&nbsp;Add the point (12, 2) and find <i>r</i> again.", part),
              RP("(c)&nbsp;&nbsp;What does this show about correlation and outliers?", part)]),
        ("3.5", "Compute <i>r</i> by hand for these data, and check with a calculator. "
                "(Hint: $\\bar{x} = 3$ and $\\bar{y} = 6$.)", [], [
            table([["<i>x</i>", "1", "2", "3", "4", "5"], ["<i>y</i>", "3", "5", "4", "8", "10"]],
                  col_widths=[60, 40, 40, 40, 40, 40], caption_text=None, header=False)])])
    return s


# ------------------------------------------------------------------ Part 4
def part4():
    s = part_head("p4", "Part 4. The Least-Squares Regression Line")
    s += [sec("4.1 Regression lines and prediction"),
          P("When a scatterplot shows a linear relationship, we can summarize it with a line and use the line to "
            "<b>predict</b> <i>y</i> from <i>x</i>. A <b>regression line</b> is written")]
    s.append(disp(r"\hat{y} = a + bx", 13))
    s += [*bullets(["$\\hat{y}$ (read \u201c<i>y</i>-hat\u201d) is the <b>predicted value</b> of <i>y</i> for a given "
                    "<i>x</i>. The hat reminds us it is a prediction, not an actual data value.",
                    "<i>b</i> is the <b>slope</b>: the predicted change in <i>y</i> when <i>x</i> goes up by 1.",
                    "<i>a</i> is the <b><i>y</i>-intercept</b>: the predicted value of <i>y</i> when <i>x</i> = 0."]),
          P("This is the same as <i>y</i> = <i>mx</i> + <i>b</i> from algebra, but statistics books put the intercept "
            "first and call the slope <i>b</i>. Be careful not to mix them up."),
          box("How to interpret slope and intercept in context", [
              "* <b>Slope:</b> \u201cFor each increase of 1 [unit of x] in [x], the <b>predicted</b> [y] increases (or "
              "decreases) by [b] [units of y].\u201d",
              "* <b><i>y</i>-intercept:</b> \u201cWhen [x] = 0, the <b>predicted</b> [y] is [a] [units of y].\u201d "
              "If <i>x</i> = 0 is far outside the data or makes no sense, say that the intercept has no practical "
              "meaning.",
              "* Always say <b>predicted</b>: the line describes a tendency, not what happens to every individual."],
              "key")]
    s += example("4.1", "Used cars", [
        "A dealer recorded the age (in years) and price (in thousands of dollars) of 12 used cars of the same model. "
        "The regression line is $\\hat{y} = 25.52 - 1.387x$, where <i>x</i> = age and $\\hat{y}$ = predicted price.",
        figure(F("car_line"), "Age and price of 12 used cars with the regression line.", width=TEXT_W * 0.56,
               key="f_car"),
        "(a) Interpret the slope. (b) Interpret the <i>y</i>-intercept. (c) Predict the price of a 4-year-old car. "
        "(d) Use the line to predict the price of a 20-year-old car. Is this a sensible prediction?"], [
        labeled("(a)", "<i>b</i> = \u22121.387. For each additional year of age, the predicted price of the car "
                "<b>decreases</b> by 1.387 thousand dollars, that is, by about 1,387 dollars."),
        labeled("(b)", "<i>a</i> = 25.52. The predicted price of a car that is 0 years old (a new car) is 25.52 thousand "
                "dollars, about 25,520 dollars. This makes sense here, because age 0 is just outside the data."),
        labeled("(c)", "$\\hat{y} = 25.52 - 1.387(4) = 25.52 - 5.548 = 19.972$. The predicted price is about "
                "<b>19,970 dollars</b>."),
        labeled("(d)", "$\\hat{y} = 25.52 - 1.387(20) = 25.52 - 27.74 = -2.22$, a <b>negative price</b>, which is "
                "impossible. The data only go from 1 to 10 years, and we do not know that the line continues far "
                "beyond them.")])
    s.append(box("Extrapolation", [
        "Using a regression line to predict far outside the range of the <i>x</i> values in the data is called "
        "<b>extrapolation</b>. Such predictions are often wrong, because the pattern may change outside the data. "
        "Make predictions only for <i>x</i> values inside (or very close to) the range of the data."], "note"))
    s += [sec("4.2 Residuals and the least-squares idea"),
          P("Many lines could be drawn through a scatterplot. Which one is best? We look at how far each point is "
            "from the line, measured <b>vertically</b>, because we are predicting <i>y</i>."),
          side([P("A <b>residual</b> is the difference between an actual value of <i>y</i> and the value predicted by "
                  "the line:"),
                disp(r"\mathrm{residual} = y - \hat{y}", 12),
                P("A positive residual means the point is <b>above</b> the line (the line predicted too low). A "
                  "negative residual means the point is <b>below</b> the line."),
                P("The <b>least-squares regression line</b> (LSRL) is the line that makes the <b>sum of the squared "
                  "residuals</b> as small as possible. Squaring makes all the residuals positive and gives large "
                  "misses more weight.")],
               [figure(F("resid_segments"), "Each red segment is a residual.", width=TEXT_W * 0.45,
                       key="f_seg_res")], TEXT_W * 0.53),
          sec("4.3 Formulas for the least-squares line"),
          P("The least-squares line can be found from five summary numbers: $\\bar{x}$, $s_x$, $\\bar{y}$, $s_y$ and "
            "<i>r</i>.")]
    s.append(box("Least-squares regression line $\\hat{y} = a + bx$", [
        disp(r"b = r\,\dfrac{s_y}{s_x} \qquad\qquad a = \bar{y} - b\,\bar{x}", 12.5, 2),
        "* The line always passes through the point ($\\bar{x}$, $\\bar{y}$).",
        "* The slope has the same sign as <i>r</i>.",
        "* If <i>x</i> is one standard deviation above its mean, the predicted <i>y</i> is only <i>r</i> standard "
        "deviations above its mean. Because <i>r</i> is between \u22121 and 1, predictions are pulled toward the "
        "mean of <i>y</i>. This is called <b>regression to the mean</b>."], "key"))
    s += example("4.2", "The line from summary statistics", [
        "In a class, midterm scores (<i>x</i>) and final exam scores (<i>y</i>) have $\\bar{x} = 72$, $s_x = 10$, "
        "$\\bar{y} = 75$, $s_y = 12$ and <i>r</i> = 0.6. (a) Find the least-squares line for predicting the final "
        "score from the midterm score. (b) Predict the final score of a student who scored 90 on the midterm. "
        "(c) How many standard deviations above the mean are the midterm score 90 and the predicted final score?"], [
        labeled("(a)", "$b = r\\,\\dfrac{s_y}{s_x} = 0.6 \\times \\dfrac{12}{10} = 0.72$ and "
                "$a = \\bar{y} - b\\,\\bar{x} = 75 - 0.72(72) = 75 - 51.84 = 23.16$."),
        P("The line is $\\hat{y} = 23.16 + 0.72x$."),
        labeled("(b)", "$\\hat{y} = 23.16 + 0.72(90) = 23.16 + 64.8 = 87.96$. The predicted final score is about "
                "<b>88</b>."),
        labeled("(c)", "Midterm: $\\dfrac{90 - 72}{10} = 1.8$ standard deviations above the mean. Predicted final: "
                "$\\dfrac{87.96 - 75}{12} = 1.08$ standard deviations above the mean, which is $0.6 \\times 1.8$. "
                "The prediction is closer to the mean: regression to the mean.")])
    s += example("4.3", "Using a calculator, and a note on rounding", [
        "Find the least-squares line for the study data in Worked Example 3.1 (hours studied and test score) in two "
        "ways: with the formulas, and with a calculator."], [
        labeled("Formulas:", "$b = 0.984 \\times \\dfrac{10.954}{2.550} \\approx 4.227$ and "
                "$a = 74 - 4.227(4) \\approx 57.09$, so $\\hat{y} = 57.09 + 4.227x$."),
        labeled("Calculator:", f"{C('LinReg(a+bx) L1, L2')} gives a = 57.0769 and b = 4.2308, so "
                "$\\hat{y} = 57.08 + 4.231x$."),
        P("The two lines are almost the same. The formula answer is a little different because we rounded <i>r</i>, "
          "$s_x$ and $s_y$ along the way. That is fine. To get closer, keep at least four decimal places in the "
          "middle of a calculation, or use the calculator's values. From now on we use the calculator line "
          "$\\hat{y} = 57.08 + 4.231x$. In this handout, answers from the formulas use the rounded numbers shown, "
          "and calculator answers are given in full.")])
    s += checkpoint(4, [
        ("4.1", "For a sample of houses in one town, the regression line $\\hat{y} = 48 + 0.135x$ predicts the price "
                "$\\hat{y}$ (in thousands of dollars) from the size <i>x</i> (in square feet). The houses in the data "
                "range from 900 to 3,200 square feet.",
         ["Interpret the slope in context.",
          "Does the <i>y</i>-intercept have a practical meaning here? Explain.",
          "Predict the price of a house of 1,800 square feet."]),
        ("4.2", "Data on children from 3 to 10 years old give the line $\\hat{y} = 76 + 6.2x$, where <i>x</i> is age "
                "in years and $\\hat{y}$ is predicted height in centimeters.",
         ["Predict the height of an 8-year-old child.",
          "Predict the height of a 30-year-old adult. Why is this prediction not reasonable?"]),
        ("4.3", "On a set of days, the temperature at noon (<i>x</i>, in \u00b0C) and the number of bowls of hot soup "
                "sold at a school (<i>y</i>) have $\\bar{x} = 20$, $s_x = 4$, $\\bar{y} = 50$, $s_y = 6$ and "
                "<i>r</i> = \u22120.8.",
         ["Find the least-squares regression line.", "Predict the number of bowls sold on a day when it is 25 \u00b0C."]),
        ("4.4", "Use the caf\u00e9 data in Table [[t_cafe]] and a calculator.",
         ["Find the least-squares regression line for predicting hot drinks sold from temperature.",
          "Interpret the slope in context.",
          "Predict the number of hot drinks sold on a 62 \u00b0F day."]),
        ("4.5", "The least-squares line for predicting <i>y</i> from <i>x</i> has slope 2. The means are "
                "$\\bar{x} = 10$ and $\\bar{y} = 30$, the correlation is <i>r</i> = 0.5, and $s_x = 3$.",
         ["Find the <i>y</i>-intercept <i>a</i>. (Hint: the line passes through ($\\bar{x}$, $\\bar{y}$).)",
          "Find $s_y$."])])
    return s
