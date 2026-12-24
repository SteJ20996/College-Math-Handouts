"""Front matter and Parts 1-4 of Statistics Handout 2."""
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
    s = [Spacer(1, 18), Paragraph("Statistics Handout 2", pre_st), Spacer(1, 6),
         Paragraph("Measuring Position and the Normal Distribution", title_st), Spacer(1, 4),
         Paragraph("Percentiles, z-scores, changing data, density curves and normal calculations", sub_st),
         Spacer(1, 16)]
    s.append(box("What you will learn", [
        "* How to find and read percentiles, and how to use a cumulative relative frequency graph",
        "* How to compute a z-score and use it to compare values from different distributions",
        "* What happens to center, spread and shape when you add to or multiply every value",
        "* What a density curve is, and why area under the curve means proportion",
        "* How to use the 68–95–99.7 rule for normal distributions",
        "* How to find normal proportions with a z-table and with a calculator, and how to work backward",
        "* How to decide whether a set of data is close to normal"], "key"))
    s.append(box("How to use this handout", [
        "Read each part in order. After each new idea there is a <b>Worked Example</b> with every step shown, "
        "followed by a <b>Checkpoint</b> of practice problems that go from easy to hard. Try every problem before you "
        "look at the answers.",
        "This handout builds on Handout 1 (mean, median, standard deviation, quartiles, IQR, shape). For normal "
        "calculations you can use the <b>standard normal table</b> in the Appendix or a graphing calculator; the "
        "answers show both. At the end there is a <b>Mixed Practice</b> set, a one-page <b>Summary</b>, and full "
        "<b>Answers</b> with steps."], "green"))
    head = Paragraph("Contents", ParagraphStyle("ch", fontName="Sans-Bold", fontSize=13, textColor=BLUE,
                                                spaceBefore=4, spaceAfter=6))
    s.append(head)
    toc = [("p1", "Part 1. Measuring Position: Percentiles"), ("p2", "Part 2. z-Scores: Measuring Position in Standard Deviations"),
           ("p3", "Part 3. How Changing the Data Changes the Summary"), ("p4", "Part 4. Density Curves"),
           ("p5", "Part 5. Normal Distributions and the 68–95–99.7 Rule"),
           ("p6", "Part 6. Finding Normal Proportions"), ("p7", "Part 7. Working Backward: From a Proportion to a Value"),
           ("p8", "Part 8. Is the Distribution Close to Normal?"), ("mx", "Mixed Practice"),
           ("sm", "Summary of Key Ideas"), ("ap", "Appendix: Standard Normal Table"), ("an", "Answers with Steps")]
    for k, t in toc:
        s.append(TOCLine(t, m.get(k, 0)))
    s.append(PageBreak())
    return s


# ------------------------------------------------------------------ Part 1
SCORES = [55, 61, 64, 67, 70, 72, 73, 75, 76, 78, 79, 80, 81, 82, 83, 84, 85, 85, 86, 88, 89, 90, 92, 94, 97]


def part1():
    s = part_head("p1", "Part 1. Measuring Position: Percentiles")
    s += [sec("1.1 Where does one value stand?"),
          P("In Handout 1 we described a whole distribution: its shape, center and spread. Now we ask a different "
            "question: <b>where does one individual stand</b> compared with the rest? A score of 80 on a test means "
            "little by itself. It is a great score if most students scored in the 60s, and a weak score if most "
            "students scored in the 90s."),
          P("Statistics has two main tools for describing the position of one value: <b>percentiles</b> (this part) "
            "and <b>z-scores</b> (Part 2)."),
          sec("1.2 Percentiles"),
          P("The <b>pth percentile</b> of a distribution is the value with <b>p percent</b> of the observations "
            "<b>less than</b> it. To find the percentile of one value, count how many values are less than it and "
            "divide by the total number of values:")]
    s.append(disp(r"\mathrm{percentile} = \dfrac{\mathrm{number\ of\ values\ less\ than\ it}}{\mathrm{total\ number\ of\ values}} \times 100\%"))
    s.append(box("Two things to remember", [
        "* A percentile is a <b>position</b>, not a test score. Scoring at the 80th percentile does not mean you got "
        "80% of the questions right. It means your score was higher than 80% of the scores.",
        "* Some books count the values <b>at or below</b> a value instead of the values <b>less than</b> it. For large "
        "data sets the two answers are almost the same. In this handout we always use <b>less than</b>.",
        "* The quartiles are close to special percentiles: Q1 is near the 25th percentile, the median is near the "
        "50th percentile, and Q3 is near the 75th percentile."], "note"))
    s += example("1.1", "Finding percentiles in a data set", [
        "Here are the test scores of 25 students, in order:",
        "&nbsp;&nbsp;&nbsp;&nbsp;55, 61, 64, 67, 70, 72, 73, 75, 76, 78, 79, 80, 81, 82, 83, 84, 85, 85, 86, 88, 89, 90, "
        "92, 94, 97",
        "(a) Maya scored 86. What is her percentile? (b) Two students scored 85. What is their percentile? "
        "(c) Which score is at the 40th percentile?"], [
        labeled("(a)", "Count the scores less than 86: 55 up to the two 85s gives 18 scores."),
        disp(r"\dfrac{18}{25} \times 100\% = 72\%"),
        P("Maya's score is at the <b>72nd percentile</b>: 72% of the students scored lower than she did."),
        labeled("(b)", "There are 16 scores less than 85, so both students are at the "
                "$\\dfrac{16}{25} \\times 100\\% = 64\\%$ point, the <b>64th percentile</b>. Equal scores always have "
                "equal percentiles."),
        labeled("(c)", "We need 40% of the 25 scores, that is $0.40 \\times 25 = 10$ scores, to be less than it. "
                "The 10 lowest scores are 55 up to 78, so the 11th score, <b>79</b>, is at the 40th percentile.")])
    s += [sec("1.3 Cumulative relative frequency graphs"),
          P("When a data set is large, it is often given as a frequency table with classes (bins), like the tables "
            "used for histograms in Handout 1. A <b>cumulative relative frequency graph</b> (also called an "
            "<b>ogive</b>, said \u201cOH-jive\u201d) lets us read percentiles from such a table."),
          P("<b>How to make one.</b> (1) For each class, add up the counts of that class and all classes before it: "
            "this is the <b>cumulative frequency</b>. (2) Divide by the total to get the <b>cumulative relative "
            "frequency</b>. (3) Plot each cumulative relative frequency above the <b>right end</b> (upper end) of its "
            "class, start with 0% at the left end of the first class, and join the points with straight lines.")]
    s.append(table([
        ["Commute time (minutes)", "Frequency", "Cumulative frequency", "Cumulative relative frequency"],
        ["0 to &lt;10", "8", "8", "$\\dfrac{8}{80} = 0.100$"],
        ["10 to &lt;20", "18", "8 + 18 = 26", "$\\dfrac{26}{80} = 0.325$"],
        ["20 to &lt;30", "24", "26 + 24 = 50", "$\\dfrac{50}{80} = 0.625$"],
        ["30 to &lt;40", "14", "64", "$\\dfrac{64}{80} = 0.800$"],
        ["40 to &lt;50", "9", "73", "$\\dfrac{73}{80} = 0.9125$"],
        ["50 to &lt;60", "5", "78", "$\\dfrac{78}{80} = 0.975$"],
        ["60 to &lt;70", "2", "80", "$\\dfrac{80}{80} = 1.000$"]],
        col_widths=[120, 70, 120, 150], caption_text="Commute times of 80 workers", key="t_commute"))
    s.append(figure(F("ogive_commute"), "Cumulative relative frequency graph for Table [[t_commute]]. The dashed lines show the "
                    "readings in Worked Example 1.2.", width=TEXT_W * 0.72, key="f_commute"))
    s += example("1.2", "Reading a cumulative relative frequency graph", [
        "Use Figure [[f_commute]]. (a) What percentile is a commute of 40 minutes? (b) Estimate the median commute time. "
        "(c) Estimate the IQR."], [
        labeled("(a)", "Go up from 40 on the horizontal axis to the graph, then across: the height is 80%. A commute of "
                "40 minutes is at the <b>80th percentile</b>: 80% of the workers have shorter commutes."),
        labeled("(b)", "The median is the 50th percentile. Go across from 50% to the graph, then down: about "
                "<b>26 minutes</b>."),
        labeled("(c)", "Q1 is the 25th percentile and Q3 is the 75th percentile. Reading the graph the same way gives "
                "Q1 \u2248 17 minutes and Q3 \u2248 37 minutes, so IQR \u2248 37 \u2212 17 = <b>20 minutes</b>."),
        P("Readings from a graph are estimates, so answers within a minute or two are fine.")])
    s += checkpoint(1, [
        ("1.1", "There are 30 students in a class, Leo included. The heights of 24 of them are less than Leo's height. "
                "What is Leo's percentile for height?"),
        ("1.2", "Nina's reaction time in a video game test is at the 15th percentile. (a) Explain what this means. "
                "(b) In a reaction time test, a smaller time is better. Is the 15th percentile a good result here?"),
        ("1.3", "The numbers of push-ups done by 20 students, in order: 8, 12, 15, 15, 18, 20, 21, 23, 24, 25, 26, 28, "
                "30, 31, 33, 35, 38, 40, 44, 52.",
         ["Find the percentile of the student who did 30 push-ups.",
          "Find the percentile of each student who did 15 push-ups.",
          "Which number of push-ups is at the 90th percentile?"]),
        ("1.4", "Figure [[f_run]] shows the finishing times of 120 runners in a 5 km race.", [],
         [side([RP(f"({l})&nbsp;&nbsp;{t}", part) for l, t in zip("abcd", [
             "What percent of the runners finished in less than 35 minutes?",
             "Estimate the median finishing time.",
             "One runner is at the 90th percentile. About what was her time? Did she run faster or slower than most "
             "runners?",
             "Estimate the IQR of the finishing times."])],
               [figure(F("ogive_run"), "Graph for Problem 1.4", width=TEXT_W * 0.44,
                       key="f_run")], TEXT_W * 0.54)]),
        ("1.5", "In a class of 25 students with no tied scores, what is the highest percentile that any student can "
                "have? What is the lowest? Explain why no student can be at the 100th percentile.")])
    return s


# ------------------------------------------------------------------ Part 2
def part2():
    s = part_head("p2", "Part 2. z-Scores: Measuring Position in Standard Deviations")
    s += [sec("2.1 Standardizing a value"),
          P("A percentile tells us what fraction of the data lies below a value. A <b>z-score</b> tells us how far "
            "a value is from the mean, measured in <b>standard deviations</b>. Changing a value into a z-score is "
            "called <b>standardizing</b>.")]
    s.append(disp(r"z = \dfrac{\mathrm{value} - \mathrm{mean}}{\mathrm{standard\ deviation}}", 12.5))
    s += [P("For a data set (a sample) this is $z = \\dfrac{x - \\bar{x}}{s}$. For a population or a density curve "
            "(Part 4) it is $z = \\dfrac{x - \\mu}{\\sigma}$. The idea is the same."),
          P("How to read a z-score:"),
          *bullets(["The <b>sign</b> tells the direction: z is <b>positive</b> for a value above the mean, "
                    "<b>negative</b> for a value below the mean, and <b>0</b> for a value equal to the mean.",
                    "The <b>size</b> tells the distance: z = 1.5 means 1.5 standard deviations above the mean; "
                    "z = \u22122 means 2 standard deviations below the mean.",
                    "A z-score has <b>no units</b>, because the units cancel when we divide."])]
    s.append(figure(F("zscale"), "Test scores with mean 78 and standard deviation 6. Each step of 6 points is one "
                    "standard deviation, so it changes z by 1.", width=TEXT_W * 0.78))
    s += example("2.1", "Computing z-scores", [
        "A test has mean 78 and standard deviation 6. Find the z-score of each student and explain what it means: "
        "Ari scored 90, Bea scored 72, Cal scored 78, and Dev scored 81."], [
        labeled("Ari:", "$z = \\dfrac{90 - 78}{6} = \\dfrac{12}{6} = 2$. Ari scored 2 standard deviations above the mean."),
        labeled("Bea:", "$z = \\dfrac{72 - 78}{6} = \\dfrac{-6}{6} = -1$. Bea scored 1 standard deviation below the mean."),
        labeled("Cal:", "$z = \\dfrac{78 - 78}{6} = 0$. Cal scored exactly the mean."),
        labeled("Dev:", "$z = \\dfrac{81 - 78}{6} = \\dfrac{3}{6} = 0.5$. Dev scored half a standard deviation above "
                "the mean.")])
    s += [sec("2.2 Comparing values from different distributions"),
          P("z-scores are most useful for comparing values that come from <b>different</b> distributions, such as "
            "scores on two different tests. The raw scores cannot be compared directly, but their z-scores can: the "
            "larger z-score is the one that stands out more compared with its own group.")]
    s += example("2.2", "Which result is better?", [
        "Dana scored 82 on a chemistry test where the class mean was 74 and the standard deviation was 5. She scored "
        "86 on a history test where the class mean was 80 and the standard deviation was 6. On which test did she do "
        "better compared with her classmates?"], [
        labeled("Chemistry:", "$z = \\dfrac{82 - 74}{5} = \\dfrac{8}{5} = 1.6$"),
        labeled("History:", "$z = \\dfrac{86 - 80}{6} = \\dfrac{6}{6} = 1.0$"),
        P("Her chemistry score is 1.6 standard deviations above its mean, while her history score is only 1.0 "
          "standard deviation above its mean. Compared with her classmates, Dana did <b>better on the chemistry "
          "test</b>, even though her raw history score was higher.")])
    s += [sec("2.3 Working backward from a z-score"),
          P("If we know a z-score, we can find the value by solving the formula for the value:")]
    s.append(disp(r"\mathrm{value} = \mathrm{mean} + z \times \mathrm{standard\ deviation}"))
    s += example("2.3", "From z-score back to value", [
        "On a test with mean 70 and standard deviation 8, Eli's z-score was \u22121.5. What was his score?"], [
        P("value = $70 + (-1.5)(8) = 70 - 12 = 58$. Eli scored <b>58</b>."),
        P("Check: $\\dfrac{58 - 70}{8} = \\dfrac{-12}{8} = -1.5$. \u2713")])
    s += checkpoint(2, [
        ("2.1", "A data set has mean 50 and standard deviation 4. Find the z-score of each value: (a) 58 (b) 44 "
                "(c) 50 (d) 51."),
        ("2.2", "The z-score of a newborn baby's weight is \u22120.8. Explain in words what this tells you."),
        ("2.3", "The heights of the players in a basketball league have mean 196 cm and standard deviation 7 cm. "
                "(a) What is the height of a player with z = 1.4? (b) What is the height of a player with z = \u22122?"),
        ("2.4", "Ali ran 100 m in 11.2 seconds; in his league the mean time is 11.8 s and the standard deviation is "
                "0.4 s. Ben ran 200 m in 23.0 seconds; in his league the mean time is 24.1 s and the standard deviation "
                "is 0.5 s. Find both z-scores. Who did better compared with his own league? (Careful: a smaller time "
                "is better.)"),
        ("2.5", "On a quiz, Kim scored 88 and her z-score was 1.5. Jay scored 72 and his z-score was \u22120.5. "
                "Find the mean and the standard deviation of the quiz scores.")])
    return s


# ------------------------------------------------------------------ Part 3
def part3():
    s = part_head("p3", "Part 3. How Changing the Data Changes the Summary")
    s += [P("We often change every value in a data set in the same way: we add a fee, convert units, or apply a "
            "formula. Do we have to recompute everything? No. There are simple rules."),
          sec("3.1 Adding or subtracting a constant"),
          P("If we <b>add</b> the same number <i>a</i> to every value (or subtract it):"),
          *bullets(["<b>Center and position</b> (mean, median, quartiles, percentiles, min, max) all go up by <i>a</i> "
                    "(or down, if we subtract).",
                    "<b>Spread</b> (range, IQR, standard deviation) does <b>not</b> change. Every value moves the same "
                    "distance, so the distances between values stay the same.",
                    "<b>Shape</b> does not change."]),
          sec("3.2 Multiplying or dividing by a constant"),
          P("If we <b>multiply</b> every value by the same positive number <i>b</i> (or divide by it):"),
          *bullets(["<b>Center and position</b> are multiplied by <i>b</i>.",
                    "<b>Spread</b> (range, IQR, standard deviation) is also multiplied by <i>b</i>.",
                    "<b>Shape</b> does not change."])]
    s.append(figure(F("transform"), "Adding 10 moves every value (and the mean) to the right but keeps the spread. "
                    "Multiplying by 2 doubles the mean and also doubles the spread.", width=TEXT_W * 0.78))
    s.append(box("The rule in one line", [
        "If every value is changed by $y = a + bx$ with $b > 0$, then",
        disp(r"\mathrm{mean}_y = a + b \cdot \mathrm{mean}_x \qquad \mathrm{SD}_y = b \cdot \mathrm{SD}_x", 11.5, 2),
        "The same rule as the mean holds for the median, quartiles and percentiles. The same rule as the SD holds for "
        "the range and the IQR. Notice that <i>a</i> never changes the spread.",
        "(If <i>b</i> is negative, measures of spread are multiplied by the size of <i>b</i>, written |<i>b</i>|, "
        "because a spread can never be negative.)"], "key"))
    s += example("3.1", "Delivery times", [
        "A pizza shop timed 6 deliveries (in minutes): 18, 22, 25, 25, 30, 36. Summary: mean = 26, median = 25, "
        "Q1 = 22, Q3 = 30, IQR = 8, range = 18, standard deviation <i>s</i> \u2248 6.29.",
        "(a) Road work adds 5 minutes to every delivery. Find the new summary. (b) The manager wants the original "
        "times in <b>seconds</b>. Find the mean, median, IQR and standard deviation in seconds."], [
        labeled("(a)", "Adding 5 shifts center and position up by 5: mean = 26 + 5 = <b>31</b>, median = <b>30</b>, "
                "Q1 = <b>27</b>, Q3 = <b>35</b>. Spread stays the same: IQR = <b>8</b>, range = <b>18</b>, "
                "<i>s</i> \u2248 <b>6.29</b> minutes."),
        labeled("(b)", "1 minute = 60 seconds, so multiply every value by 60. Everything is multiplied by 60: "
                "mean = $26 \\times 60 = 1560$ s, median = $25 \\times 60 = 1500$ s, IQR = $8 \\times 60 = 480$ s, "
                "$s \\approx 6.29 \\times 60 \\approx 377$ s."),
        P("You can check (a) by adding 5 to each time (23, 27, 30, 30, 35, 41) and recomputing.")])
    s += example("3.2", "Celsius to Fahrenheit", [
        "Last month's daily high temperatures in a city had mean 20 \u00b0C, median 19 \u00b0C, standard deviation "
        "4 \u00b0C and IQR 5 \u00b0C. The distribution was slightly skewed right. Find the same summaries in "
        "degrees Fahrenheit, using \u00b0F = 32 + 1.8 \u00d7 \u00b0C."], [
        P("Here <i>a</i> = 32 and <i>b</i> = 1.8."),
        labeled("Center:", "mean = $32 + 1.8(20) = 68$ \u00b0F; median = $32 + 1.8(19) = 66.2$ \u00b0F."),
        labeled("Spread:", "SD = $1.8 \\times 4 = 7.2$ \u00b0F; IQR = $1.8 \\times 5 = 9$ \u00b0F. Adding 32 does not "
                "affect the spread."),
        labeled("Shape:", "still slightly skewed right.")])
    s.append(box("Watch out: z-scores are a change of data too", [
        "Standardizing subtracts the mean and then divides by the standard deviation. By the rules above, a full "
        "set of z-scores always has <b>mean 0</b> and <b>standard deviation 1</b>.",
        "But standardizing does <b>not</b> change the shape. If the data are skewed, the z-scores are skewed too. "
        "Standardizing does not make data normal."], "note"))
    s += checkpoint(3, [
        ("3.1", "A teacher adds 4 points to every student's test score. Before the change, the mean was 71, the "
                "median was 73, the standard deviation was 9 and the IQR was 12. Find each summary after the change."),
        ("3.2", "The lengths of some fish have mean 12.5 inches, median 12 inches and standard deviation 2 inches. "
                "Convert these to centimeters (1 inch = 2.54 cm)."),
        ("3.3", "A taxi company charges a fare of 3.50 dollars plus 2.25 dollars per mile. For one day of trips, "
                "the distances (in miles) had mean 6.2, median 5.5, standard deviation 2.4 and IQR 3.0, and the "
                "distribution was skewed right.",
         ["Find the mean and median fare.", "Find the standard deviation and IQR of the fares.",
          "Describe the shape of the distribution of fares."]),
        ("3.4", "A data set has mean 40 and standard deviation 5, and its shape is skewed left. Every value is "
                "changed into its z-score. What are the mean, standard deviation and shape of the z-scores?"),
        ("3.5", "A data set has mean 12 and standard deviation 3. Find numbers <i>a</i> and <i>b</i> (with "
                "<i>b</i> &gt; 0) so that the new values $y = a + bx$ have mean 100 and standard deviation 15.")])
    return s


# ------------------------------------------------------------------ Part 4
def part4():
    s = part_head("p4", "Part 4. Density Curves")
    s += [sec("4.1 From a histogram to a smooth curve"),
          P("When we have a lot of data, the outline of a histogram often looks like a smooth curve. We can describe "
            "the whole distribution with that curve instead of with the bars."),
          figure(F("hist_curve"), "A histogram of many values and a smooth curve that follows its outline",
                 width=TEXT_W * 0.84),
          P("If we scale the histogram so that the total area of all the bars is 1, then the area of each bar is the "
            "<b>proportion</b> of values in that bar. A smooth curve with the same property is a density curve."),
          box("Density curve", [
              "A <b>density curve</b> is a curve that",
              "* is always <b>on or above</b> the horizontal axis, and",
              "* has <b>area exactly 1</b> underneath it.",
              "The area under the curve above any interval is the <b>proportion</b> of all values that fall in "
              "that interval."], "key"),
          P("A density curve is an <b>idealized model</b>. Real data never fit it exactly, but the model is simple and "
            "usually close enough. Because a density curve describes a whole population (not a sample), we use "
            "$\\mu$ for its mean and $\\sigma$ for its standard deviation."),
          P("One more fact: the area above a single point is 0, because a line has no width. So for a density curve "
            "the proportion of values <b>exactly</b> equal to 5 is 0, and \u201cless than\u201d and \u201cless than "
            "or equal to\u201d give the same answer.")]
    s += example("4.1", "A uniform density curve", [
        "A bus comes every 12 minutes. If you arrive at a random time, your waiting time is equally likely to be "
        "anywhere from 0 to 12 minutes. Its density curve is a flat line from 0 to 12, called a <b>uniform</b> "
        "density curve.",
        "(a) How high must the line be? (b) What proportion of waits are less than 3 minutes? (c) What proportion "
        "of waits are between 4 and 10 minutes? (d) What is the mean wait?"], [
        labeled("(a)", "The area under the curve is a rectangle with width 12. Its area must be 1, so the height is "
                "$\\dfrac{1}{12}$."),
        labeled("(b)", "Area of the rectangle from 0 to 3: width $\\times$ height $= 3 \\times \\dfrac{1}{12} = 0.25$. "
                "So 25% of waits are less than 3 minutes."),
        labeled("(c)", "Width $10 - 4 = 6$, so area $= 6 \\times \\dfrac{1}{12} = 0.5$. Half of all waits are between "
                "4 and 10 minutes (Figure [[f_bus]])."),
        labeled("(d)", "The curve is symmetric about 6, so the mean (and the median) is <b>6 minutes</b>."),
        figure(F("uniform_bus"), "The proportion of waits between 4 and 10 minutes is the shaded area",
               width=TEXT_W * 0.66, key="f_bus")])
    s += [sec("4.2 Mean and median of a density curve"),
          *bullets(["The <b>median</b> is the <b>equal-areas point</b>: half of the area is to its left and half is to "
                    "its right.",
                    "The <b>mean</b> is the <b>balance point</b>: the point where the curve would balance if it were "
                    "made of solid material.",
                    "For a <b>symmetric</b> curve, the mean and the median are both at the center.",
                    "For a <b>skewed</b> curve, the mean is pulled toward the long tail, just like the mean of a skewed "
                    "data set (Handout 1). Skewed right: mean &gt; median. Skewed left: mean &lt; median."]),
          figure(F("skew_curves"), "Mean and median of a symmetric, a skewed-right and a skewed-left density curve",
                 width=TEXT_W * 0.86)]
    s += example("4.2", "Mean or median?", [
        "The density curve for the prices of homes sold in a city is strongly skewed right. (a) Which is larger, "
        "the mean price or the median price? (b) Which one would a reporter use to describe a \u201ctypical\u201d "
        "home price?"], [
        labeled("(a)", "A few very expensive homes form a long right tail and pull the balance point to the right. "
                "So the <b>mean is larger</b> than the median."),
        labeled("(b)", "The <b>median</b>, because it is resistant: half of the homes sold for less and half for "
                "more, no matter how expensive the most expensive homes are.")])
    s += checkpoint(4, [
        ("4.1", "Which of the curves in Figure [[f_which]] could be density curves? Give a reason for each.", [], [
            figure(F("which_density"), "Four curves for Problem 4.1", width=TEXT_W * 0.92, key="f_which")]),
        ("4.2", "A computer picks a random number between 0 and 5, and every number in this interval is equally "
                "likely. (a) Draw the density curve and give its height. What proportion of the numbers are "
                "(b) less than 1? (c) between 1.5 and 4? (d) greater than 4.2? (e) exactly equal to 3?"),
        ("4.3", "Figure [[f_abc]] shows a density curve that is skewed left. The dashed lines are at the mean, the median and "
                "the peak (the highest point). Which letter is the mean, which is the median, and which is the peak? "
                "Explain.", [], [figure(F("left_abc"), "Density curve for Problem 4.3", width=TEXT_W * 0.55, key="f_abc")]),
        ("4.4", "Figure [[f_tri]] shows a density curve shaped like a triangle: it starts at height 1 when x = 0 and goes down "
                "in a straight line to height 0 at x = 2.",
         ["Show that the total area under the curve is 1.", "What is the height of the curve at x = 1?",
          "What proportion of values are less than 1?",
          "Is the median less than 1 or greater than 1? Explain without computing it.",
          "(Challenge) Find the median, and compare it with the mean, which is $\\dfrac{2}{3}$."],
         [figure(F("triangle"), "Density curve for Problem 4.4", width=TEXT_W * 0.52, key="f_tri")])])
    return s
