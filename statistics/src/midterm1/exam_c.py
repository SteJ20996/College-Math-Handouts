"""Answer key, scoring guide and sources for Statistics Midterm 1."""
from exam_b import *
import math
import numpy as _np
D.mean_no58 = float(_np.mean(D.A_NO58))

G = "#2F7D4F"


def kp(t):
    """Key phrase a grader looks for (green, bold)."""
    return f'<font color="{G}"><b>{t}</b></font>'


def ah(t):
    return Paragraph(rich(t, 12.5), h_sec)


ans_st = ParagraphStyle("ans", parent=body, leftIndent=26, firstLineIndent=-22, spaceAfter=4)
sub_st = ParagraphStyle("ans2", parent=body, leftIndent=26, spaceAfter=4)


def A(lbl, text):
    return RP(f"<b>{lbl}</b>&nbsp;&nbsp;{text}", ans_st)


def S(text):
    return RP(text, sub_st)


def rubric(rows):
    """rows: (part, points, what earns them)."""
    data = [["Part", "Points", "Scoring"]] + [[a, b, c] for a, b, c in rows]
    return table(data, col_widths=[40, 45, TEXT_W - 90], align_left_cols=(2,), font_size=9.5, caption_text=None)


def mc_key():
    letters = [m[3] for m in MC]
    rows = []
    for r in range(5):
        row = []
        for c in range(5):
            i = c * 5 + r
            row += [f"<b>{i + 1}</b>", letters[i]]
        rows.append(row)
    t = table([["Q", "Ans"] * 5] + rows, col_widths=[30, 36] * 5, caption_text=None, zebra=True)
    return t


def answers():
    s = [PageBreak(), Marker("key"), Paragraph("Answer Key and Scoring Guide", h_part),
         P("Section I answers come first, with a short reason for each. Section II gives full solutions, then a "
           "scoring guide. In the solutions, " + kp("green phrases") + " are what a grader looks for. For the parts "
           "marked E/P/I, score E (essentially correct) = full points, P (partially correct) = about half, "
           "I (incorrect) = 0. Answers from a calculator may differ from table answers in the last decimal place; "
           "both are accepted."),
         ah("Section I: Multiple Choice (2 points each)"), mc_key(), Spacer(1, 4)]
    for i, (stem, ex, opts, ans, expl, h) in enumerate(MC, 1):
        s.append(A(f"{i}.", f"<b>({ans})</b>&nbsp; {expl} <font color=\"#555555\">[Handout {h}]</font>"))
    # ---------------------------------------------------------------- Q1
    a5 = D.A5
    s += [CondPageBreak(110), ah("Section II, Question 1 (9 points)"),
          A("(a)", f"n = 15, so the median is the 8th value: {a5[2]}. Lower half (first 7 values): Q1 = {a5[1]}. Upper "
              f"half (last 7 values): Q3 = {a5[3]}. Five-number summary: "
              f"<b>min {a5[0]}, Q1 {a5[1]}, median {a5[2]}, Q3 {a5[3]}, max {a5[4]}</b> (minutes)."),
          A("(b)", f"IQR = {a5[3]} \u2212 {a5[1]} = 9 and 1.5 \u00d7 9 = 13.5. Lower fence: {a5[1]} \u2212 13.5 = "
              f"14.5. Upper fence: {a5[3]} + 13.5 = 50.5. No time is below 14.5, but " + kp("58 > 50.5, so the "
              "58-minute delivery is an outlier") + ". It is the only outlier."),
          A("(c)", "Box from 28 to 37 with the median line at 31; left whisker to 22; right whisker to 41 (the "
              "largest value that is not an outlier); 58 marked as a separate point. See the figure."),
          figure(F("fr1_box_key"), "Answer for part (c): Store A (top, orange) and Store B (bottom).",
                 width=TEXT_W * 0.66),
          A("(d)", kp("Center:") + " Store A\u2019s delivery times are typically longer: its median, 31 minutes, is "
              "4 minutes greater than Store B\u2019s median, 27 minutes. " + kp("Spread:") + " Store A\u2019s times "
              "are more variable (IQR 9 vs 6 minutes; range 36 vs 18 minutes). " + kp("Shape and outliers:") +
              " Store B\u2019s times are roughly symmetric with no outliers; Store A\u2019s times are roughly "
              "symmetric apart from one high outlier at 58 minutes (slightly skewed to the right)."),
          A("(e)", "The 58-minute delivery is an outlier, and the " + kp("mean is not resistant") + ": it is pulled "
              "up toward the outlier (33.2 is larger than 9 of the 15 times, while the median is 31). The "
              + kp("median is resistant") + ", so 31 minutes better describes a typical delivery. Without the "
              f"58-minute delivery, the {kp('mean decreases')} to {fr(440, 14)} \u2248 {D.mean_no58:.1f} minutes, and the "
              f"{kp('median stays 31 minutes')} (the 7th and 8th of the 14 values are both 31)."),
          rubric([("(a)", "2", "2 points: all five numbers correct. 1 point: three or four correct (for example, "
                   "quartiles found with a different rule)."),
                  ("(b)", "2", "1 point: correct IQR and both fences (follow-through from (a) allowed). "
                   "1 point: concludes that 58 is the only outlier, compared with the upper fence."),
                  ("(c)", "1", "Box, median and whiskers correct on the same scale as Store B, with 58 shown "
                   "separately and the whisker ending at 41."),
                  ("(d)", "2", "E: compares center and spread with comparison words (\u201clonger,\u201d \u201cmore "
                   "variable\u201d), in context, and mentions shape or the outlier. P: two of these features, or no "
                   "context, or lists values without comparing."),
                  ("(e)", "2", "1 point: median is resistant and the mean is pulled up by the outlier. 1 point: the "
                   "mean decreases and the median stays the same (31).")])]
    # ---------------------------------------------------------------- Q2
    s += [CondPageBreak(110), ah("Section II, Question 2 (9 points)"),
          S("Let W = weight of a bag; W is approximately N(206, 3.2) grams. In every part, a sketch of the normal "
            "curve with the boundary marked is good practice."),
          A("(a)", f"$z = \\dfrac{{200 - 206}}{{3.2}}$ = \u22121.875. Area to the left: normalcdf(\u22121E99, 200, "
              f"206, 3.2) \u2248 <b>0.0304</b> (Table A with z = \u22121.88: 0.0301). About 3% of bags are under "
              f"the label."),
          A("(b)", f"$z = \\dfrac{{203 - 206}}{{3.2}}$ = \u22120.9375 and $z = \\dfrac{{210 - 206}}{{3.2}}$ = 1.25. "
              "normalcdf(203, 210, 206, 3.2) \u2248 <b>0.7201</b> (Table A: 0.8944 \u2212 0.1736 = 0.7208)."),
          A("(c)", "The weight has area 0.90 to its left: z \u2248 1.2816 (invNorm(0.90, 206, 3.2)). "
              "Weight = 206 + 1.2816(3.2) \u2248 <b>210.1 grams</b>. Bags above about 210.1 g are set aside."),
          A("(d)", "We need 200 g to have area 0.01 to its left: z \u2248 \u22122.326. Solve "
              f"$\\dfrac{{200 - \\mu}}{{3.2}}$ = \u22122.326, so \u03bc = 200 + 2.326(3.2) \u2248 207.44, "
              "or about <b>207.5 g</b> (rounded up so that no more than 1% are below 200 g). Table z = \u22122.33: "
              "207.46."),
          A("(e)", f"Solve $\\dfrac{{200 - 206}}{{\\sigma}}$ = \u22122.326, so \u03c3 = "
              f"$\\dfrac{{6}}{{2.326}}$ \u2248 <b>2.58 grams</b> (table: 2.58). The machine\u2019s standard deviation "
              "would have to fall from 3.2 g to about 2.58 g."),
          rubric([("(a)", "2", "1 point: names the normal distribution with mean 206 and SD 3.2 and the boundary "
                   "(z-score, labeled calculator inputs, or a labeled sketch). 1 point: correct proportion. "
                   "\u201cCalculator speak\u201d alone, such as normalcdf(\u2212E99, 200, 206, 3.2) with no labels, "
                   "earns at most 1 point overall in this question."),
                  ("(b)", "2", "1 point: both boundaries correctly standardized or labeled. 1 point: correct answer."),
                  ("(c)", "1", "Uses area 0.90 to the left (not 0.10) and gets about 210.1 g."),
                  ("(d)", "2", "1 point: correct z for 1% (\u22122.326 or \u22122.33) in a correct equation. "
                   "1 point: 207.5 g (accept 207.4)."),
                  ("(e)", "2", "1 point: correct equation with \u03c3 unknown. 1 point: correct \u03c3.")])]
    # ---------------------------------------------------------------- Q3
    s += [CondPageBreak(110), ah("Section II, Question 3 (9 points)"),
          A("(a)", kp("Experimental units:") + " the 80 warehouse workers. " + kp("Treatments:") + " the gel insole "
              "and the standard foam insole. " + kp("Response variable:") + " the foot-pain rating (0 to 10) after "
              "six weeks."),
          A("(b)", "Give each worker a different number from 1 to 80. " + kp("Use a random number generator") + " to "
              "choose integers from 1 to 80, " + kp("ignoring repeats") + ", until " + kp("40 different numbers")
              + " are chosen. These 40 workers get the gel insole; " + kp("the other 40 get the foam insole") +
              ". (Another correct method: put 80 identical slips, 40 marked G and 40 marked F, in a hat, mix them, "
              "and let each worker draw one without replacement.)"),
          A("(c)", "Shift is likely related to the response: night-shift workers may have more foot pain whatever "
              "insole they wear. A completely randomized design could, by chance, put more night-shift workers in "
              "one group. " + kp("Blocking on shift") + " compares the insoles " + kp("within groups of similar "
              "workers") + ", which " + kp("removes the variation in pain caused by shift") + " and makes the "
              "comparison more precise. To carry it out: put the 48 day-shift workers in one block and the 32 "
              "night-shift workers in another. " + kp("Within each block, randomly assign") + " half to each "
              "insole (24 and 24 in the day block, 16 and 16 in the night block), using the method in (b). "
              "Then compare the two insoles within each block."),
          A("(d)", "This keeps the workers " + kp("blind") + " to which insole they have. Pain ratings are "
              "self-reported, so a worker who knows they have the new gel insole might " + kp("expect less pain and "
              "report less pain") + " (a placebo effect). Identical-looking insoles keep expectations the same in "
              "both groups."),
          A("(e)", "Because the treatments were " + kp("randomly assigned") + ", the company can conclude that "
              + kp("the gel insole caused") + " lower foot-pain ratings on average. Because the workers were "
              + kp("volunteers, not a random sample") + ", the conclusion " + kp("applies only to workers like "
              "these") + " (warehouse workers with foot pain who would volunteer), not to all warehouse workers."),
          rubric([("(a)", "2", "2 points: all three correct. 1 point: two correct."),
                  ("(b)", "2", "E: random mechanism with labels, a way to get exactly 40 per group (repeats "
                   "ignored), and which group gets which insole. P: one of these is missing or unclear."),
                  ("(c)", "2", "1 point: explains that shift is related to the response and blocking reduces that "
                   "variation (a more precise comparison). 1 point: forms the two blocks and randomly assigns "
                   "treatments within each block."),
                  ("(d)", "1", "Workers do not know their treatment, so expectations cannot affect the "
                   "self-reported pain rating."),
                  ("(e)", "2", "1 point: cause and effect because of random assignment. 1 point: generalizes only "
                   "to workers like the volunteers because there was no random sampling.")])]
    # ---------------------------------------------------------------- Q4
    s += [CondPageBreak(110), ah("Section II, Question 4 (9 points)"),
          A("(a)", f"P(returned) = {fr(156, '1{,}200')} = <b>0.13</b>."),
          A("(b)", f"P(phone or returned) = {fr(540, '1{,}200')} + {fr(156, '1{,}200')} \u2212 "
              f"{fr(81, '1{,}200')} = {fr(615, '1{,}200')} = <b>0.5125</b>. (Or count: 540 phone orders plus the "
              "48 + 27 = 75 returned orders not on a phone.)"),
          A("(c)", f"P(returned | computer) = {fr(48, 480)} = <b>0.10</b>."),
          A("(d)", f"P(returned | phone) = {fr(81, 540)} = 0.15, but P(returned) = 0.13. "
              + kp("These are not equal, so the events are not independent") + ": knowing an order was placed on a "
              "phone changes the probability that it was returned."),
          A("(e)", f"P(both phone) = {fr(81, 156)} \u00d7 {fr(80, 155)} = {fr('6{,}480', '24{,}180')} \u2248 "
              "<b>0.2680</b>. The second fraction uses 80 and 155 because one phone order has already been chosen."),
          A("(f)", f"P(at least one returned) = 1 \u2212 P(none returned) = 1 \u2212 $0.87^3$ = 1 \u2212 0.6585 = "
              "<b>0.3415</b>."),
          rubric([("(a)", "1", "Correct probability."),
                  ("(b)", "2", "1 point: correct method (general addition rule or a correct count that does not "
                   "double count). 1 point: correct answer."),
                  ("(c)", "1", "Uses only the computer row: 48/480."),
                  ("(d)", "2", "1 point: compares two correct probabilities that test independence. 1 point: "
                   "correct conclusion linked to the comparison."),
                  ("(e)", "2", "1 point: multiplies two fractions, with the second one changed for drawing without "
                   "replacement. 1 point: correct answer. (81/156 squared earns 1 point.)"),
                  ("(f)", "1", "Uses the complement: 1 \u2212 0.87\u00b3 \u2248 0.3415.")])]
    # ---------------------------------------------------------------- Q5
    p1850 = 10 ** (D.A_LOG + D.B_LOG * 6)
    p1870 = 10 ** (D.A_LOG + D.B_LOG * 8)
    s += [CondPageBreak(110), ah("Section II, Question 5 (14 points)"),
          A("(a)", "The residual plot shows a " + kp("clear curved pattern") + ": residuals are positive at the "
              "start, negative in the middle and positive again at the end. This means the " + kp("linear model "
              "misses the curve in the data") + " (the population grew faster and faster). A high R-Sq only says "
              "the line accounts for much of the variation; " + kp("it does not show that a line is the right form") +
              "."),
          A("(b)", "<b>predicted log(population) = 6.5973 + 0.12818(decades since 1790)</b>. Reasons: (1) the "
              + kp("residual plot shows random scatter with no pattern") + "; (2) the scatterplot of log(population) "
              "against x is " + kp("very close to a straight line") + ", and R-Sq is 99.99% compared with 92.0%. "
              "(The residuals are also tiny compared with the size of the log values.)"),
          A("(c)", "Each additional decade adds 0.12818 to the predicted log(population). Since "
              f"$10^{{0.12818}}$ \u2248 {10 ** D.B_LOG:.3f}, " + kp("the predicted population is multiplied by "
              "about 1.343 each decade") + ": it " + kp("grew by about 34% per decade") + "."),
          A("(d)", f"For 1850, x = 6: predicted log(population) = 6.5973 + 0.12818(6) = 7.36638, so the predicted "
              f"population is $10^{{7.36638}}$ \u2248 <b>{p1850:,.0f}</b> people (about 23.25 million). Residual = "
              f"actual \u2212 predicted = 23,191,876 \u2212 {p1850:,.0f} \u2248 <b>{23191876 - p1850:,.0f}</b> "
              "people. The residual is negative, so the model " + kp("overestimated") + " the 1850 population "
              "slightly (by about 0.24%)."),
          A("(e)", f"For 1870, x = 8: 6.5973 + 0.12818(8) = 7.62274, so the prediction is $10^{{7.62274}}$ \u2248 "
              f"<b>{p1870 / 1e6:.2f} million</b>, about 3.4 million more than the actual count. Reasons: (1) "
              + kp("extrapolation") + ": x = 8 is outside the data used to fit the model (x = 0 to 7), so we have "
              "no evidence the pattern continues; (2) " + kp("something changed the growth pattern") + " in the "
              "1860s: the Civil War (1861\u20131865) caused many deaths and lowered immigration for a time. "
              "(Other reasonable reasons that explain why the 1790\u20131860 pattern may not continue are "
              "accepted.)"),
          A("(f)", "Doubling means multiplying by 2. Each decade the model multiplies the population by "
              f"{10 ** D.B_LOG:.3f}. Solve $1.3433^n = 2$: $n = \\dfrac{{\\log 2}}{{0.12818}}$ \u2248 "
              f"{math.log10(2) / D.B_LOG:.3f} decades \u2248 " + kp("23.5 years") + ". So the " + kp("student is "
              "right") + ": the model says the population doubled about every 23 years. (Check: "
              "$1.3433^{2.3}$ \u2248 1.97, close to 2.)"),
          rubric([("(a)", "2", "1 point: describes the curved pattern in the residual plot. 1 point: explains "
                   "that this means a line is not the right form, even with a high R-Sq."),
                  ("(b)", "3", "1 point: correct equation with \u201cpredicted\u201d (or a hat) and log(population) "
                   "as the response, variables named. 1 point each for two valid reasons (residual plot random; "
                   "transformed scatterplot linear or R-Sq near 100%)."),
                  ("(c)", "3", "1 point: back-transforms with $10^{0.12818}$. 1 point: multiplicative change of "
                   "about 1.34 (or about 34% growth). 1 point: \u201cper decade\u201d and \u201cpredicted\u201d in "
                   "context."),
                  ("(d)", "2", "1 point: predicted population about 23.25 million. 1 point: residual about "
                   "\u221256,000 people (actual minus predicted), with \u201coverestimated.\u201d"),
                  ("(e)", "2", "1 point: prediction about 41.95 million. 1 point: two different valid reasons "
                   "(extrapolation and a historical change such as the Civil War)."),
                  ("(f)", "2", "E: uses the growth factor or the slope to find a doubling time of about 23 years "
                   "and states that the student is right. P: correct method with an arithmetic error, or a correct "
                   "answer with weak support.")])]
    return s


def sources():
    s = [CondPageBreak(220), Marker("src"), Paragraph("Sources and Figure Credits", h_part),
         P("<b>Data.</b> Free-Response Question 5 uses the official U.S. census population counts for 1790\u20131870 "
           "(U.S. Census Bureau, <i>Historical Statistics of the United States, Colonial Times to 1970</i>, Part 1, "
           "p. 8, Series A 1\u20135; the 1900 count in the same series is confirmed on the Census Bureau\u2019s \u201cDecennial "
           "Census Historical Facts\u201d page, census.gov). U.S. government data are in the public domain. All "
           "other contexts and numbers in this exam are invented for this exam."),
         P("<b>Figures.</b> Every figure in this exam was drawn for this exam from the exam\u2019s own data, so "
           "there are no outside images to credit:"),
         ]
    s += bullets(["Figure 1 (histogram, multiple-choice Question 3): invented counts.",
                  "Figure 2 and the answer-key boxplot (Free-Response Question 1): the delivery-time data in the "
                  "question.",
                  "Figures 3 and 4 (Free-Response Question 5): U.S. census counts listed above, with least-squares "
                  "fits computed from them.",
                  "Normal-curve sketches beside Table A: drawn from the standard normal density."])
    s += [P("<b>Originality.</b> Every question was written for this exam with its own context, numbers and "
            "wording. No question is copied or adapted from a released AP exam, a textbook or a commercial "
            "test-prep book.")]
    return s
