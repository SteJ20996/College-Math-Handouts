"""Parts 4-6 of Statistics Handout 10."""
from content_a import *


def chi_output(rows, cols, obs, exp, cnt, chi_line, missing=()):
    """Chi-square output in the common software layout: observed, expected and contribution in each cell."""
    mono = ParagraphStyle("mo2", fontName="Mono", fontSize=8.8, leading=11.5, alignment=TA_CENTER)
    monl = ParagraphStyle("mo2l", parent=mono, alignment=TA_LEFT)
    data = [[Paragraph("", mono)] + [Paragraph(c, mono) for c in cols] + [Paragraph("Total", mono)]]
    for i, r in enumerate(rows):
        line = [Paragraph(r, monl)]
        for j in range(len(cols)):
            e = "?" if (i, j) in missing else f"{exp[i][j]:.2f}"
            c = "?" if (i, j) in missing else f"{cnt[i][j]:.3f}"
            line.append(Paragraph(f"{obs[i][j]}<br/>{e}<br/>{c}", mono))
        line.append(Paragraph(str(sum(obs[i])), mono))
        data.append(line)
    ct = [sum(obs[i][j] for i in range(len(rows))) for j in range(len(cols))]
    data.append([Paragraph("Total", monl)] + [Paragraph(str(v), mono) for v in ct] +
                [Paragraph(str(sum(ct)), mono)])
    w = [110] + [80] * len(cols) + [60]
    t = Table(data, colWidths=w)
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.7, GRID), ("BACKGROUND", (0, 0), (-1, -1), GRAYROW),
                           ("LINEBELOW", (0, 0), (-1, 0), 0.5, GRID), ("LINEABOVE", (0, -1), (-1, -1), 0.5, GRID),
                           ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("TOPPADDING", (0, 0), (-1, -1), 3),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 4)]))
    t.hAlign = "CENTER"
    note = Paragraph(f'<font name="Mono" size="8.8">{chi_line}</font>', bodyc)
    cap = Paragraph("Each cell shows the observed count, the expected count and the contribution to chi-square.",
                    caption)
    return KeepTogether([Spacer(1, 4), t, Spacer(1, 3), note, cap])


# ------------------------------------------------------------------ Part 4
def part4():
    s = part_head("p4", "Part 4. Two-Way Tables and Expected Counts", need=140)
    s += [sec("4.1 Two categorical variables"),
          P("In Handout 3 we used <b>two-way tables</b> to describe two categorical variables, and we compared "
            "<b>conditional distributions</b> (the percents in each row) with segmented bar charts. Now we ask: "
            "could the differences we see between the rows be due to chance alone? There are two common situations."),
          *bullets(["<b>Several groups, one variable.</b> We take separate random samples from two or more populations, "
                    "or we randomly assign subjects to two or more treatments. Then we ask whether the distribution of "
                    "one categorical variable is the <b>same</b> in every group. This is a test for "
                    "<b>homogeneity</b> (Part 5).",
                    "<b>One group, two variables.</b> We take one random sample and record two categorical variables for "
                    "each individual. Then we ask whether there is an <b>association</b> between the two variables. "
                    "This is a test for <b>independence</b> (Part 6)."]),
          P("Both tests use the same expected counts, the same $\\chi^2$ statistic and the same df. Only the way the "
            "data are collected, the hypotheses and the conclusion are different."),
          sec("4.2 Expected counts in a two-way table"),
          box("Expected counts and df for a two-way table", [
              disp("\\mathrm{expected\\ count} = \\dfrac{(\\mathrm{row\\ total})(\\mathrm{column\\ total})}"
                   "{\\mathrm{table\\ total}}", size=12.5, space=2),
              disp("\\chi^2 = \\sum_{\\mathrm{all\\ cells}} \\dfrac{(\\mathrm{O} - \\mathrm{E})^2}{\\mathrm{E}}, "
                   "\\qquad \\mathrm{df} = (r - 1)(c - 1)", size=12, space=2),
              "Here $r$ is the number of rows and $c$ is the number of columns, <b>not</b> counting the totals."],
              "key"),
          P("Why this formula? If there is no difference between the rows, every row should have the same "
            "distribution as the whole table. The overall proportion in column $j$ is (column total)/(table total), "
            "so a row with a given row total should have about (row total) \u00d7 (column total)/(table total) "
            "individuals in column $j$.")]
    s += example("4.1", "Where do students sit?", [
        "A teacher records where students choose to sit on the first day in her morning and afternoon classes:",
        obs_table(D.SEAT_ROWS, D.SEAT_COLS, D.SEAT, col_w=62, first_w=110,
                  caption_text="Seat choice by class (observed counts).", key="t_seat"),
        "(a) Find the expected counts. (b) Compute $\\chi^2$ and give the df."], [
        side([labeled("(a)", f"Morning, Front: {fr('70 \\times 38', 150)} = 17.73. Morning, Middle: "
                      f"{fr('70 \\times 62', 150)} = 28.93. Morning, Back: {fr('70 \\times 50', 150)} = 23.33."),
              P("The afternoon row is found the same way (80 \u00d7 38/150 = 20.27, and so on), or by subtraction "
                "from the column totals: 38 \u2212 17.73 = 20.27, 62 \u2212 28.93 = 33.07, 50 \u2212 23.33 = 26.67.",
                step)],
             [figure(F("seat"), "Conditional distributions of seat choice.", width=TEXT_W * 0.45, key="f_seat")],
             TEXT_W * 0.53),
        table([["", "Front", "Middle", "Back", "Total"],
               ["<b>Morning</b>", "24 (17.73)", "30 (28.93)", "16 (23.33)", "70"],
               ["<b>Afternoon</b>", "14 (20.27)", "32 (33.07)", "34 (26.67)", "80"],
               ["<b>Total</b>", "38", "62", "50", "150"]],
              col_widths=[90, 80, 80, 80, 50], align_left_cols=(0,),
              caption_text="Observed counts with expected counts in parentheses.", key="t_seate"),
        labeled("(b)", "There are six components, one for each cell:"),
        disp("\\chi^2 = \\dfrac{(24 - 17.73)^2}{17.73} + \\dfrac{(30 - 28.93)^2}{28.93} + \\cdots + "
             "\\dfrac{(34 - 26.67)^2}{26.67} = 2.215 + 0.039 + 2.305 + 1.938 + 0.034 + 2.017 = 8.55", size=10.5),
        P("df = (2 \u2212 1)(3 \u2212 1) = <b>2</b>. (With unrounded expected counts, $\\chi^2$ = 8.547.)", step)], max_blank=100, head_n=0)
    s += example("4.2", "Why df = (r \u2212 1)(c \u2212 1)?", [
        "In a 2 \u00d7 3 table the row and column totals are known. How many cell counts can we choose freely before "
        "the rest are fixed?"], [
        P("Choose the two counts in the first row (for example 24 and 30 in Table [[t_seat]]). Then the third count "
          "in that row is fixed by the row total (70 \u2212 24 \u2212 30 = 16), and every count in the second row is "
          "fixed by the column totals (38 \u2212 24 = 14, and so on). So only <b>2</b> counts are free: "
          "df = (2 \u2212 1)(3 \u2212 1) = 2. In general, (r \u2212 1)(c \u2212 1) counts are free.", step)])
    s += checkpoint(4, [
        ("4.1", "A two-way table of 400 people has a row with total 120 and a column with total 75. Find the expected "
                "count for the cell in that row and column."),
        ("4.2", "Find the df of the chi-square test for a table with (a) 2 rows and 2 columns; (b) 3 rows and 4 "
                "columns; (c) 5 rows and 2 columns; (d) 4 rows and 4 columns."),
        ("4.3", "A random sample of 120 adults in a city were asked where they live and which pet they have:", [], [
            obs_table(["Apartment", "House"], ["Dog", "Cat", "No pet"], D.CP44, col_w=58, first_w=90),
            RP("(a)&nbsp;&nbsp;Find all six expected counts. Check that each row of expected counts adds up to the row "
               "total.", part),
            RP("(b)&nbsp;&nbsp;Explain in words what the expected count for \u201cApartment, Dog\u201d means.", part)]),
        ("4.4", "For the table in Problem 4.3, compute all six components and $\\chi^2$, and give the df. Which "
                "cells contribute the most?"),
        ("4.5", "In a 2 \u00d7 3 table, the row totals are 60 and 40, and the column totals are 30, 50 and 20. The "
                "counts in the first row are 24, 26 and 10.",
         ["Fill in the counts in the second row.", "Find all the expected counts.",
          "Compute $\\chi^2$.", "Use this table to explain why df = 2."])])
    return s


# ------------------------------------------------------------------ Part 5
def part5():
    s = part_head("p5", "Part 5. The Chi-Square Test for Homogeneity", need=140)
    s += [sec("5.1 The test"),
          box("Chi-square test for homogeneity", [
              "<b>Use it when:</b> the data come from <b>independent random samples</b> from two or more populations, "
              "or from two or more <b>treatment groups</b> in a randomized experiment, and we record one categorical "
              "variable.",
              "<b>Hypotheses.</b> $H_0$: there is no difference in the distribution of [the variable] among [the "
              "populations or treatments]. $H_a$: there is a difference in the distribution of [the variable] among "
              "[the populations or treatments].",
              "<b>Conditions.</b>",
              "* <b>Random:</b> independent random samples, or random assignment to treatments.",
              "* <b>10%:</b> when sampling without replacement, each sample is at most 10% of its population.",
              "* <b>Large Counts:</b> all expected counts are at least 5.",
              "<b>Statistic.</b> $\\chi^2$ with expected counts (row total)(column total)/(table total), "
              "df = (r \u2212 1)(c \u2212 1). The P-value is the area to the right of $\\chi^2$.",
              f"<b>Calculator:</b> enter the observed counts (without totals) in matrix [A] ({C('2nd, MATRIX, EDIT, 1:[A]')}). "
              f"Then {C('STAT, TESTS, ' + CHI + '-Test')} with Observed: [A], Expected: [B]. The expected "
              "counts are stored in [B]."], "key")]
    s += example("5.1", "Three ways to quit smoking", [
        "Researchers randomly assigned 300 volunteers who wanted to stop smoking to three treatments, 100 to each: a "
        "nicotine patch, nicotine gum, or counseling only. After 6 months they recorded each volunteer\u2019s smoking "
        "status:",
        obs_table(D.QUIT_ROWS, D.QUIT_COLS, D.QUIT, col_w=62, first_w=110,
                  caption_text="Smoking status after 6 months (observed counts).", key="t_quit"),
        figure(F("quit"), "Segmented bar chart of smoking status for each treatment.", width=TEXT_W * 0.68,
               key="f_quit"),
        "Do the data give convincing evidence at $\\alpha$ = 0.05 that the distribution of smoking status after 6 "
        "months is not the same for the three treatments?"], [
        labeled("State.", "$H_0$: there is no difference in the distribution of smoking status after 6 months among "
                "the three treatments for people like these volunteers. $H_a$: there is a difference. $\\alpha$ = "
                "0.05."),
        labeled("Plan.", "Chi-square test for homogeneity. Random: the volunteers were randomly assigned to the "
                "treatments \u2713. (The 10% condition is not needed: this is an experiment, not a sample from a "
                "population.) Large Counts: each row has expected counts "
                f"{fr('100 \\times 75', 300)} = 25, {fr('100 \\times 113', 300)} = 37.67 and "
                f"{fr('100 \\times 112', 300)} = 37.33. All are at least 5 \u2713."),
        labeled("Do.", "The nine components are"),
        table([["", "Quit", "Cut down", "No change"],
               ["<b>Patch</b>", "3.240", "0.003", "2.333"],
               ["<b>Gum</b>", "0.040", "0.189", "0.074"],
               ["<b>Counseling only</b>", "4.000", "0.145", "1.574"]],
              col_widths=[110, 70, 70, 70], align_left_cols=(0,), caption_text="Components of chi-square.",
              key="t_quitc"),
        side([P("$\\chi^2$ = 11.60 with df = (3 \u2212 1)(3 \u2212 1) = 4. In the row df = 4, 11.60 is between 11.14 "
                "($p$ = 0.025) and 11.67 ($p$ = 0.02), so 0.02 < P-value < 0.025. Calculator: "
                f"{C(CHI + '-Test')} gives $\\chi^2$ = 11.60, P-value = <b>0.0206</b>.", step)],
             [figure(F("quit_p"), "P-value: area to the right of 11.60.", width=TEXT_W * 0.38, key="f_qp")],
             TEXT_W * 0.6),
        labeled("Conclude.", "Because the P-value of 0.0206 is less than $\\alpha$ = 0.05, we reject $H_0$. There is "
                "convincing evidence that the distribution of smoking status after 6 months is not the same for the "
                "three treatments. Because the treatments were randomly assigned, the treatments <b>caused</b> the "
                "difference, for volunteers like these."),
        labeled("Follow-up.", "The largest components are Counseling only, Quit (4.000: 15 quit but 25 were "
                "expected) and Patch, Quit (3.240: 34 quit but 25 were expected). The main difference is that more "
                "people quit with the patch and fewer quit with counseling only than we would expect if the "
                "treatments were equally effective.")])
    s += [sec("5.2 A 2 \u00d7 2 table: chi-square and the two-proportion z-test"),
          P("When the table has only two rows and two columns, we can also use the two-sample z-test for "
            "$p_1 - p_2$ from Handout 8. The two tests always give the <b>same P-value</b> for a two-sided "
            "alternative, and $\\chi^2 = z^2$.")]
    s += example("5.2", "Biking to work in two cities", [
        "Independent random samples of 150 workers in City A and 150 workers in City B were asked whether they bike to "
        "work at least once a week. In City A, 45 said yes; in City B, 30 said yes. Compare the chi-square test and "
        "the two-proportion z-test for $H_0$: $p_A = p_B$ against $H_a$: $p_A \\neq p_B$."], [
        labeled("Chi-square.", "The table is Yes 45, 30 and No 105, 120. The expected counts are "
                f"{fr('150 \\times 75', 300)} = 37.5 (Yes) and 112.5 (No) in each city, all at least 5. "),
        disp("\\chi^2 = \\dfrac{(45 - 37.5)^2}{37.5} + \\dfrac{(105 - 112.5)^2}{112.5} + "
             "\\dfrac{(30 - 37.5)^2}{37.5} + \\dfrac{(120 - 112.5)^2}{112.5} = 1.5 + 0.5 + 1.5 + 0.5 = 4.00",
             size=10.5),
        P("df = 1, P-value = 0.0455.", step),
        labeled("z-test.", "$\\hat{p}_A$ = 0.30, $\\hat{p}_B$ = 0.20, pooled $\\hat{p}_C$ = 75/300 = 0.25."),
        disp("z = \\dfrac{0.30 - 0.20}{\\sqrt{0.25(0.75)\\left(\\dfrac{1}{150} + \\dfrac{1}{150}\\right)}} = "
             "\\dfrac{0.10}{0.05} = 2.00", size=11.5),
        P("The two-sided P-value is 2(0.0228) = <b>0.0455</b>, the same as for the chi-square test, and "
          "$z^2$ = 2.00$^2$ = 4.00 = $\\chi^2$. At $\\alpha$ = 0.05 both tests reject $H_0$.", step),
        P("Use the z procedures when you want a <b>one-sided</b> test or a <b>confidence interval</b> for "
          "$p_1 - p_2$. The chi-square test can only test \u201cdifferent\u201d, and it gives no interval.", step)])
    s += checkpoint(5, [
        ("5.1", "Independent random samples of 100 teenagers, 100 adults aged 20 to 49 and 100 adults aged 50 and over "
                "were asked which kind of music they listen to most (pop, rock, hip-hop or other). Write the "
                "hypotheses for a chi-square test for homogeneity, and give the df."),
        ("5.2", "Two independent random samples of 20 students each are classified into three categories:", [], [
            table([["", "Category 1", "Category 2", "Category 3"], ["<b>Sample 1</b>", "12", "6", "2"],
                   ["<b>Sample 2</b>", "8", "9", "3"]], col_widths=[80, 70, 70, 70], align_left_cols=(0,)),
            RP("Is the Large Counts condition met? If not, what could you do?",
               ParagraphStyle("pi2", parent=body, leftIndent=25))]),
        ("5.3", "Independent random samples of 100 students were taken at each of three large high schools. Each "
                "student said where they usually get lunch:", [], [
            obs_table(["School A", "School B", "School C"], ["Cafeteria", "From home", "Off campus"], D.CP53,
                      col_w=64, first_w=90),
            RP("Is there convincing evidence at $\\alpha$ = 0.05 that the distribution of lunch choice is not the same "
               "at the three schools? Use the four steps, and do a follow-up analysis if you reject $H_0$.",
               ParagraphStyle("pi3", parent=body, leftIndent=25))]),
        ("5.4", "An online store randomly showed one of three ads to each of 300 visitors, 100 per ad, and recorded "
                "whether the visitor bought something:", [], [
            obs_table(["Ad 1", "Ad 2", "Ad 3"], ["Bought", "Did not buy"], D.CP54, col_w=70, first_w=80),
            RP("(a)&nbsp;&nbsp;Use the four steps to test, at $\\alpha$ = 0.01, whether the ads differ in the "
               "distribution of buying.", part),
            RP("(b)&nbsp;&nbsp;Which cells contribute the most? Can the store say that the ads cause the difference? "
               "Explain.", part)]),
        ("5.5", "Independent random samples of 200 teenagers and 200 adults were asked whether they read news online "
                "every day. 58 of the teenagers and 82 of the adults said yes.",
         ["Do a chi-square test for homogeneity. Find $\\chi^2$ and the P-value.",
          "Find the $z$ statistic for the two-sample z-test of $H_0$: $p_T = p_A$. Show that $z^2 = \\chi^2$.",
          "A reporter wants to test whether adults are <b>more</b> likely than teenagers to read news online every "
          "day. Which test should she use, and what is the P-value?"])])
    return s


# ------------------------------------------------------------------ Part 6
def part6():
    s = part_head("p6", "Part 6. The Chi-Square Test for Independence", need=140)
    s += [sec("6.1 The test"),
          box("Chi-square test for independence", [
              "<b>Use it when:</b> the data come from <b>one random sample</b>, and we record <b>two</b> categorical "
              "variables for each individual.",
              "<b>Hypotheses.</b> $H_0$: there is no association between [variable 1] and [variable 2] in [the "
              "population]. $H_a$: there is an association between [variable 1] and [variable 2] in [the "
              "population]. (We can also write $H_0$: the two variables are independent.)",
              "<b>Conditions.</b> Random (one random sample); 10% ($n \\leq 0.10N$); Large Counts (all expected "
              "counts at least 5).",
              "<b>Statistic, df, P-value and calculator:</b> exactly as for homogeneity."], "key"),
          P("<b>Independent</b> means that knowing the value of one variable does not change the distribution of the "
            "other. If age group and news source were independent, every age group would have the same "
            "distribution of news source.")]
    nt = __import__("stat10").twoway(D.NEWS)
    s += example("6.1", "Age and news source", [
        "A random sample of 450 adults in a large city were asked their age group and their main source of news. "
        "The table shows the observed counts with the expected counts in parentheses.",
        obs_table(D.NEWS_ROWS, D.NEWS_COLS, D.NEWS, col_w=82, first_w=90, exp=nt["exp"],
                  caption_text="Main news source by age group: observed (expected).", key="t_news"),
        "Do these data give convincing evidence at $\\alpha$ = 0.05 of an association between age group and main "
        "news source for adults in the city?"], [
        labeled("State.", "$H_0$: there is no association between age group and main news source for adults in the "
                "city. $H_a$: there is an association. $\\alpha$ = 0.05."),
        labeled("Plan.", "Chi-square test for independence. Random: one random sample \u2713. 10%: 450 is less than 10% "
                "of the adults in a large city \u2713. Large Counts: the smallest expected count is "
                f"{fr('140 \\times 95', 450)} = 29.56, so all are at least 5 \u2713."),
        labeled("Do.", "The components are 11.667, 2.976, 3.089 (18\u201334), 0.052, 0.061, 0.423 (35\u201354) and "
                "12.500, 1.992, 5.614 (55 and older). $\\chi^2$ = <b>38.37</b>, df = (3 \u2212 1)(3 \u2212 1) = 4. "
                "In the row df = 4, 38.37 is beyond 20.00, so P-value < 0.0005. Calculator: P-value \u2248 "
                "0.0000001."),
        labeled("Conclude.", "Because the P-value is less than $\\alpha$ = 0.05, we reject $H_0$. There is convincing "
                "evidence of an association between age group and main news source for adults in this city."),
        figure(F("news"), "Percent of each age group with each main news source.", width=TEXT_W * 0.66, key="f_news"),
        labeled("Follow-up.", "The largest components are 55 and older, Social media (12.500: 25 observed, 50 "
                "expected) and 18\u201334, Social media (11.667: 70 observed, 46.67 expected). Younger adults use "
                "social media as their main source more often, and older adults less often, than independence would "
                "predict. This is an observational study, so it shows an association, not that age <b>causes</b> "
                "the choice of news source.")])
    s += [sec("6.2 Which chi-square test?"),
          table([["", "Goodness of fit", "Homogeneity", "Independence"],
                 ["Data", "one sample, one variable", "several samples or treatment groups, one variable",
                  "one sample, two variables"],
                 ["$H_0$", "the claimed distribution is correct", "the distribution is the same in every group",
                  "no association between the variables"],
                 ["Expected counts", "$n \\times p_i$", "(row total)(column total)/(table total)", "the same"],
                 ["df", "categories \u2212 1", "(r \u2212 1)(c \u2212 1)", "(r \u2212 1)(c \u2212 1)"]],
                col_widths=[78, 120, 140, 120], align_left_cols=(0, 1, 2, 3), font_size=9,
                caption_text="The three chi-square tests.", key="t_three"),
          P("The key question is <b>how the data were collected</b>. Ask: is there one sample or several? Is one "
            "variable recorded, or two?")]
    s += example("6.2", "Choosing the test", [
        "Which chi-square test should be used? (a) A random sample of 300 voters is asked their age group and whether "
        "they support a new park. (b) Random samples of 100 students from each of four colleges are asked their field "
        "of study. (c) The colors of a random sample of 500 cars in a city are compared with the national "
        "distribution of car colors."], [
        labeled("(a)", "<b>Independence</b>: one sample, two variables (age group and support)."),
        labeled("(b)", "<b>Homogeneity</b>: four separate samples, one variable (field of study)."),
        labeled("(c)", "<b>Goodness of fit</b>: one sample, one variable, compared with a claimed distribution.")])
    s += checkpoint(6, [
        ("6.1", "Name the chi-square test (goodness of fit, homogeneity or independence) for each study.",
         ["A random sample of 1,000 adults is classified by education level and by whether they voted.",
          "Patients are randomly assigned to three drugs, and each patient\u2019s side effects are rated none, mild "
          "or strong.",
          "A teacher checks whether the answers A to E on a long test bank are equally common, using a random sample "
          "of 150 questions.",
          "Separate random samples of shoppers at three stores record their method of payment."]),
        ("6.2", "Write the hypotheses for the test in Problem 6.1(a), in context."),
        ("6.3", "A random sample of 200 moviegoers at a large theater chain were asked their age and their favorite "
                "kind of movie:", [], [
            obs_table(["Under 30", "30 and over"], ["Action", "Comedy", "Drama"], D.CP63, col_w=58, first_w=90),
            RP("Use the four steps to test, at $\\alpha$ = 0.05, whether there is an association between age group "
               "and favorite kind of movie for the chain\u2019s moviegoers.",
               ParagraphStyle("pi4", parent=body, leftIndent=25))]),
        ("6.4", "A random sample of 200 teenagers in a large city recorded their screen time in the hour before bed "
                "and how long they usually sleep:", [], [
            obs_table(["1 hour or more", "Less than 1 hour"], ["Under 7 h", "7 to 8 h", "Over 8 h"], D.CP64,
                      col_w=62, first_w=110),
            RP("(a)&nbsp;&nbsp;Is there convincing evidence at $\\alpha$ = 0.05 of an association between screen time "
               "before bed and sleep for teenagers in the city? Use the four steps.", part),
            RP("(b)&nbsp;&nbsp;Which cells contribute the most to $\\chi^2$? Describe the association.", part),
            RP("(c)&nbsp;&nbsp;A newspaper says, \u201cScreens before bed cause teenagers to sleep less.\u201d Is this "
               "justified by the study? Explain.", part)]),
        ("6.5", "A random sample of 250 adults in a town were asked whether they own a dog and whether they exercise "
                "every day. Here is the computer output, with two numbers covered:", [], [
            chi_output(["Owns a dog", "No dog"], ["Exercise", "No exercise"], [[60, 40], [65, 85]],
                       [[50, 50], [75, 75]], [[2.0, 2.0], [1.3333, 1.3333]],
                       "Chi-Sq = 6.667, DF = 1, P-Value = ?", missing=((1, 0),)),
            RP("(a)&nbsp;&nbsp;Find the two covered numbers in the \u201cNo dog, Exercise\u201d cell, and the "
               "P-value.", part),
            RP("(b)&nbsp;&nbsp;What do these data show at $\\alpha$ = 0.01? Answer in context.", part),
            RP("(c)&nbsp;&nbsp;Could a two-proportion z-test be used here? What would its $z$ statistic be?", part)])])
    return s
