"""Answer key, scoring guide and image credits for Statistics Midterm 2."""
from common import *

KEY = [("1", "C", "6", "$P(X = 3) = 1 - 0.85 = 0.15$, so $P(X \\geq 2)$ = 0.20 + 0.15 + 0.05 = 0.40."),
       ("2", "A", "7", "18% describes the sample, so it is a statistic: a sample proportion $\\hat{p}$."),
       ("3", "E", "9", "$\\sigma$ is unknown; using $s$ adds variability, so we use the $t$ distribution."),
       ("4", "C", "10", "df = (3 \u2212 1)(4 \u2212 1) = 6."),
       ("5", "D", "8", "Confidence is about capturing $p$ for <b>all</b> households, not a probability or the sample."),
       ("6", "B", "7", f"$\\sigma_{{\\bar{{x}}}}$ = {fr(12, '\\sqrt{36}')} = 2 grams."),
       ("7", "E", "6", "Fixed $n$ = 40, sprout or not, independent, same $p$. (A) is not independent (10% fails)."),
       ("8", "A", "9", "Each volunteer gives two ratings, so the data come in pairs."),
       ("9", "A", "8", "Type I: reject a true $H_0$. The program starts although only 5% leak."),
       ("10", "C", "9", "0 is a plausible value of $\\mu_{\\mathrm{new}} - \\mu_{\\mathrm{std}}$; this does not "
                        "prove the means are equal."),
       ("11", "B", "10", f"Expected 50 each; $\\chi^2$ = {fr('4 + 81 + 100 + 9', 50)} = 3.88; df = 4 \u2212 1 = 3."),
       ("12", "D", "7", "CLT with $n$ = 50: approximately normal, mean 9, SD "
                        f"{fr(6, '\\sqrt{50}')} \u2248 0.85."),
       ("13", "B", "6", "Mean 1.8(20) + 32 = 68; SD 1.8(4) = 7.2. Adding 32 does not change the SD."),
       ("14", "C", "8", "$\\left(\\dfrac{1.96}{0.03}\\right)^2(0.20)(0.80)$ = 682.95; round <b>up</b> to 683."),
       ("15", "D", "9", "df = 19, upper tail 0.01 (C = 98%): $t^*$ = 2.539."),
       ("16", "E", "10", "SE Coef of the slope: how far $b$ typically is from $\\beta$ in repeated samples."),
       ("17", "A", "7", f"SD = {sq('0.30(0.70)', 200)} = 0.0324; $z$ = 1.54; 1 \u2212 0.9382 = 0.0618."),
       ("18", "D", "6", "Geometric: $1 - 0.65^4$ = 1 \u2212 0.1785 = 0.8215."),
       ("19", "E", "8", "Power grows with a larger sample and a larger $\\alpha$."),
       ("20", "B", "10", "For a 2 \u00d7 2 table, $\\chi^2 = z^2$ = 4.41 (df = 1), and the P-value is the same.")]


def ans(text):
    return RP(text, ParagraphStyle("ansx", parent=body, spaceAfter=4))


def score_table(rows):
    data = [["Part", "Points", "What earns the points"]] + rows
    kt = table(data, col_widths=[40, 44, TEXT_W - 94], caption_text=None, align_left_cols=(2,), font_size=9,
               numbered=False)
    for f in kt._content:
        if isinstance(f, Table):
            f.repeatRows = 1
    return kt._content


def qa_head(n, pts):
    return [CondPageBreak(110), Spacer(1, 4), band(f"Question {n} &nbsp;&nbsp;({pts} points)"), Spacer(1, 5)]


def answers():
    s = [PageBreak(), Marker("an"), Paragraph("Answer Key and Scoring Guide", h_part),
         P("For teachers and for checking your own work after the exam. Probabilities are rounded to 4 decimal "
           "places. \u201cTable\u201d answers round $z$ to 2 decimal places; calculator answers are given in "
           "brackets. Either is accepted.", small),
         sec("Section I: Multiple Choice (2 points each)")]
    rows = [["No.", "Key", "Handout", "Why"]] + [[a, f"<b>{b}</b>", c, d] for a, b, c, d in KEY]
    s.append(table(rows, col_widths=[30, 32, 50, TEXT_W - 122], caption_text=None, align_left_cols=(3,),
                   font_size=9, numbered=False))
    s.append(P("Answer letters: A, B, C, D and E are each the key for 4 questions. Topics: Handouts 6, 7, 8, 9 "
               "and 10 each have 4 questions.", small))
    s.append(sec("Section II: Free Response"))
    s.append(P("Each question has a full solution followed by a scoring table. A part earns its points only for "
               "correct work that is shown; a correct number with no work earns at most half of a part\u2019s points. "
               "If an error in one part is carried into a later part and the later work is correct for that wrong "
               "value, the later part gets full credit.", small))

    # ---------------- Q1
    s += qa_head(1, 10)
    s += [ans("<b>(a)</b> $\\mu_T = \\mu_S + \\mu_M$ = 30 + 50 = <b>80 seconds</b>. Because $S$ and $M$ are independent, "
              "the variances add: $\\sigma_T = \\sqrt{4^2 + 6^2} = \\sqrt{52}$ \u2248 <b>7.211 seconds</b>."),
          ans(f"<b>(b)</b> $z$ = {fr('95 - 80', '7.211')} = 2.08, so $P(T > 95)$ = 1 \u2212 0.9812 = <b>0.0188</b> "
              f"[calculator: {C('normalcdf(95, 1E99, 80, 7.211)')} = 0.0188]."),
          ans("<b>(c)</b> $X$ is <b>binomial</b> with $n$ = 20 and $p$ = 0.0188 (each latte is over 95 s or not, the "
              "times are independent, there are 20 lattes, and $p$ is the same for each). "
              "$P(X \\geq 2) = 1 - P(X = 0) - P(X = 1) = 1 - 0.9812^{20} - 20(0.0188)(0.9812)^{19}$ = 1 \u2212 0.6841 "
              f"\u2212 0.2622 = <b>0.0537</b> [{C('1 \u2212 binomcdf(20, 0.0188, 1)')} = 0.0537; with "
              "$p$ = 0.018757, 0.0535]."),
          ans("<b>(d)</b> Let $D = T_1 - T_2$, the difference of the two baristas\u2019 times. $\\mu_D$ = 80 \u2212 80 "
              "= 0 and, because the times are independent, $\\sigma_D = \\sqrt{52 + 52} = \\sqrt{104}$ \u2248 10.198 "
              "seconds. $D$ is approximately normal. More than 10 seconds apart means $|D| > 10$: "
              "$P(|D| > 10) = 2P\\left(Z > \\dfrac{10}{10.198}\\right) = 2P(Z > 0.98)$ = 2(0.1635) = <b>0.3270</b> "
              "[calculator: 0.3268]."),
          *score_table([["(a)", "2", "1 point for the mean 80 s. 1 point for the SD $\\sqrt{52}$ \u2248 7.21 s, found "
                                    "by adding <b>variances</b> (4 + 6 = 10 earns 0 for the SD)."],
                       ["(b)", "2", "1 point for a normal calculation that shows the mean, SD and boundary (z = 2.08 or "
                                    "a labeled calculator command). 1 point for 0.0188."],
                       ["(c)", "3", "1 point for \u201cbinomial, $n$ = 20, $p$ = 0.0188\u201d (or the $p$ from (b)). "
                                    "1 point for the complement 1 \u2212 $P(X = 0)$ \u2212 $P(X = 1)$ (not "
                                    "1 \u2212 $P(X \\leq 2)$). 1 point for about 0.054."],
                       ["(d)", "3", "1 point for using the difference $D = T_1 - T_2$ with mean 0. 1 point for "
                                    "$\\sigma_D = \\sqrt{104}$ \u2248 10.20. 1 point for using <b>both</b> tails, "
                                    "about 0.327 (one tail only, 0.1635, loses this point)."]])]

    # ---------------- Q2
    s += qa_head(2, 11)
    s += [ans("<b>(a) State:</b> $H_0$: $p_A - p_N = 0$ and $H_a$: $p_A - p_N > 0$, where $p_A$ and $p_N$ are the "
              "true proportions of seedlings like these that would survive four weeks with the product and without "
              "it. $\\alpha$ = 0.05."),
          ans("<b>Plan:</b> two-sample $z$-test for $p_A - p_N$. Random: the seedlings were randomly assigned to the "
              f"two groups. \u2713 Large Counts: $\\hat{{p}}_C$ = {fr('128 + 113', '150 + 150')} = "
              f"{fr(241, 300)} \u2248 0.8033; 150(0.8033) = 120.5 and 150(0.1967) = 29.5 are both at least 10. \u2713 "
              "(Using the observed counts 128, 22, 113 and 37 is also accepted.)"),
          ans(f"<b>Do:</b> $\\hat{{p}}_A$ = {fr(128, 150)} \u2248 0.8533, $\\hat{{p}}_N$ = {fr(113, 150)} \u2248 "
              "0.7533. SE = $\\sqrt{0.8033(0.1967)\\left(\\dfrac{1}{150} + \\dfrac{1}{150}\\right)}$ \u2248 0.0459. "
              f"$z$ = {fr('0.8533 - 0.7533', '0.0459')} \u2248 <b>2.18</b>. P-value = $P(Z > 2.18)$ = 1 \u2212 0.9854 "
              f"= <b>0.0146</b> [{C('2-PropZTest')}: $z$ = 2.179, P = 0.0147]."),
          ans("<b>Conclude:</b> Because the P-value 0.0146 is less than $\\alpha$ = 0.05, we reject $H_0$. We have "
              "convincing evidence that the product increases the proportion of tomato seedlings like these that "
              "survive four weeks after being moved outdoors."),
          ans("<b>(b)</b> We rejected $H_0$, so we could have made a <b>Type I error</b>: concluding that the product "
              "increases survival when really it does not. Consequence: the nursery pays for the product (and the "
              "time to use it) on all its seedlings and gets no benefit."),
          ans("<b>(c)</b> <b>Cause:</b> this part is justified. The seedlings were randomly assigned to the groups, so "
              "this is a randomized experiment and the difference in survival can be attributed to the product. "
              "<b>Every seedling in the country:</b> this part is not justified. The 300 seedlings were one variety at "
              "one nursery, not a random sample of all tomato seedlings, so the result applies only to seedlings like "
              "these, grown in similar conditions."),
          *score_table([["(a)", "7", "State (2): 1 point for correct hypotheses about $p_A - p_N$ with \u201c>\u201d; "
                                    "1 point for defining the parameters in context. Plan (2): 1 point for naming the "
                                    "two-sample $z$-test; 1 point for checking random assignment and Large Counts "
                                    "with numbers. Do (2): 1 point for $z$ \u2248 2.18 with work; 1 point for the "
                                    "P-value \u2248 0.015. Conclude (1): decision linked to the P-value and a "
                                    "conclusion in context about the product (no \u201caccept $H_0$\u201d, no "
                                    "\u201cproves\u201d)."],
                       ["(b)", "2", "1 point for Type I, described in context. 1 point for a sensible consequence."],
                       ["(c)", "2", "1 point: cause is fine <b>because of random assignment</b>. 1 point: cannot "
                                    "generalize to all seedlings <b>because there was no random sample</b> from that "
                                    "population."]])]

    # ---------------- Q3
    d = [round(a - b, 2) for a, b in zip(D.Q3_LOW, D.Q3_REF)]
    dtxt = ", ".join(f"{v:.1f}".replace("-", "\u2212") for v in d)
    s += qa_head(3, 12)
    s += [ans("<b>(a)</b> Both instruments measured the <b>same water at the same moment</b>, so the two readings at "
              "a site belong together; the two lists are not independent samples. The temperatures change a lot from "
              "site to site (about 12 to 19 \u00b0C), and pairing removes this site-to-site variation, so the small "
              "difference between the instruments is easier to see."),
          ans(f"<b>(b)</b> Differences (low-cost \u2212 reference): {dtxt}."),
          ans("<b>State:</b> a 95% confidence interval for $\\mu_{\\mathrm{diff}}$ = the true mean difference in "
              "readings (low-cost \u2212 reference) for sites along this river."),
          ans("<b>Plan:</b> paired $t$-interval for $\\mu_{\\mathrm{diff}}$. Random: 12 randomly chosen sites. \u2713 "
              "10%: 12 is less than 10% of all possible sites along the river. \u2713 Normal: $n$ = 12 < 30, but the "
              "dotplot of the differences has no strong skewness and no outliers. \u2713"),
          ans(f"<b>Do:</b> $\\bar{{x}}_{{\\mathrm{{diff}}}}$ = 0.2833 \u00b0C, $s_{{\\mathrm{{diff}}}}$ = 0.2588 \u00b0C, "
              f"df = 11, $t^*$ = 2.201. 0.2833 \u00b1 2.201{fr('0.2588', '\\sqrt{12}')} = 0.2833 \u00b1 0.1644 = "
              f"<b>(0.119, 0.448) \u00b0C</b> [{C('TInterval')} on the differences: (0.119, 0.448)]."),
          ans("<b>Conclude:</b> We are 95% confident that the interval from 0.119 \u00b0C to 0.448 \u00b0C captures "
              "the true mean difference in readings (low-cost minus reference) for sites along this river. That is, "
              "on average the low-cost sensor reads between about 0.12 and 0.45 \u00b0C higher."),
          ans("<b>(c)</b> <b>The correction:</b> 0.5 is <b>not</b> in the interval, so an average error of 0.5 \u00b0C "
              "is not plausible; subtracting 0.5 \u00b0C would likely over-correct. The data suggest a smaller "
              "correction (somewhere from about 0.12 to 0.45 \u00b0C). <b>A difference:</b> 0 is <b>not</b> in the "
              "interval, so 0 is not a plausible value of $\\mu_{\\mathrm{diff}}$. This gives convincing evidence, "
              "at the $\\alpha$ = 0.05 level for a two-sided test, that the sensor and the reference thermometer "
              "differ on average (the sensor reads higher)."),
          *score_table([["(a)", "2", "1 point: the two readings are on the same water at each site (pairs, not "
                                    "independent samples). 1 point: pairing removes site-to-site variation."],
                       ["(b)", "7", "State (1): parameter $\\mu_{\\mathrm{diff}}$ in context with the order of "
                                    "subtraction, and 95%. Plan (2): 1 point for naming the paired $t$-interval; "
                                    "1 point for Random, 10% and Normal with a reason (the dotplot of the "
                                    "<b>differences</b>). Do (3): 1 point for $\\bar{x}_{\\mathrm{diff}}$ and "
                                    "$s_{\\mathrm{diff}}$; 1 point for df = 11 and $t^*$ = 2.201; 1 point for "
                                    "(0.119, 0.448). Conclude (1): \u201cWe are 95% confident \u2026 captures the true "
                                    "mean difference \u2026\u201d in context."],
                       ["(c)", "3", "1 point: 0.5 is not in the interval, so the 0.5 \u00b0C correction is not "
                                    "supported. 1 point: 0 is not in the interval, so there is convincing evidence of "
                                    "a difference. 1 point: links the interval to a two-sided test at "
                                    "$\\alpha$ = 0.05 (values in the interval are plausible)."]])]

    # ---------------- Q4
    s += qa_head(4, 12)
    s += [ans(f"<b>(a)</b> Expected count = {fr('(\\mathrm{row\\ total})(\\mathrm{column\\ total})', '\\mathrm{table\\ total}')}"
              f" = {fr('120 \\times 48', 400)} = <b>14.40</b>. Component = {fr('(8 - 14.40)^2', '14.40')} = "
              f"{fr('40.96', '14.40')} \u2248 <b>2.844</b>."),
          ans("<b>(b) State:</b> $H_0$: there is no association between age group and main way of getting to work "
              "among all workers in this area. $H_a$: there is an association. $\\alpha$ = 0.01."),
          ans("<b>Plan:</b> chi-square test for independence (one random sample, two categorical variables). Random: "
              "random sample. \u2713 10%: 400 is less than 10% of all workers in a large metropolitan area. \u2713 "
              "Large Counts: all expected counts are at least 5 (the smallest is 10.20). \u2713"),
          ans("<b>Do:</b> the eleven given components add to 19.293, so $\\chi^2$ = 19.293 + 2.844 \u2248 <b>22.14</b> "
              "with df = (3 \u2212 1)(4 \u2212 1) = <b>6</b>. Table C, row df = 6: 22.14 is between 20.25 "
              "($p$ = 0.0025) and 22.46 ($p$ = 0.001), so 0.001 < P-value < 0.0025 "
              f"[{C('\u03c7\u00b2-Test')}: $\\chi^2$ = 22.14, P = <b>0.0011</b>]."),
          ans("<b>Conclude:</b> Because the P-value (about 0.0011) is less than $\\alpha$ = 0.01, we reject $H_0$. We "
              "have convincing evidence of an association between age group and main way of getting to work among "
              "all workers in this area."),
          ans("<b>(c)</b> The largest component is 4.523, for workers aged <b>18 to 34</b> who use <b>public "
              "transit</b>. Observed 24 is much more than expected 15.60, so young workers use public transit more "
              "often than we would expect if there were no association. (Close behind: young workers bike or walk "
              "more than expected, 18 vs 11.05, and workers 55 and older drive more than expected, 86 vs 70.80.)"),
          *score_table([["(a)", "2", "1 point for 14.40 with the row-times-column work. 1 point for the component "
                                    "2.844 (accept 2.84)."],
                       ["(b)", "8", "State (2): 1 point for hypotheses about association (not about means or one "
                                    "proportion); 1 point for context and $\\alpha$. Plan (2): 1 point for naming the "
                                    "chi-square test for independence (homogeneity earns this point only with a "
                                    "reason); 1 point for Random, 10% and expected counts \u2265 5 with numbers. Do "
                                    "(3): 1 point for $\\chi^2$ \u2248 22.14; 1 point for df = 6; 1 point for the "
                                    "P-value (range or 0.0011). Conclude (1): decision at $\\alpha$ = 0.01 and "
                                    "conclusion in context."],
                       ["(c)", "2", "1 point for naming the cell (18 to 34, public transit). 1 point for comparing "
                                    "24 with 15.60 and saying what it means for the association."]])]

    # ---------------- Q5
    s += qa_head(5, 15)
    s += [ans("<b>(a)</b> $\\hat{y}$ = 3.699 + 0.2339$x$, where $\\hat{y}$ = predicted average weekly visits "
              "(hundreds) and $x$ = open hours per week. <b>Slope:</b> for each additional hour a library is open per "
              "week, the predicted weekly visits go up by about 0.234 hundred, that is, about <b>23 visits</b>."),
          ans("<b>(b)</b> <b>Linear:</b> the scatterplot shows a linear pattern and the residual plot shows no curved "
              "pattern. \u2713 <b>Independent:</b> random sample, and 16 is less than 10% of the more than 300 public "
              "libraries. \u2713 <b>Normal:</b> the dotplot of the residuals is roughly symmetric with no outliers. "
              "\u2713 <b>Equal SD:</b> the residual plot shows about the same vertical spread for all values of "
              "$x$. \u2713 <b>Random:</b> random sample of libraries. \u2713 All conditions are met."),
          ans("<b>(c)</b> From the output, $t$ = <b>2.87</b> with df = 16 \u2212 2 = 14. The output\u2019s P-value "
              "0.012 is two-sided, so the one-sided P-value is $\\dfrac{0.012}{2}$ \u2248 <b>0.006</b> (calculator: "
              "0.0062). Because 0.006 < 0.05, we reject $H_0$. We have convincing evidence of a positive linear "
              "relationship between open hours and weekly visits for all public libraries in the state."),
          ans("<b>(d) (i)</b> Shuffling the visit counts breaks any link between a library\u2019s hours and its "
              "visits, so in the shuffled data there is no association, as when $\\beta$ = 0. Any slope from shuffled "
              "data comes from chance alone. <b>(ii)</b> Only <b>3</b> of the 200 simulated slopes are 0.234 or "
              "larger (the dots at 0.25 and 0.27), so the estimated P-value is $\\dfrac{3}{200}$ = <b>0.015</b>. "
              "<b>(iii)</b> The simulation estimate (about 0.015) is a little larger than the $t$-test P-value "
              "(about 0.006), but both are well below 0.05. Both methods say a slope as large as 0.234 would be very "
              "unusual if there were no association, so they lead to the same conclusion."),
          ans(f"<b>(e)</b> df = 14, $t^*$ = 2.145. $b \\pm t^*\\,\\mathrm{{SE}}_b$ = 0.2339 \u00b1 2.145(0.08154) = "
              "0.2339 \u00b1 0.1749 = <b>(0.059, 0.409)</b>. We are 95% confident that the interval from 0.059 to "
              "0.409 captures the slope of the population regression line: for libraries open one more hour per "
              "week, average weekly visits are higher by between about 6 and 41 visits. <b>Cause:</b> no. This is an "
              "observational study; the libraries were not randomly assigned their hours. Other variables, such as "
              "the size of the town a library serves, could lead to both longer hours and more visits."),
          *score_table([["(a)", "2", "1 point for the equation with $\\hat{y}$ (not $y$) and both variables defined. "
                                    "1 point for the slope as a <b>predicted</b> (or average) change per extra hour, in "
                                    "context."],
                       ["(b)", "3", "3 points: all of Linear, Independent (with 10%), Normal, Equal SD and Random "
                                    "checked with a reason from the graphs or the design. 2 points: three or four "
                                    "checked correctly. 1 point: one or two."],
                       ["(c)", "3", "1 point for $t$ = 2.87 (df 14). 1 point for halving the two-sided P-value "
                                    "(about 0.006). 1 point for the decision and a conclusion in context about "
                                    "<b>all</b> libraries in the state."],
                       ["(d)", "4", "(i) 1 point: shuffling removes any association, so it models $H_0$. (ii) 1 point "
                                    "for counting the slopes at least 0.234 (3; a count of 3 or 4 is accepted); 1 "
                                    "point for dividing by 200. (iii) 1 point for comparing the two P-values and "
                                    "saying both lead to rejecting $H_0$."],
                       ["(e)", "3", "1 point for the interval (0.059, 0.409) with df = 14 and $t^*$ = 2.145. 1 point "
                                    "for the interpretation in context. 1 point for \u201cno cause and effect, "
                                    "because this is an observational study\u201d with a possible other "
                                    "variable."]])]
    return s


# ------------------------------------------------------------------ credits
def credits():
    s = [CondPageBreak(230), Marker("cr"), Paragraph("Image Credits", h_part),
         P("The four photographs are public domain or CC0 (no copyright restrictions). They were taken from the "
           "sample images distributed with the open-source scikit-image library (version 0.26), whose documentation "
           "records each image\u2019s origin and license. The images were only resized for printing.", small)]
    rows = [["Where", "Image", "Source", "License"],
            ["Question 5 (Section I)", "Chelsea the cat", "Photograph by Stefan van der Walt; scikit-image sample "
             "image \u201cchelsea\u201d", "CC0 (public domain dedication by the photographer)"],
            ["Question 11 (Section I)", "Hubble eXtreme Deep Field (2012)", "NASA, HubbleSite news release 2012-37; "
             "scikit-image sample image \u201chubble_deep_field\u201d", "Public domain (NASA image)"],
            ["Question 18 (Section I)", "Falcon 9 launch carrying the DSCOVR satellite, Cape Canaveral, 2015",
             "SpaceX Photos on Flickr; scikit-image sample image \u201crocket\u201d",
             "Public domain (released by SpaceX)"],
            ["Question 1 (Section II)", "Coffee cup", "Photograph by Rachel Michetti, courtesy of Pikolo Espresso "
             "Bar; scikit-image sample image \u201ccoffee\u201d", "CC0 (public domain dedication by the "
             "photographer)"]]
    s.append(table(rows, col_widths=[92, 110, 160, TEXT_W - 362], caption_text=None, align_left_cols=(0, 1, 2, 3),
                   font_size=8.8, numbered=False))
    s.append(P("<b>Graphs made for this exam.</b> The dotplot in Question 3, the scatterplot, residual plot and "
               "simulation dotplot in Question 5, and the two regression outputs were made from the exam\u2019s own "
               "made-up data, because each question needs a graph of its own numbers. No graph or question was "
               "copied from a textbook, a released exam or a test-preparation book.", small))
    return s
