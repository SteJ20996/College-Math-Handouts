"""Cover, formula sheet, Section I and Section II of the Statistics Final Exam."""
from common import *
import fdata as D

PT = "<font name='Sans' size='8.5' color='#555555'>"


# ------------------------------------------------------------------ cover
def cover(m):
    ttl = ParagraphStyle("ttl", fontName="Sans-Bold", fontSize=24, leading=29, textColor=NAVY, spaceAfter=4)
    sub = ParagraphStyle("sub", fontName="Sans", fontSize=12.5, leading=16, textColor=BLUE, spaceAfter=14)
    s = [Spacer(1, 6), Paragraph("Statistics Final Exam", ttl),
         Paragraph("Cumulative exam on Handouts 1\u201310 (one-variable data through chi-square and slope inference)",
                   sub)]
    line = ParagraphStyle("line", parent=body, fontSize=11, leading=22)
    s += [Paragraph("Name: ________________________________________ &nbsp;&nbsp;&nbsp; Date: ____________________",
                    line), Spacer(1, 8)]
    rows = [["Section", "Questions", "Suggested time", "Points"],
            ["I. Multiple choice", "25 (2 points each)", "50 minutes", "50"],
            ["II. Free response", "Questions 1\u20134 (9 points each)", "about 12 minutes each", "36"],
            ["", "Question 5, investigative task (14 points)", "about 22 minutes", "14"],
            ["<b>Total</b>", "30 questions", "<b>120 minutes</b>", "<b>100</b>"]]
    s.append(table(rows, col_widths=[105, 175, 120, 55], caption_text=None))
    s += [Paragraph("Instructions", h_sec)]
    s += bullets([
        "You may use a graphing calculator. The formula sheet and the z, t and chi-square tables are at the back of "
        "the question part of this booklet (before the answer key).",
        "<b>Section I.</b> Choose the single best answer for each question. There is no penalty for a wrong answer.",
        "<b>Section II.</b> Write your answers on separate paper. Show your work: name the procedure, check its "
        "conditions, show the formula with numbers, and give conclusions in the context of the question. A correct "
        "answer with no work may not earn full credit.",
        "If you use a calculator command (for example normalcdf or 2-SampTTest), label every number you enter.",
        "Round final answers to at least 3 decimal places for probabilities and P-values, unless told otherwise.",
        "Questions in each section go roughly from easier to harder.",
    ])
    s += [Spacer(1, 6), Paragraph("Contents", h_sec)]
    for txt, key in (("Section I: Multiple Choice", "s1"), ("Section II: Free Response", "s2"),
                     ("Formula Sheet", "fs"), ("Table A: Standard Normal Probabilities", "zt"),
                     ("Table B: t Distribution Critical Values", "tt"),
                     ("Table C: Chi-Square Distribution Critical Values", "ct"),
                     ("Answer Key: Section I", "k1"), ("Scoring Guide: Section II", "k2"),
                     ("Data Sources and Image Credits", "cr")):
        s.append(TOCLine(txt, m.get(key, 0)))
    s.append(Spacer(1, 6))
    s.append(box(None, ["The answer key and scoring guide start on page " + str(m.get("k1", 0)) + ". If this "
                        "booklet is given to a student, remove those pages first."], "note"))
    s.append(PageBreak())
    return s


# ------------------------------------------------------------------ Section I
def section1():
    s = head("s1", "Section I: Multiple Choice") + [
        P("25 questions, 2 points each. Suggested time: 50 minutes. Choose the single best answer.")]
    Q = []
    Q.append(("1", ["A veterinary clinic records five facts about each dog it treats: the breed, the weight in "
                    "kilograms, the number of visits this year, whether the dog is vaccinated, and the age group "
                    "(puppy, adult or senior). Which of these variables is quantitative and continuous?"],
              ["Breed", "Number of visits this year", "Weight in kilograms", "Whether the dog is vaccinated",
               "Age group"], 2))
    Q.append(("2", ["The selling prices of 15 homes in a small town last month are recorded. Then a 16th home sells "
                    "for far more than any of the others. Which summary of the 16 prices is <b>least</b> affected by "
                    "the new sale?"],
              ["The mean", "The standard deviation", "The range", "The maximum", "The median"], 3))
    Q.append(("3", ["A city has 40 neighborhoods. A planner randomly selects 5 of the neighborhoods and surveys every "
                    "household in those 5 neighborhoods. What kind of sample is this?"],
              ["A simple random sample", "A cluster sample", "A stratified random sample", "A systematic sample",
               "A convenience sample"], 3))
    Q.append(("4", ["Ana ran a 5 km race in 24.0 minutes; the runners in her race had mean time 27.5 minutes and "
                    "standard deviation 2.5 minutes. Ben rode a 10-mile cycling time trial in 26.2 minutes; the "
                    "riders in his event had mean time 31.0 minutes and standard deviation 4.0 minutes. Who did "
                    "better compared with the others in the same event?"],
              ["Ana, because her time is lower than Ben's time.",
               "Ben, because his z-score, \u22121.20, is greater than Ana's.",
               "Ben, because his event has a larger standard deviation.",
               "Ana, because her z-score, \u22121.40, is farther below the mean of her event.",
               "They did equally well, because both were faster than the mean."], 1))
    Q.append(("5", ["At a high school, 38% of students play on a sports team, 25% are in a music group and 9% do "
                    "both. A student is chosen at random from the students in a music group. What is the probability "
                    "that this student plays on a sports team?"],
              ["0.36", "0.09", "0.24", "0.54", "0.46"], 5))
    Q.append(("6", ["For days with high temperatures from 70\u00b0F to 100\u00b0F, the least-squares line for "
                    "predicting the number of visitors to a public pool from the day's high temperature $x$ is "
                    "$\\hat{y}$ = \u2212310 + 6.2$x$. Which statement is best?"],
              ["On a day with a high of 0\u00b0F, the pool will have \u2212310 visitors.",
               "Each additional visitor raises the high temperature by 6.2\u00b0F.",
               "The intercept has no practical meaning here, because 0\u00b0F is far outside the data.",
               "On a day with a high of 100\u00b0F, the pool will have exactly 310 visitors.",
               "The line gives a reliable prediction for a day with a high of 40\u00b0F."], 1))
    Q.append(("7", ["A random sample of 500 students at a large high school were asked whether they eat breakfast "
                    "every day. The students who eat breakfast every day had a higher average GPA than the others. "
                    "Which conclusion is most appropriate?"],
              ["Eating breakfast every day causes a higher GPA, because the sample of students was random.",
               "At this school, breakfast eaters tend to have higher GPAs, but breakfast may not be the cause.",
               "This is an experiment in which eating breakfast is the treatment given to the students.",
               "The results cannot be applied to students at this school, because the sample was random.",
               "Because GPA was not assigned at random, there is no association between breakfast and GPA."], 1))
    Q.append(("8", [f"The scatterplot shows, for the 50 U.S. states and the District of Columbia in 2009, the percent "
                    f"of the population who finished high school (or more) and the percent of people living below the "
                    f"poverty line (real data from the U.S. Census Bureau). The correlation is $r$ = "
                    f"\u2212{abs(D.R_STATE):.3f}. Which statement is correct?"],
              ["Because $r$ is negative, the relationship between the two variables must be weak.",
               "A 1-point rise in a state's high-school rate lowers its poverty rate by 0.743 points.",
               "The data show that raising high-school completion would cause poverty to fall.",
               "If poverty were recorded as a proportion instead of a percent, $r$ would become \u22120.00743.",
               "Places with higher high-school rates tend to have lower poverty rates; the linear association is "
               "moderately strong."], 1,
              dict(fig=("state_scatter", 182))))
    Q.append(("9", ["A tutoring company charges \\$40 per session plus \\$25 for each hour of tutoring. The lengths of "
                    "its sessions have mean 1.6 hours and standard deviation 0.5 hours. What are the mean and the "
                    "standard deviation of the charges for its sessions?"],
              ["Mean \\$80, SD \\$52.50", "Mean \\$65, SD \\$12.50", "Mean \\$41.60, SD \\$12.50",
               "Mean \\$80, SD \\$12.50", "Mean \\$80, SD \\$25.00"], 3))
    Q.append(("10", ["The numbers of push-ups done in one minute by 25 students are recorded. One student did 95 "
                     "push-ups, far more than anyone else. If this value is removed from the data, which statement is "
                     "true?"],
              ["The mean and the SD both get smaller, and the median barely moves.",
               "The mean gets smaller, but the SD gets larger.",
               "The median drops a lot, while the mean does not move.",
               "The interquartile range gets much larger.",
               "Nothing changes, since only one of the 25 values was removed."], 1))
    Q.append(("11", ["A bike-share company classified 400 trips by type of rider and length of trip."],
              ["Yes, because there are more members than casual riders in the table.",
               "Yes, because P(long) = 0.175 and P(casual) = 0.40 are both less than 0.5.",
               "No, because there are more short trips than long trips.",
               "Yes, because the 40 long trips by casual riders are close to the 30 long trips by members.",
               "No, because P(long | casual) = 0.25 is not equal to P(long) = 0.175."], 1,
              dict(table=True, after="Are the events \u201cthe trip is long\u201d and \u201cthe rider is casual\u201d "
                                     "independent for a trip chosen at random from these 400?")))
    Q.append(("12", ["Researchers compare a new allergy pill with a placebo. Subjects are randomly assigned to the two "
                     "groups. Neither the subjects nor the nurses who rate their symptoms know which pill each subject "
                     "received. Why is this an important feature of the design?"],
              ["It allows the results to be generalized to all people with allergies.",
               "It keeps expectations from affecting the symptom ratings differently in the two groups.",
               "It makes random assignment unnecessary.",
               "It is a form of blocking that reduces variation caused by age.",
               "It makes the placebo work as well as the new pill."], 1))
    Q.append(("13", ["In a scratch-card game, 4% of the cards are winners. A store sells 150 cards chosen at random "
                     "from a very large supply. What are the mean and the standard deviation of the number of winning "
                     "cards among the 150?"],
              ["Mean 6, SD 5.76", "Mean 4, SD 2.4", "Mean 6, SD 2.4", "Mean 6, SD 0.016", "Mean 150, SD 2.4"], 3))
    Q.append(("14", ["A school tests $H_0$: $p$ = 0.40 against $H_a$: $p$ > 0.40, where $p$ is the proportion of all "
                     "its students who bring a reusable water bottle every day. A random sample gives $\\hat{p}$ = "
                     "0.46 and a P-value of 0.04. Which is a correct interpretation of the P-value?"],
              ["If 40% of all students bring a bottle, there is about a 4% chance of getting a sample proportion "
               "of 0.46 or more by chance alone.",
               "There is a 4% chance that 40% of all students bring a bottle.",
               "There is a 4% chance that the alternative hypothesis is true.",
               "4% of the students in the sample did not bring a bottle.",
               "If more than 40% of students bring a bottle, there is a 4% chance that $\\hat{p}$ = 0.46."], 1))
    Q.append(("15", ["The diameters of the cells in a large lab culture have mean 14.2 micrometers and standard "
                     "deviation 3.6 micrometers. (The photo shows one such cell under a microscope.) For a random "
                     "sample of 36 cells, the standard deviation of the sample mean $\\bar{x}$ is 0.6 micrometers. "
                     "How many cells must be sampled to make the standard deviation of $\\bar{x}$ equal to 0.2 "
                     "micrometers?"],
              ["108", "12", "72", "324", "1296"], 5,
              dict(photo=("photo_cell.png", 76))))
    Q.append(("16", ["Suppose the masses of one type of ancient silver coin are approximately normal with mean "
                     "17.2 grams and standard deviation 0.6 grams. (The photo shows ancient Greek coins found at "
                     "Pompeii.) What proportion of these coins have a mass less than 16.3 grams?"],
              ["0.1587", "0.0668", "0.9332", "0.1336", "0.0228"], 5,
              dict(photo=("photo_coins.png", 108))))
    Q.append(("17", ["A commuter walks to a train station and then rides the train. Walking time has mean 9 minutes "
                     "and SD 2 minutes; the train ride has mean 34 minutes and SD 4 minutes; the two times are "
                     "independent. What are the mean and SD of the difference (train time \u2212 walking time)?"],
              ["Mean 25, SD 2.00", "Mean 25, SD 6.00", "Mean 43, SD 4.47", "Mean 25, SD 20.0", "Mean 25, SD 4.47"],
              3))
    Q.append(("18", ["A carnival game costs \\$2 to play. A player wins \\$10 with probability 0.15, wins \\$3 with "
                     "probability 0.10, and otherwise wins nothing. What is the expected net gain (winnings minus the "
                     "cost) for one play?"],
              ["\u2212\\$0.20", "\\$1.80", "\u2212\\$2.00", "\\$0.20", "\u2212\\$0.75"], 5))
    Q.append(("19", ["A nurse measures the blood pressure of 25 patients before and after an 8-week breathing exercise "
                     "program. A paired t-test of $H_0$: $\\mu_{\\mathrm{diff}}$ = 0 against $H_a$: "
                     "$\\mu_{\\mathrm{diff}}$ > 0, where diff = before \u2212 after, gives $t$ = 2.30. Using Table B, "
                     "between which two values is the P-value?"],
              ["0.005 and 0.01", "0.02 and 0.025", "0.01 and 0.02", "0.02 and 0.04", "0.05 and 0.10"], 3))
    Q.append(("20", ["A store randomly gives coupon A to 120 customers and coupon B to 100 other customers. Within a "
                     "month, 48 of the coupon A customers and 30 of the coupon B customers come back. For a test of "
                     "$H_0$: $p_A$ = $p_B$, what is the pooled (combined) sample proportion?"],
              ["0.350", "0.400", "0.300", "0.355", "0.700"], 5))
    Q.append(("21", ["A random sample of 12 students has their backpacks weighed. A dotplot of the 12 weights "
                     "shows one value far above all the others. Why might a one-sample t-interval for the mean backpack "
                     "weight not be appropriate?"],
              ["Because the sample was chosen at random.",
               "Because the sample is small and has a clear outlier, so the Normal/Large Sample condition is not met.",
               "Because t procedures can be used only when the population standard deviation is known.",
               "Because 12 students are more than 10% of all students.",
               "Because the mean of a sample is always larger than its median."], 1))
    Q.append(("22", ["A chi-square test of independence uses a two-way table with 3 rows and 4 columns. The total "
                     "for row 2 is 120, the total for column 3 is 90 and the table total is 360. What are the expected "
                     "count for the cell in row 2, column 3 and the degrees of freedom?"],
              ["30 and 6", "30 and 12", "25 and 6", "30 and 7", "40 and 6"], 5))
    Q.append(("23", ["In a city, 45% of the adults in District A and 35% of the adults in District B support a new "
                     "bus route. Independent random samples of 300 adults are taken from each district. What is the "
                     "approximate probability that the sample proportion for District A is more than 0.15 greater "
                     "than the sample proportion for District B?"],
              ["0.8962", "0.3962", "0.0104", "0.2077", "0.1038"], 5))
    Q.append(("24", ["A random sample of 20 weather stations in a mountain region gives this output for predicting "
                     "the average July temperature (\u00b0C) from the elevation of the station (meters):"],
              ["\u22120.0052 \u00b1 1.960(0.0011)", "\u22120.0052 \u00b1 2.093(0.0011)",
               "\u22120.0052 \u00b1 2.101(0.0011)", "\u22120.0052 \u00b1 2.101(1.12)", "31.6 \u00b1 2.101(1.9)"], 3,
              dict(output=True, after="Assume the conditions for inference are met. Which expression gives a 95% "
                                     "confidence interval for the slope of the population regression line?")))
    Q.append(("25", ["An online store ships 50% of its orders from warehouse A, 30% from warehouse B and 20% from "
                     "warehouse C. The proportions of late orders are 2% from A, 5% from B and 10% from C. An order is "
                     "chosen at random and turns out to be late. What is the probability that it was shipped from "
                     "warehouse C?"],
              ["0.020", "0.200", "0.100", "0.444", "0.045"], 5))

    for num, stem, opts, cols, *rest in Q:
        opt = rest[0] if rest else {}
        extra = []
        if opt.get("table"):
            rows = [["Rider", "Short", "Medium", "Long", "Total"]]
            for k, v in D.BIKE.items():
                rows.append([k] + [str(x) for x in v] + [str(sum(v))])
            tot = [sum(D.BIKE[k][i] for k in D.BIKE) for i in range(3)]
            rows.append(["Total"] + [str(x) for x in tot] + [str(sum(tot))])
            extra.append(table(rows, col_widths=[80, 60, 60, 60, 60]))
        if opt.get("output"):
            extra.append(output_box([("Constant", "31.6", "1.9", "16.63", "0.000"),
                                     ("Elevation", "\u22120.0052", "0.0011", "\u22124.73", "0.000")],
                                    "S = 1.12 &nbsp;&nbsp; R-Sq = 55.4%"))
        if opt.get("after"):
            extra.append(para(opt["after"]))
        if opt.get("fig"):
            name, w = opt["fig"]
            st = [RP(f"<b>{num}.</b>&nbsp;&nbsp;{stem[0]}", prob)]
            fig = [Spacer(1, 2), img_w(F(name), w)]
            t = side(st, fig, TEXT_W - w - 8)
            Q_items = [Spacer(1, 5), t] + extra + mcq(opts, cols) + [Spacer(1, 5)]
            s.append(KeepTogether(flat(Q_items)))
            continue
        if opt.get("photo"):
            name, w = opt["photo"]
            st = [RP(f"<b>{num}.</b>&nbsp;&nbsp;{stem[0]}", prob)]
            cap = Paragraph("Photo: see Image Credits.", caption)
            t = side(st, [Spacer(1, 2), img_w(F(name.replace(".png", "")), w), cap], TEXT_W - w - 10)
            s.append(KeepTogether(flat([Spacer(1, 5), t] + extra + mcq(opts, cols) + [Spacer(1, 5)])))
            continue
        s += q_mc(num, stem, opts, cols, extra)
    return s


def output_box(rows, last):
    hdr = ["Predictor", "Coef", "SE Coef", "T", "P"]
    st = ParagraphStyle("out", fontName="Mono", fontSize=9, leading=11.5)
    data = [[Paragraph(f"<b>{h}</b>", st) for h in hdr]]
    for r in rows:
        data.append([Paragraph(x, st) for x in r])
    data.append([Paragraph(last, st), "", "", "", ""])
    t = Table(data, colWidths=[85, 70, 70, 60, 55], hAlign="CENTER")
    t.setStyle(TableStyle([("SPAN", (0, len(data) - 1), (-1, len(data) - 1)),
                           ("BOX", (0, 0), (-1, -1), 0.7, GRID), ("BACKGROUND", (0, 0), (-1, -1), GRAYROW),
                           ("LINEBELOW", (0, 0), (-1, 0), 0.5, GRID), ("TOPPADDING", (0, 0), (-1, -1), 2.5),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5)]))
    return KeepTogether([Spacer(1, 3), t, Spacer(1, 6)])


# ------------------------------------------------------------------ Section II
def fr_head(n, title, pts, mins):
    return [Spacer(1, 4), band(f"Question {n}&nbsp;&nbsp;&nbsp;{title}&nbsp;&nbsp;&nbsp;({pts} points, about {mins} "
                                f"minutes)")]


def section2():
    s = [PageBreak()] + head("s2", "Section II: Free Response") + [
        P("5 questions, 50 points. Suggested time: 70 minutes. Questions 1 to 4 are worth 9 points each; "
          "Question 5 is worth 14 points. Show your work and explain your reasoning in the context of each question. "
          "Write your answers on separate paper.")]
    # ---------------- Q1
    a5, b5 = D.fivenum(D.CO2_A), D.fivenum(D.CO2_B)
    am, asd = sum(D.CO2_A) / 20, __import__("numpy").std(D.CO2_A, ddof=1)
    bm, bsd = sum(D.CO2_B) / 20, __import__("numpy").std(D.CO2_B, ddof=1)
    rows = [["Years", "n", "Mean", "SD", "Min", "Q1", "Median", "Q3", "Max"],
            ["1961\u20131980", "20", f"{am:.3f}", f"{asd:.3f}"] + [f"{v:g}" for v in a5],
            ["1981\u20132000", "20", f"{bm:.3f}", f"{bsd:.3f}"] + [f"{v:g}" for v in b5]]
    q1 = fr_head(1, "Carbon dioxide at Mauna Loa", 9, 12) + [
        P("Scientists have measured the amount of carbon dioxide (CO\u2082) in the air at the Mauna Loa Observatory in "
          "Hawaii since 1958. For each year, the <b>yearly increase</b> is that year's average CO\u2082 concentration "
          "minus the previous year's average, in parts per million (ppm). The table and the boxplots summarize the "
          "yearly increases for the 20 years 1961\u20131980 and the 20 years 1981\u20132000. These are real data "
          "(see Data Sources)."),
        table(rows, col_widths=[70, 26, 48, 48, 42, 42, 48, 42, 42], caption_text="Yearly increase in CO\u2082 (ppm)",
              numbered=False),
        figure(F("co2_box"), "Boxplots of the yearly increase in CO\u2082 at Mauna Loa (values plotted as circles "
               "are outliers by the 1.5 \u00d7 IQR rule).", width=TEXT_W * 0.78)]
    q1 += [qpart("a", "Compare the distributions of the yearly increase for the two 20-year periods.", 3),
           qpart("b", "The largest yearly increase, 2.91 ppm, happened in 1998. Use the 1.5 \u00d7 IQR rule to show "
                      "that 1998 is an outlier among the yearly increases for 1981\u20132000.", 2),
           qpart("c", "Calculate and interpret the z-score of the 1998 increase relative to the yearly increases for "
                      "1981\u20132000.", 2),
           qpart("d", "For the period 1961\u20131980, is the mean or the median the better summary of a typical "
                      "yearly increase? Explain, using the information given.", 2)]
    s += [KeepTogether(flat(q1[:4]))] + q1[4:]
    # ---------------- Q2
    q2 = fr_head(2, "A dental clinic", 9, 12) + [
        P("A dental clinic has 6,000 adult patients and 1,500 child patients."),
        P("<b>Part 1.</b> The clinic wants to estimate the proportion of all its patients who are satisfied "
          "with their care."),
        qpart("a", "The office manager suggests giving a short form to the patients who are in the waiting room on "
                   "one Monday morning and using their answers. Name the type of sample this would produce, and "
                   "explain one way it could make the estimate of the proportion of satisfied patients too high or "
                   "too low. Say which direction your reason points to.", 2),
        qpart("b", "Describe how to select a stratified random sample of 400 adult patients and 100 child patients "
                   "from the clinic's list of patients. Then give one reason why stratifying by age group could be "
                   "better than a simple random sample of 500 patients.", 3),
        P("<b>Part 2.</b> The clinic wants to compare two ways of reminding patients about an appointment: a text "
          "message or a phone call. The response variable is whether the patient arrives for the appointment. Next "
          "month there are 600 appointments: 480 for adults and 120 for children."),
        qpart("c", "Describe how to randomly assign the 600 appointments to the two reminder methods in a "
                   "completely randomized design with 300 appointments in each group.", 2),
        qpart("d", "A staff member suggests a randomized block design that uses adult and child appointments as "
                   "blocks. Explain why this design could be better than the completely randomized design in this "
                   "context.", 2)]
    s += [KeepTogether(flat(q2[:4]))] + q2[4:]
    # ---------------- Q3
    trows = [["Tacos in the order, $X$", "1", "2", "3", "4"],
             ["Probability", "0.35", "0.30", "0.20", "0.15"]]
    q3 = fr_head(3, "Orders at a taco truck", 9, 12) + [
        P("At a food truck, the number of tacos $X$ in a randomly chosen order has this probability distribution."),
        table(trows, col_widths=[130, 55, 55, 55, 55], header=True),
        P("Each taco costs \\$3.50 and every order also pays a \\$1.00 service fee, so the amount paid for an order "
          "is $Y$ = 3.50$X$ + 1.00 dollars. Assume that different orders are independent."),
        qpart("a", "Find the mean and the standard deviation of $X$.", 2),
        qpart("b", "Find the mean and the standard deviation of the amount $Y$ paid for one order.", 2),
        qpart("c", "Find the probability that at least 3 of the next 12 orders are 4-taco orders. Show your work.",
              3),
        qpart("d", "Two friends place separate orders. Find the mean and the standard deviation of the total amount "
                   "the two orders pay. State any assumption you use.", 2)]
    s += [KeepTogether(flat(q3[:6]))] + q3[6:]
    # ---------------- Q4
    brow = [["Brand", "n", "Mean (hours)", "SD (hours)"],
            ["P", "10", f"{D.PM:.2f}", f"{D.PS:.3f}"], ["Q", "10", f"{D.QM:.2f}", f"{D.QS:.3f}"]]
    q4 = fr_head(4, "Paint drying times", 9, 13) + [
        P("A home-improvement magazine selected a random sample of 10 cans of Brand P exterior paint and an "
          "independent random sample of 10 cans of Brand Q exterior paint from the large stocks of a building "
          "supply chain. Paint from each can was brushed onto an identical test board in the same room, and the "
          "time until the paint was dry to the touch was recorded (hours)."),
        table([["Brand P"] + [f"{v:.1f}" for v in D.BAT_P], ["Brand Q"] + [f"{v:.1f}" for v in D.BAT_Q]],
              col_widths=[62] + [36] * 10, header=False),
        figure(F("battery_dots"), "Dotplots of the drying times.", width=TEXT_W * 0.64),
        table(brow, col_widths=[60, 40, 100, 100]),
        qpart("a", "Do these data give convincing evidence, at the \u03b1 = 0.05 level, that the mean drying time "
                   "of all Brand P paint differs from the mean drying time of all Brand Q paint? Give a complete "
                   "answer: hypotheses with parameters defined, conditions, the test statistic and P-value, and a "
                   "conclusion in context.", 7),
        qpart("b", "Suppose that before collecting the data, the magazine had a reason to suspect that Brand P dries "
                   "more slowly, and had used $H_a$: $\\mu_P-\\mu_Q$ > 0. What would the P-value be? Would the "
                   "conclusion at \u03b1 = 0.05 change? Explain.", 2)]
    s += [KeepTogether(flat(q4[:3]))] + q4[3:]
    # ---------------- Q5
    g = D.GRID
    gt = [["", "West", "", "", "East"]]
    for i, r in enumerate(g):
        gt.append([("North" if i == 0 else ("South" if i == 3 else ""))] + [str(v) for v in r])
    gtab = Table([[Paragraph(f"<b>{c}</b>", cell) if (j == 0 or k == 0) else Paragraph(c, cell)
                   for j, c in enumerate(row)] for k, row in enumerate(gt)],
                 colWidths=[48] + [42] * 4, rowHeights=[16] + [24] * 4, hAlign="CENTER")
    cmds = [("GRID", (1, 1), (-1, -1), 0.7, GRID), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("LINEBELOW", (1, 2), (-1, 2), 2.0, NAVY),
            ("BACKGROUND", (1, 1), (4, 2), colors.HexColor("#F6F9FC")),
            ("BACKGROUND", (1, 3), (4, 4), colors.HexColor("#FDF6F0"))]
    gtab.setStyle(TableStyle(cmds))
    gwrap = [gtab,
             Paragraph("Number of milkweed plants in each 10 m \u00d7 10 m plot. The thick line divides "
                       "the meadow into a north half and a south half.", caption)]
    qrows = [["Half of the meadow", "North half", "South half", "Total"],
             ["Plants", str(D.NORTH), str(160 - D.NORTH), "160"]]
    q5 = [CondPageBreak(200)] + fr_head(5, "Investigative task: are the plants clumped?", 14, 22) + [
        P("Milkweed is the food plant of monarch butterfly caterpillars. A biologist wants to know whether the "
          "milkweed plants in a 40 m \u00d7 40 m meadow are <b>scattered at random</b> or grow in <b>clumps</b>. "
          "She divides the meadow into a 4 \u00d7 4 grid of 16 square plots, each 10 m \u00d7 10 m, and counts the "
          "plants in every plot. There are 160 plants in all. (The counts are invented for this exam.)"),
        KeepTogether(flat(gwrap)), Spacer(1, 4),
        P("First the biologist looks only at the two halves of the meadow (each half is 8 plots)."),
        KeepTogether([table(qrows, col_widths=[110, 80, 80, 60]), qpart("a", "If the plants are scattered at random, each plant is equally likely to be in the north half or "
                   "the south half. Treat the positions of the 160 plants as independent. Carry out a test at the "
                   "\u03b1 = 0.05 level of whether the proportion of the plants that are in the north half differs "
                   "from 0.5.", 5)]),
        P("A test on the two halves looks only at large areas. To look at a smaller scale, the biologist uses "
          "all 16 plot counts and the statistic"),
        disp("R = \\dfrac{s^2}{\\bar{x}} = \\dfrac{\\mathrm{variance\\ of\\ the\\ 16\\ plot\\ counts}}"
             "{\\mathrm{mean\\ of\\ the\\ 16\\ plot\\ counts}}", 11.5),
        P("When plants are scattered at random, $R$ is usually close to 1. When plants grow in clumps, some plots "
          "have many plants and others have few, so the counts vary more and $R$ tends to be larger than 1."),
        qpart("b", "Calculate the mean, the variance $s^2$ and the value of $R$ for the 16 plot counts.", 2),
        P("To see what values of $R$ are likely when there are no clumps, the biologist used a computer to scatter "
          "160 plants completely at random over 16 equal plots and computed $R$. She repeated this 200 times. The "
          "dotplot shows the 200 simulated values of $R$."),
        figure(F("sim_dots"), "200 simulated values of R when 160 plants are scattered at random over 16 plots.",
               width=TEXT_W * 0.86),
        qpart("c", "Use the simulation to estimate the P-value for the biologist's value of $R$ from part (b). "
                   "What do you conclude about whether the milkweed plants grow in clumps? Explain.", 3),
        qpart("d", "The test in part (a) did not give convincing evidence against random scattering, but the method "
                   "in part (c) did. Explain how both results can be true for the same meadow. Refer to the plot "
                   "counts in your answer.", 2),
        qpart("e", "Show that for these 16 plots, the chi-square goodness-of-fit statistic for equal counts in all "
                   "16 plots is equal to 15$R$. Use this statistic and Table C to give a range for its P-value, and "
                   "say whether it agrees with your estimate in part (c).", 2)]
    s += q5
    s.append(Spacer(1, 6))
    s.append(box(None, ["<b>End of the exam.</b> Check that you have answered every part of every question."],
                 "key"))
    return s
