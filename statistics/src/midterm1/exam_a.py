"""Cover page and Section I (multiple choice) of Statistics Midterm 1."""
import os
os.environ.setdefault("HANDOUT_BUILD", "/tmp/midterm1_build")
from lib import *
import m1data as D

F = lambda n: os.path.join(FIGDIR, n + ".png")


def fr(a, b):
    return f"$\\dfrac{{{a}}}{{{b}}}$"


def sec(t):
    return Paragraph(rich(t, 12.5), h_sec)


def part_head(key, title, need=160):
    return [CondPageBreak(need), Marker(key), Paragraph(title, h_part)]


def img_w(path, w):
    im = PILImage.open(path)
    return Image(path, width=w, height=w * im.size[1] / im.size[0])


def fig_only(name, width, cap=None):
    """A figure with a numbered caption, centred."""
    return figure(F(name), cap or "", width=width)


# ------------------------------------------------------------------ cover
def cover(m):
    title_st = ParagraphStyle("t", fontName="Sans-Bold", fontSize=24, leading=30, textColor=NAVY, alignment=TA_CENTER)
    pre_st = ParagraphStyle("pre", fontName="Sans", fontSize=12, leading=16, textColor=BLUE, alignment=TA_CENTER)
    sub_st = ParagraphStyle("sub", fontName="Sans", fontSize=11, leading=15, textColor=BLUE, alignment=TA_CENTER)
    s = [Spacer(1, 4), Paragraph("Statistics", pre_st), Spacer(1, 4),
         Paragraph("Midterm Exam 1", title_st), Spacer(1, 6),
         Paragraph("Handouts 1\u20135: One-Variable Data \u2022 The Normal Distribution \u2022 Two-Variable Data and "
                   "Regression \u2022 Collecting Data \u2022 Probability", sub_st),
         Spacer(1, 8)]
    line_st = ParagraphStyle("ln", parent=body, fontName="Sans", fontSize=10.5)
    t = Table([[Paragraph("Name: ______________________________________", line_st),
                Paragraph("Date: ____________________", line_st)]], colWidths=[TEXT_W * 0.64, TEXT_W * 0.36])
    t.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0)]))
    s += [t, Spacer(1, 4)]
    rows = [["Section", "Questions", "Suggested time", "Points"],
            ["I. Multiple choice", "Questions 1\u201325 (2 points each)", "50 minutes", "50"],
            ["II. Free response", "Questions 1\u20134 (9 points each)", "about 12 minutes each", "36"],
            ["", "Question 5, investigative task (14 points)", "about 22 minutes", "14"],
            ["<b>Total</b>", "<b>30 questions</b>", "<b>120 minutes</b>", "<b>100</b>"]]
    s += [table(rows, col_widths=[105, 185, 125, 55], align_left_cols=(0, 1), caption_text=None, zebra=True)]
    s += [box("Instructions", [
        "* You have <b>2 hours</b>: a good plan is 50 minutes for Section I and 70 minutes for Section II. Within "
        "each section the questions go from easier to harder.",
        "* <b>Section I:</b> choose the one best answer. There is no penalty for a wrong answer.",
        "* <b>Section II:</b> answer on separate paper. Show your work and explain your reasoning in complete "
        "sentences, in context. A correct answer with no work may not receive full credit.",
        "* You may use a graphing calculator. If you use a command such as normalcdf, say what each input means.",
        "* <b>Reference pages</b> (formulas and Table A, the standard normal table) are on pages "
        f"{m.get('ref', '?')}\u2013{m.get('ref_end', '?')}.",
        "* Round probabilities to four decimal places unless a question says otherwise. Use the handout rules: "
        "quartiles are the medians of the lower and upper halves (leave out the median when n is odd), and a "
        "percentile is the percent of values <b>less than</b> the given value."], "key")]
    cov = [["Handout", "Topic", "Multiple choice", "Free response"],
           ["1", "One-variable data", "1, 3, 8, 16, 25", "Question 1"],
           ["2", "z-scores and the normal distribution", "5, 9, 13, 18, 21", "Question 2"],
           ["3", "Two-variable data and regression", "6, 11, 15, 19, 23", "Question 5"],
           ["4", "Collecting data", "2, 7, 12, 17, 22", "Question 3"],
           ["5", "Probability", "4, 10, 14, 20, 24", "Question 4"]]
    s += [Paragraph("What the exam covers", h_sec),
          table(cov, col_widths=[55, 190, 120, 95], align_left_cols=(1,), caption_text=None)]
    s += [Spacer(1, 2), P("<b>Sources.</b> All questions were written for this exam. The contexts and numbers are "
                        "invented, except Free-Response Question 5, which uses real U.S. census counts (source on "
                        "the last page).", small)]
    return s + [PageBreak()]


# ------------------------------------------------------------------ Section I
def museum_table():
    rows = [["Age group", "Member", "Not a member", "Total"]]
    tm = tn = 0
    for k, (a, b) in D.MUSEUM.items():
        rows.append([k, str(a), str(b), str(a + b)])
        tm += a; tn += b
    rows.append(["<b>Total</b>", f"<b>{tm}</b>", f"<b>{tn}</b>", f"<b>{tm + tn}</b>"])
    return table(rows, col_widths=[100, 80, 95, 70], align_left_cols=(0,), caption_text=None)


def typing_output():
    st = ParagraphStyle("mono", fontName="Mono", fontSize=9, leading=11.5)
    lines = ["Predictor     Coef    SE Coef      T       P",
             "Constant     52.40     2.315    22.63   0.000",
             "Weeks         3.86     0.666     5.79   0.000",
             "",
             "S = 6.12     R-Sq = 58.3%     R-Sq(adj) = 56.6%"]
    t = Table([[Paragraph("<br/>".join(l.replace(" ", "&nbsp;") for l in lines), st)]], colWidths=[290])
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.6, GRID), ("BACKGROUND", (0, 0), (-1, -1), GRAYROW),
                           ("LEFTPADDING", (0, 0), (-1, -1), 8), ("TOPPADDING", (0, 0), (-1, -1), 5),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 6)]))
    t.hAlign = "CENTER"
    return t


# Each item: (stem, extra flowables (callables), options, answer letter, explanation, handout)
MC = [
    ("A county library records three things about each item borrowed last month: the type of item (book, DVD "
     "or audiobook), the number of days the item was kept, and whether the item was returned late. Which of these "
     "variables are categorical?", None,
     ["The type of item only",
      "The type of item and whether it was returned late",
      "The number of days kept only",
      "The number of days kept and whether it was returned late",
      "All three variables"], "B",
     "Type of item and late (yes/no) put each item into a group. Days kept is a count, so it is quantitative.", 1),
    ("A city council member wants to know how residents feel about a proposed bike lane on Main Street. She posts a "
     "link to an online poll on her public social media page. Of the 1,240 people who respond, 78% oppose the bike "
     "lane. Which statement best describes this sample?", None,
     ["It is a simple random sample, so 78% is a good estimate for all residents.",
      "It is a stratified sample, because both residents and non-residents could respond.",
      "It is a cluster sample, because her followers form one cluster.",
      "It has no bias, because 1,240 responses is a large sample.",
      "It is a voluntary response sample, so people with strong opinions are likely overrepresented."], "E",
     "People chose themselves to answer. Voluntary response samples overrepresent people with strong (often "
     "negative) feelings. A large sample does not remove bias.", 4),
    ("The histogram in Figure [[f_mc3]] shows the number of text messages sent on one day by each of 76 "
     "students. Which statement is most likely true?", ["hist"],
     ["The mean and the median are about equal, because the histogram is unimodal.",
      "The median is greater than the mean.",
      "The mean is greater than the median.",
      "The distribution is skewed to the left.",
      "The IQR is greater than the range."], "C",
     "The distribution is skewed to the right (long tail toward large values). The few large values pull the mean "
     "above the median.", 1),
    ("A game spinner lands on red, blue, green or yellow. The probabilities of red, blue and green are 0.35, 0.25 "
     "and 0.15. What is the probability that the spinner lands on red or yellow on one spin?", None,
     ["0.0875", "0.25", "0.35", "0.75", "0.60"], "E",
     "P(yellow) = 1 \u2212 (0.35 + 0.25 + 0.15) = 0.25. Red and yellow are mutually exclusive, so "
     "P(red or yellow) = 0.35 + 0.25 = 0.60.", 5),
    ("A barista\u2019s daily tips have mean \\$86 and standard deviation \\$12. On Saturday the barista earned "
     "\\$107 in tips. What is the z-score of Saturday\u2019s tips?", None,
     ["\u22121.75", "1.75", "0.175", "1.58", "21"], "B",
     "$z = \\dfrac{107 - 86}{12} = \\dfrac{21}{12}$ = 1.75. Saturday\u2019s tips were 1.75 standard deviations above the mean.", 2),
    ("For 30 sunflower plants, a student measures the height of the plant (in centimeters) and the weight of its "
     "seed head (in grams). The correlation is r = 0.82. The student then changes every height from centimeters "
     "to inches (1 inch = 2.54 cm). What is the correlation between height in inches and weight?", None,
     ["0.32", "0.82", "2.08", "\u22120.82", "It cannot be found without the original data."], "B",
     "Correlation has no units. Changing the units of a variable (multiplying by a positive number) does not change "
     "r.", 3),
    ("A bakery tests bread recipes. It uses two types of flour (whole wheat and white) and three rising times "
     "(1, 2 and 3 hours). Each loaf is made with one type of flour and one rising time. How many treatments are "
     "in this experiment?", None,
     ["2", "3", "5", "6", "12"], "D",
     "Each treatment is one combination of the levels of the two factors: 2 \u00d7 3 = 6.", 4),
    ("The ages (in years) of the members of a community choir have this five-number summary: minimum 15, "
     "Q1 = 24, median 31, Q3 = 38, maximum 71. Which statement is true by the 1.5 \u00d7 IQR rule?", None,
     ["There are no outliers.",
      "The minimum, 15, is a low outlier.",
      "The maximum, 71, is a high outlier, and there are no low outliers.",
      "Both the minimum and the maximum are outliers.",
      "It cannot be decided without the full list of ages."], "C",
     "IQR = 38 \u2212 24 = 14 and 1.5 \u00d7 14 = 21. Fences: 24 \u2212 21 = 3 and 38 + 21 = 59. Nothing is below "
     "3, and 71 > 59, so 71 is a high outlier.", 1),
    ("The noon temperatures in a city for one month have mean 18\u00b0C and standard deviation 4\u00b0C. Every "
     "temperature is changed to degrees Fahrenheit with F = 1.8C + 32. What are the mean and standard deviation of "
     "the temperatures in \u00b0F?", None,
     ["Mean 64.4\u00b0F, standard deviation 7.2\u00b0F",
      "Mean 64.4\u00b0F, standard deviation 4\u00b0F",
      "Mean 32.4\u00b0F, standard deviation 7.2\u00b0F",
      "Mean 64.4\u00b0F, standard deviation 39.2\u00b0F",
      "Mean 50.0\u00b0F, standard deviation 7.2\u00b0F"], "A",
     "Mean: 1.8(18) + 32 = 64.4. Adding 32 does not change spread, so the standard deviation is 1.8(4) = 7.2.", 2),
    ("A museum asked 400 visitors their age group and whether they are museum members. The results are in the "
     "table below. One of these visitors is chosen at random. Given that the visitor is under 30, what is the "
     "probability that the visitor is a member?", ["museum"],
     ["0.06", "0.17", "0.20", "0.30", "0.35"], "C",
     "Use only the Under 30 row: 24 of its 120 visitors are members, and $\\dfrac{24}{120}$ = 0.20.", 5),
    ("For local moves, a moving company finds the regression line "
     "$\\hat{y}$ = 85 + 1.40x, where x is the distance of the move in miles and $\\hat{y}$ is the predicted cost "
     "in dollars. Which is the correct interpretation of 1.40?", None,
     ["Every move costs at least \\$1.40.",
      "The cost of a move goes up by exactly \\$1.40 for every mile.",
      "For each additional dollar of cost, the distance increases by 1.40 miles.",
      "A move of 0 miles is predicted to cost \\$1.40.",
      "For each additional mile, the predicted cost of the move increases by \\$1.40."], "E",
     "The slope is the predicted change in y for each 1-unit increase in x. It is a prediction, not an exact "
     "amount for every move.", 3),
    ("An energy company finds that households that own a smart thermostat used less electricity last winter than "
     "households that do not own one. Which is the best reason this study cannot show that smart thermostats "
     "cause lower electricity use?", None,
     ["The households were not chosen by a simple random sample.",
      "No placebo thermostat was used.",
      "Electricity use is a quantitative variable.",
      "Households that chose to buy a smart thermostat may also do other things to save energy, such as adding "
      "insulation, and those things also lower electricity use.",
      "The difference in electricity use could be exactly zero."], "D",
     "This is an observational study. The confounding explanation names a variable linked to owning a smart "
     "thermostat that also affects electricity use.", 4),
    ("The lengths of bolts made by a machine are approximately normal with mean 50.0 mm and standard deviation "
     "0.4 mm. About what percent of the bolts are between 49.2 mm and 50.4 mm long?", None,
     ["81.5%", "68%", "84%", "95%", "97.35%"], "A",
     "49.2 is 2 standard deviations below the mean and 50.4 is 1 above. By the 68\u201395\u201399.7 rule: "
     "47.5% + 34% = 81.5%.", 2),
    ("Events A and B have P(A) = 0.4, P(B) = 0.5 and P(A and B) = 0.2. Which statement is true?", None,
     ["A and B are independent, and they are not mutually exclusive.",
      "A and B are mutually exclusive.",
      "A and B are both independent and mutually exclusive.",
      "A and B are neither independent nor mutually exclusive.",
      "P(A or B) = 0.9."], "A",
     "P(A)P(B) = 0.4 \u00d7 0.5 = 0.2 = P(A and B), so they are independent. P(A and B) is not 0, so they are not "
     "mutually exclusive. P(A or B) = 0.4 + 0.5 \u2212 0.2 = 0.7.", 5),
    ("For flat-pack furniture kits, the regression line $\\hat{y}$ = 31 + 4.2x predicts assembly time "
     "$\\hat{y}$ (in minutes) from the number of parts x. A kit with 20 parts took 109 minutes to assemble. What is "
     "the residual for this kit?", None,
     ["\u22126 minutes", "\u22120.6 minutes", "6 minutes", "109 minutes", "115 minutes"], "A",
     "Predicted: 31 + 4.2(20) = 115 minutes. Residual = actual \u2212 predicted = 109 \u2212 115 = \u22126 minutes. "
     "The kit took 6 minutes less than predicted.", 3),
    ("Each of these data sets has mean 6. Which one has the largest standard deviation?", None,
     ["2, 4, 6, 8, 10", "6, 6, 6, 6, 6", "4, 5, 6, 7, 8", "2, 6, 6, 6, 10", "2, 2, 6, 10, 10"], "E",
     "Sums of squared deviations: (A) 40, (B) 0, (C) 10, (D) 32, (E) 64. All have n = 5, so (E) has the largest "
     "standard deviation: its values are farthest from the mean on average.", 1),
    ("A newspaper advertisement recruited 90 adult volunteers who have trouble falling asleep. Researchers randomly "
     "assigned 45 of them to do a 20-minute stretching routine each evening and the other 45 to read for 20 minutes. "
     "After four weeks, the stretching group fell asleep faster on average, and the difference was statistically "
     "significant. Which conclusion is appropriate?", None,
     ["Stretching caused faster sleep for adults like these volunteers, but the result cannot be generalized to "
      "all adults who have trouble sleeping, because the subjects were not randomly selected.",
      "Stretching causes faster sleep for all adults who have trouble sleeping.",
      "No cause-and-effect conclusion is possible, because the subjects were volunteers.",
      "No conclusion is possible, because there was no placebo.",
      "The results can be generalized to all adults with sleep trouble, but no cause-and-effect conclusion is "
      "possible."], "A",
     "Random assignment allows a cause-and-effect conclusion. Without random sampling, the conclusion applies to "
     "people like the volunteers.", 4),
    ("On a quiz taken by 25 students, Maya scored higher than 19 of the students. The other 5 students scored "
     "higher than Maya. At what percentile is Maya\u2019s score?", None,
     ["19th", "24th", "80th", "76th", "95th"], "D",
     "Percentile = (number of values less than Maya\u2019s) \u00f7 (total) \u00d7 100% = $\\dfrac{19}{25}$ \u00d7 100% = 76%.", 2),
    ("At a caf\u00e9, the correlation between the daily high temperature and the number of iced drinks sold is "
     "r = 0.90. Which statement is correct?", None,
     ["On 90% of days, more iced drinks are sold when it is hot.",
      "About 81% of the variation in the number of iced drinks sold is accounted for by the linear relationship "
      "with the daily high temperature.",
      "About 81% of the predictions made by the regression line are correct.",
      "The daily high temperature causes 81% of the iced drink sales.",
      "The slope of the regression line is 0.81."], "B",
     "r\u00b2 = 0.90\u00b2 = 0.81. It is the fraction of the variation in y accounted for by the line. It says "
     "nothing about causation or about the size of the slope.", 3),
    ("A factory makes computer chips, and 2% of the chips are defective. An inspection machine flags 95% of "
     "defective chips, and it also flags 4% of good chips. A chip is flagged. What is the probability that it is "
     "defective?", None,
     ["0.0190", "0.0582", "0.3265", "0.9500", "0.9800"], "C",
     "P(flagged) = 0.02(0.95) + 0.98(0.04) = 0.019 + 0.0392 = 0.0582. "
     "P(defective | flagged) = $\\dfrac{0.019}{0.0582}$ \u2248 0.3265.", 5),
    ("The commute times of workers in a city are approximately normal with mean 34 minutes and standard "
     "deviation 6.5 minutes. Only 10% of commutes take longer than what time?", None,
     ["25.7 minutes", "39.5 minutes", "40.5 minutes", "42.3 minutes", "44.7 minutes"], "D",
     "The area to the left is 0.90, so z \u2248 1.2816 (invNorm(0.90, 34, 6.5)). Time = 34 + 1.2816(6.5) "
     "\u2248 42.3 minutes.", 2),
    ("An orchard wants to compare two pruning methods on 40 apple trees. Twenty trees grow on a sunny south slope "
     "and twenty grow on a shaded north slope. Sunlight affects how much fruit a tree produces. Which design is "
     "best?", None,
     ["Randomly assign 20 of the 40 trees to each method, without paying attention to the slope.",
      "Use Method 1 on the south slope and Method 2 on the north slope.",
      "Block by slope: on each slope, randomly assign 10 trees to each method.",
      "Let the orchard manager choose which trees get each method.",
      "Use only the 20 south-slope trees, so that sunlight is the same for all trees."], "C",
     "Slope is a known source of variation in the response, so we block on it and randomly assign treatments "
     "within each block. Choice B confounds method with slope.", 4),
    ("A study of 26 adults learning to type gives the computer regression output below, where x = number of weeks "
     "of practice and y = typing speed (words per minute). What is the correlation between weeks of practice and "
     "typing speed?", ["typing"],
     ["\u22120.764", "0.340", "0.583", "0.764", "3.86"], "D",
     "$r = \\sqrt{0.583}$ \u2248 0.764. The slope (3.86) is positive, so r is positive.", 3),
    ("Each time a vending machine is used, there is a 0.06 probability that it jams, independently of other uses. "
     "What is the probability that the machine jams at least once in the next 10 uses?", None,
     ["0.06", "0.4614", "0.5386", "0.60", "0.94"], "B",
     "P(at least one jam) = 1 \u2212 P(no jams) = 1 \u2212 $0.94^{10}$ \u2248 1 \u2212 0.5386 = 0.4614.", 5),
    ("A data set of 20 values has mean 40 and standard deviation 8. A 21st value, exactly 40, is added to the data "
     "set. Which statement is true?", None,
     ["The mean and the standard deviation both stay the same.",
      "The mean stays the same, and the standard deviation increases.",
      "The mean increases, and the standard deviation stays the same.",
      "The mean and the standard deviation both decrease.",
      "The mean stays the same, and the standard deviation decreases."], "E",
     "The new value equals the mean, so the mean is still 40. Its deviation is 0, so the sum of squared deviations "
     "is unchanged, but we now divide by n \u2212 1 = 20 instead of 19. The standard deviation becomes "
     "$8\\sqrt{\\dfrac{19}{20}}$ \u2248 7.80.", 1),
]


def mcq(opts):
    st = ParagraphStyle("mcq", parent=part, spaceAfter=1.5)
    return [RP(f"({l})&nbsp;&nbsp;{o}", st) for l, o in zip("ABCDE", opts)]


def extra(tag):
    if tag == "hist":
        return [figure(F("mc3_hist"), "Number of text messages sent in one day by 76 students.", width=TEXT_W * 0.6,
                       key="f_mc3")]
    if tag == "museum":
        return [museum_table()]
    if tag == "typing":
        return [Spacer(1, 3), typing_output(), Spacer(1, 6)]
    return []


def section1():
    s = [Marker("s1"), Paragraph("Section I: Multiple Choice", h_part),
         P("<b>25 questions, 50 minutes, 2 points each.</b> Choose the one best answer for each question."),
         Spacer(1, 2)]
    for i, (stem, ex, opts, ans, expl, h) in enumerate(MC, 1):
        items = [RP(f"<b>{i}.</b>&nbsp;&nbsp;{stem}", prob)]
        if ex:
            for tag in ex:
                items += extra(tag)
        items += mcq(opts)
        s += [KeepTogether(flat(items + [Spacer(1, 5)]))]
    return s
