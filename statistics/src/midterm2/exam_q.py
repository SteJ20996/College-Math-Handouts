"""Cover, Section I and Section II of Statistics Midterm 2."""
from common import *
from stat10 import regout_rows, twoway
import numpy as np

TIME_I, TIME_II = 40, 80
QINFO = [(1, 10, 12, "Latte timing"), (2, 11, 14, "Seedling experiment"), (3, 12, 15, "River sensor"),
         (4, 12, 15, "Commuting survey"), (5, 15, 24, "Library hours (investigative task)")]


# ------------------------------------------------------------------ cover
def front(m):
    title_st = ParagraphStyle("t", fontName="Sans-Bold", fontSize=26, leading=32, textColor=NAVY, alignment=TA_CENTER)
    pre_st = ParagraphStyle("pre", fontName="Sans", fontSize=12, leading=16, textColor=BLUE, alignment=TA_CENTER)
    sub_st = ParagraphStyle("sub", fontName="Sans", fontSize=11.5, leading=15, textColor=BLUE, alignment=TA_CENTER)
    s = [Spacer(1, 4), Paragraph("Statistics Course &nbsp;|&nbsp; Handouts 6 to 10", pre_st), Spacer(1, 6),
         Paragraph("Midterm Exam 2", title_st), Spacer(1, 4),
         Paragraph("Random Variables, Sampling Distributions and Inference", sub_st), Spacer(1, 14)]
    line = ParagraphStyle("ln", fontName="Sans", fontSize=10.5, leading=14)
    nt = Table([[Paragraph("Name: ______________________________________", line),
                 Paragraph("Date: ____________________", line)]], colWidths=[TEXT_W * 0.62, TEXT_W * 0.38])
    nt.setStyle(TableStyle([("LEFTPADDING", (0, 0), (-1, -1), 0)]))
    s += [nt, Spacer(1, 12)]
    rows = [["Section", "What it has", "Points", "Suggested time"],
            ["I. Multiple choice", "20 questions, 2 points each", "40", f"{TIME_I} minutes"]]
    for n, p, mins, t in QINFO:
        rows.append([f"II. Question {n}", t, str(p), f"{mins} minutes"])
    rows.append(["<b>Total</b>", "20 multiple-choice + 5 free-response questions", "<b>100</b>",
                 f"<b>{TIME_I + TIME_II} minutes</b>"])
    s.append(small_table(rows, [110, 220, 55, 95], left=(0, 1)))
    s.append(box("Instructions", [
        "* You have <b>2 hours</b>. A good plan: about 40 minutes for Section I and about 80 minutes for Section "
        "II. Question 5 is longer and is worth more points; leave about 24 minutes for it.",
        "* A graphing calculator is allowed. A formula sheet and tables for $z$, $t$ and $\\chi^2$ are at the end of "
        "this booklet (pages {}).".format(f"{m.get('fs', '?')} to {m.get('ct', '?')}"),
        "* <b>Section I:</b> choose the one best answer for each question.",
        "* <b>Section II:</b> write your answers on separate paper. Show your work: a correct answer with no "
        "work may not get full credit. When you use a calculator command, name it and give its inputs. In an "
        "inference question use the four steps (<b>State, Plan, Do, Conclude</b>), check the conditions with "
        "numbers, and give your conclusion in context.",
        "* Round probabilities to 4 decimal places and test statistics to 2 decimal places unless a question "
        "says otherwise. Table answers and calculator answers that differ a little are both accepted."], "key"))
    s.append(box("What this exam covers", [
        "* <b>Handout 6:</b> random variables, means and standard deviations, transforming and combining "
        "random variables, binomial and geometric distributions.",
        "* <b>Handout 7:</b> parameters and statistics, sampling distributions of $\\hat{p}$ and $\\bar{x}$, the "
        "Central Limit Theorem.",
        "* <b>Handout 8:</b> confidence intervals and significance tests for one and two proportions, errors and "
        "power.",
        "* <b>Handout 9:</b> $t$ procedures for one mean, paired data and two means.",
        "* <b>Handout 10:</b> chi-square tests and inference for the slope of a regression line."], "green"))
    s.append(P("All people, places and numbers in this exam are made up for practice. The photographs are public "
               "domain or CC0 images; see the Image Credits at the end.", small))
    return s


# ------------------------------------------------------------------ Section I
def section1():
    s = [PageBreak(), Marker("s1"), Paragraph("Section I: Multiple Choice", h_part),
         P(f"20 questions, 2 points each (40 points). Suggested time: {TIME_I} minutes. Choose the one best answer.")]
    dist = small_table([["$x$", "0", "1", "2", "3", "4"],
                        ["$P(X = x)$", "0.35", "0.25", "0.20", "?", "0.05"]], [70, 50, 50, 50, 50, 50],
                       header=False)
    s += mc(1, "Let $X$ = the number of library books that a randomly chosen student at a high school has checked "
               "out right now. The table gives the probability distribution of $X$. What is $P(X \\geq 2)$?",
            ["0.15", "0.25", "0.40", "0.60", "0.75"], cols=5, before=[dist])
    s += mc(2, "A county health office chooses a random sample of 250 households and finds that 18% of them have a "
               "working carbon monoxide detector on every floor. In this setting, the number 18% is",
            ["a statistic, written $\\hat{p}$.", "a parameter, written $p$.", "a parameter, written $\\mu$.",
             "a statistic, written $\\bar{x}$.", "the proportion of all households in the county with such "
             "detectors."])
    s += mc(3, "A researcher will make a 95% confidence interval for the mean number of hours that adults in a "
               "town sleep on weeknights, using a random sample of 40 adults. Why should the interval use a critical "
               "value $t^*$ instead of $z^*$?",
            ["Because the sample size is less than 100.", "Because the population of sleep times is not normal.",
             "Because $t^*$ is always smaller than $z^*$, so the interval is narrower.",
             "Because sleep time is a categorical variable.",
             "Because the population standard deviation $\\sigma$ is unknown, so the sample standard deviation "
             "$s$ is used in its place."])
    s += mc(4, "A school asks a random sample of students in grades 9, 10 and 11 which of four lunch options they "
               "like best. A chi-square test is used to see whether lunch choice is associated with grade level. "
               "How many degrees of freedom does the test have?",
            ["2", "3", "6", "11", "12"], cols=5)
    cat = photo_fig("ph_cat", "Photo: Stefan van der Walt, CC0.", 150)
    s += mc(5, "In a random sample of 600 households in a county, 180 have at least one cat. A 90% confidence "
               "interval for the proportion of all households in the county with at least one cat is "
               "(0.269, 0.331). Which statement is a correct interpretation of this interval?",
            ["There is a 0.90 probability that the true proportion is between 0.269 and 0.331.",
             "90% of all random samples of 600 households will have a sample proportion between 0.269 and 0.331.",
             "We are 90% confident that between 26.9% and 33.1% of the 600 sampled households have a cat.",
             "We are 90% confident that the interval from 0.269 to 0.331 captures the true proportion of all "
             "households in the county that have at least one cat.",
             "The true proportion is 0.30, and 90% of samples give a value within 0.031 of it."], photo=(cat, 150))
    s += mc(6, "The weights of bags of dried mango slices filled by a machine have mean 250 grams and standard "
               "deviation 12 grams. An inspector takes a random sample of 36 bags and finds their mean weight "
               "$\\bar{x}$. What is the standard deviation of the sampling distribution of $\\bar{x}$?",
            ["0.33 grams", "2 grams", "6 grams", "12 grams", "72 grams"], cols=5)
    s += mc(7, "In which situation does the random variable $X$ have a binomial distribution?",
            ["Draw 5 cards without replacement from a pile of 10 cards, 4 of them red; $X$ = the number of red "
             "cards drawn.",
             "Roll a fair die until a 6 appears; $X$ = the number of rolls.",
             "Measure the heights of 20 randomly chosen students; $X$ = their mean height.",
             "Count customers who enter a store between 9 and 10 a.m.; $X$ = the number of customers.",
             "Plant 40 seeds of a variety that sprouts with probability 0.85, each seed independently; $X$ = the "
             "number of seeds that sprout."])
    s += mc(8, "Which study should be analyzed with a <b>paired</b> $t$ procedure?",
            ["Each of 18 volunteers tastes two brands of plain yogurt, in random order, and rates both on a "
             "10-point scale.",
             "The mean commute times of 40 randomly chosen nurses and 40 randomly chosen teachers are compared.",
             "Thirty plants are randomly assigned to fertilizer A and thirty other plants to fertilizer B.",
             "The proportions of left-handed people in two schools are compared.",
             "The mean length of 50 randomly chosen bolts is compared with the target length of 8 cm."])
    s += mc(9, "A water company will start an expensive pipe-replacement program only if it finds convincing "
               "evidence that more than 5% of all its service lines leak. It tests $H_0$: $p$ = 0.05 against "
               "$H_a$: $p$ > 0.05 using a random sample of service lines. What would be a consequence of a "
               "<b>Type I</b> error?",
            ["The company starts the program, but really only 5% of its service lines leak.",
             "The company does not start the program, but really more than 5% of its service lines leak.",
             "The company does not start the program, and really only 5% of its service lines leak.",
             "The company starts the program, and really more than 5% of its service lines leak.",
             "The company inspects every service line instead of a sample."])
    s += mc(10, "A consumer group randomly assigns 30 phones of the same model to a new battery and 30 to the "
                "standard battery, and records battery life in hours. A 95% confidence interval for "
                "$\\mu_{\\mathrm{new}} - \\mu_{\\mathrm{std}}$ is (\u22120.8, 3.4) hours. Which conclusion is best?",
            ["The new battery lasts 1.3 hours longer on average.",
             "Because 0 is in the interval, the data prove that the two batteries have the same mean life.",
             "Because 0 is in the interval, there is not convincing evidence (two-sided, $\\alpha$ = 0.05) that "
             "the mean battery lives differ.",
             "Because most of the interval is above 0, there is convincing evidence that the new battery lasts "
             "longer on average.",
             "95% of new batteries last between 0.8 hours less and 3.4 hours more than standard batteries."])
    hub = photo_fig("ph_hubble", "Part of the Hubble eXtreme Deep Field. Image: NASA, public domain.", 150)
    s += mc(11, "An astronomy class divides a deep-sky photograph into four regions of equal area and counts the "
                "galaxies it can see in each region: 52, 41, 60 and 47. To test whether the galaxies are spread "
                "evenly over the four regions, the class uses a chi-square test for goodness of fit. What are the "
                "test statistic and the degrees of freedom?",
            ["$\\chi^2$ = 3.88, df = 4", "$\\chi^2$ = 3.88, df = 3", "$\\chi^2$ = 0.97, df = 3",
             "$\\chi^2$ = 194, df = 3", "$\\chi^2$ = 3.88, df = 199"], photo=(hub, 150))
    s += mc(12, "The times that visitors spend in a museum gift shop are strongly skewed to the right, with mean 9 "
                "minutes and standard deviation 6 minutes. A random sample of 50 visitors is chosen. Which "
                "statement about the sample mean time $\\bar{x}$ is true?",
            ["The sampling distribution of $\\bar{x}$ is strongly skewed to the right, with standard deviation 6 "
             "minutes.",
             "The 50 times in the sample will be approximately normally distributed.",
             "The sampling distribution of $\\bar{x}$ is approximately normal, with standard deviation 6 minutes.",
             "The sampling distribution of $\\bar{x}$ is approximately normal, with mean 9 minutes and standard "
             "deviation about 0.85 minutes.",
             "The Central Limit Theorem does not apply, because the population is skewed."])
    s += mc(13, "The daily high temperature in a city in May has mean 20 \u00b0C and standard deviation "
                "4 \u00b0C. In degrees Fahrenheit the temperature is $F = 1.8C + 32$. What are the mean and "
                "standard deviation of the daily high temperature in degrees Fahrenheit?",
            ["mean 36 \u00b0F, SD 7.2 \u00b0F", "mean 68 \u00b0F, SD 7.2 \u00b0F",
             "mean 68 \u00b0F, SD 4 \u00b0F", "mean 68 \u00b0F, SD 39.2 \u00b0F",
             "mean 20 \u00b0F, SD 7.2 \u00b0F"], cols=3)
    s += mc(14, "A polling group wants to estimate the proportion of adults in a state who have used a public "
                "charging station for an electric car. It wants a margin of error of at most 0.03 at 95% "
                "confidence. A small pilot study suggests that the proportion is about 0.20. What is the smallest "
                "sample size that meets this goal?",
            ["482", "682", "683", "1,068", "1,844"], cols=5)
    s += mc(15, "A student will make a 98% confidence interval for a population mean from a random sample of 20 "
                "values. Which critical value should be used?",
            ["2.093", "2.326", "2.528", "2.539", "2.861"], cols=5)
    out = output_box([("Constant", "21.37", "6.104", "3.50", "0.002"), ("Age", "3.862", "0.4215", "9.16", "0.000")],
                     "8.140", "78.5%", "77.6%",
                     "Regression output: response = yield (kg), explanatory = age (years); 25 trees.")
    s += mc(16, "An orchard owner chooses a random sample of 25 apple trees and records each tree\u2019s age (years) "
                "and its yield of apples this season (kg). Part of the regression output is shown. What does the "
                "value 0.4215 tell us?",
            ["The slope of the population regression line is between 3.862 \u2212 0.4215 and 3.862 + 0.4215.",
             "The actual yields typically differ from the yields predicted by the line by about 0.4215 kg.",
             "Each extra year of age increases a tree\u2019s yield by 0.4215 kg on average.",
             "About 42% of the variation in yield is explained by the line.",
             "In many random samples of 25 trees, the slope of the sample line would typically differ from the "
             "slope of the population line by about 0.4215 kg per year."], before=[out])
    s += mc(17, "Suppose that 30% of all customers of a large grocery chain use self-checkout. A random sample of "
                "200 customers is chosen. What is the approximate probability that more than 35% of the customers "
                "in the sample use self-checkout?",
            ["0.0618", "0.1230", "0.3500", "0.4382", "0.9382"], cols=5)
    rk = photo_fig("ph_rocket", "Falcon 9 launch, 2015. Photo: SpaceX, public domain.", 150)
    s += mc(18, "An engineering club tests a new parachute release on a model rocket. Each launch succeeds with "
                "probability 0.35, independently of the other launches. The club keeps launching until the first "
                "success. What is the probability that the first success happens on or before the 4th launch?",
            ["0.0961", "0.1785", "0.7254", "0.8215", "0.3500"], cols=5, photo=(rk, 150))
    s += mc(19, "A town tests $H_0$: $p$ = 0.50 against $H_a$: $p$ > 0.50, where $p$ is the proportion of all its "
                "residents who support a new park. In fact, $p$ = 0.56. Which plan gives the test the "
                "<b>greatest power</b>?",
            ["A random sample of 150 residents and $\\alpha$ = 0.01",
             "A random sample of 150 residents and $\\alpha$ = 0.10",
             "A random sample of 600 residents and $\\alpha$ = 0.01",
             "All four plans give the same power, because the true value of $p$ is the same.",
             "A random sample of 600 residents and $\\alpha$ = 0.10"])
    s += mc(20, "For a 2 \u00d7 2 table of counts from two independent random samples, a two-sided two-sample "
                "$z$-test for $p_1 - p_2$ gives $z$ = \u22122.10 and P-value = 0.0357. A chi-square test for "
                "homogeneity is done on the same table. What are its results?",
            ["$\\chi^2$ = \u22124.41, P-value = 0.0357", "$\\chi^2$ = 4.41, P-value = 0.0357",
             "$\\chi^2$ = 4.41, P-value = 0.0179", "$\\chi^2$ = 2.10, P-value = 0.0357",
             "$\\chi^2$ = 4.41, P-value = 0.9643"], cols=2)
    s.append(P("<b>End of Section I.</b> Check your answers, then go on to Section II.", bodyc))
    return s


def output_box(rows, s_, r2, r2adj, cap, w=0.66):
    mono = ParagraphStyle("mo", fontName="Mono", fontSize=9, leading=12)
    lines = [f"{'Predictor':<12}{'Coef':>11}{'SE Coef':>11}{'T':>8}{'P':>8}"]
    for name, c, se, t, p in rows:
        lines.append(f"{name:<12}{c:>11}{se:>11}{t:>8}{p:>8}")
    lines.append("")
    lines.append(f"S = {s_}   R-Sq = {r2}   R-Sq(adj) = {r2adj}")
    txt = "<br/>".join(l.replace(" ", "&nbsp;").replace("-", "\u2212") for l in lines)
    t = Table([[Paragraph(txt, mono)]], colWidths=[TEXT_W * w])
    t.setStyle(TableStyle([("BOX", (0, 0), (-1, -1), 0.7, GRID), ("BACKGROUND", (0, 0), (-1, -1), GRAYROW),
                           ("LEFTPADDING", (0, 0), (-1, -1), 10), ("TOPPADDING", (0, 0), (-1, -1), 6),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 7)]))
    t.hAlign = "CENTER"
    return KeepTogether([Spacer(1, 3), t, Paragraph(rich(cap, 8.5), caption)])


# ------------------------------------------------------------------ Section II
def section2():
    s = [PageBreak(), Marker("s2"), Paragraph("Section II: Free Response", h_part),
         P(f"5 questions (60 points). Suggested time: {TIME_II} minutes. Write your answers on separate paper. Show "
           "your work and explain your reasoning; answers are judged on the correctness of your methods and on the "
           "clarity of your explanations, not only on the final numbers.")]
    # Q1
    cof = photo_fig("ph_coffee", "Photo: Rachel Michetti, CC0.", 165)
    q1 = [P("A coffee bar makes each latte in two steps, done one after the other by the same barista. The time "
            "$S$ to pull the espresso shot has mean 30 seconds and standard deviation 4 seconds. The time $M$ to "
            "steam the milk has mean 50 seconds and standard deviation 6 seconds. The times $S$ and $M$ are "
            "independent. Let $T = S + M$ be the total time to make one latte.")]
    s += [Spacer(1, 4), qhead(1, 10, 12, "Latte timing"), Spacer(1, 5), side(q1, cof, TEXT_W - 165)]
    s += [fpart("a", "Find the mean and the standard deviation of $T$. Show your work."),
          fpart("b", "Assume $T$ is approximately normal. A sign at the coffee bar says every latte is ready within "
                     "95 seconds. What is the probability that a randomly chosen latte takes longer than 95 seconds?"),
          fpart("c", "During a morning rush a barista makes 20 lattes. Assume their times are independent, and let "
                     "$X$ = the number of these lattes that take longer than 95 seconds. Name the distribution of $X$ "
                     "and give its parameter values. Then find $P(X \\geq 2)$."),
          fpart("d", "Two baristas each start a latte at the same moment and work independently. Find the probability "
                     "that their two lattes are finished <b>more than 10 seconds apart</b>.")]
    # Q2
    s += [Spacer(1, 10), KeepTogether(flat([qhead(2, 11, 14, "Seedling experiment"), Spacer(1, 5),
          P("A plant nursery wants to know whether adding a soil fungus product to the planting hole helps young tomato "
            "plants survive being moved outdoors. The nursery takes 300 tomato seedlings of the same variety and "
            "randomly assigns 150 of them to get the product (group A) and the other 150 to get no product (group N). "
            "After four weeks, 128 of the seedlings in group A and 113 of the seedlings in group N are still alive.")])),
          fpart("a", "Do the data give convincing evidence, at the $\\alpha$ = 0.05 level, that the product "
                     "increases the proportion of seedlings that survive?"),
          fpart("b", "Based on your conclusion in part (a), which type of error could you have made? Describe this "
                     "error in context, and give one possible consequence of it for the nursery."),
          fpart("c", "The nursery manager says: \u201cThe product caused more seedlings to survive, and this result "
                     "holds for every tomato seedling grown in the country.\u201d Comment on each of the two parts of "
                     "this statement.")]
    # Q3
    low, ref = D.Q3_LOW, D.Q3_REF
    rows = [["Site"] + [str(i) for i in range(1, 13)],
            ["Low-cost"] + [f"{v:.1f}" for v in low],
            ["Reference"] + [f"{v:.1f}" for v in ref]]
    tw = (TEXT_W - 66) / 12
    s += [Spacer(1, 10), KeepTogether(flat([qhead(3, 12, 15, "River sensor"), Spacer(1, 5),
          P("A city science lab wants to know whether a low-cost water-temperature sensor gives the same readings as "
            "the lab\u2019s reference thermometer. At each of 12 randomly chosen sites along a river, a technician "
            "measures the same water with both instruments at the same moment. The readings, in \u00b0C, are shown "
            "in the table. The dotplot shows the 12 differences (low-cost \u2212 reference)."),
          small_table(rows, [66] + [tw] * 12, font_size=9),
          figure(F("q3_dot"), "Differences in readings (low-cost \u2212 reference) at the 12 sites.",
                 width=TEXT_W * 0.7)])),
          fpart("a", "Explain why a paired procedure, and not a two-sample procedure, is the right choice for these "
                     "data."),
          fpart("b", "Construct and interpret a 95% confidence interval for the true mean difference in readings "
                     "(low-cost \u2212 reference)."),
          fpart("c", "The company that sells the sensor says that its readings are 0.5 \u00b0C too high on average, so "
                     "users should subtract 0.5 \u00b0C from every reading. Does your interval support this "
                     "correction? Does it give convincing evidence that the sensor and the reference thermometer "
                     "differ on average? Explain both answers.")]
    # Q4
    tw4 = twoway(D.Q4)
    obs = [[""] + D.Q4_COLS + ["Total"]]
    for name, row in zip(D.Q4_ROWS, D.Q4):
        obs.append([f"<b>{name}</b>"] + [str(v) for v in row] + [str(sum(row))])
    obs.append(["<b>Total</b>"] + [str(int(c)) for c in tw4["c"]] + [str(int(tw4["n"]))])
    comb = [["Age group", ""] + D.Q4_COLS]
    for i, name in enumerate(D.Q4_ROWS):
        e_row, c_row = [f"<b>{name}</b>", "Expected"], ["", "Component"]
        for j in range(4):
            if (i, j) == (2, 1):
                e_row.append("<b>?</b>")
                c_row.append("<b>?</b>")
            else:
                e_row.append(f"{tw4['exp'][i][j]:.2f}")
                c_row.append(f"{tw4['comp'][i][j]:.3f}")
        comb += [e_row, c_row]
    cw = [92, 70, 80, 80, 90, 56]
    s += [Spacer(1, 10), KeepTogether(flat([qhead(4, 12, 15, "Commuting survey"), Spacer(1, 5),
          P("A regional transportation office surveys a random sample of 400 workers in a large metropolitan area. "
            "Each worker is classified by age group and by main way of getting to work. The observed counts are "
            "shown below."),
          table(obs, col_widths=cw, caption_text="Observed counts.", align_left_cols=(0,), numbered=False)])),
          KeepTogether(flat([P("If there were no association, the expected counts and the chi-square components "
                          "$(O - E)^2/E$ would be as shown below, for every cell except one, marked ?."),
                        comb_table(comb)])),
          fpart("a", "Find the expected count and the chi-square component for workers aged 55 and older who use "
                     "public transit. Show how you found them."),
          fpart("b", "Do the data give convincing evidence, at the $\\alpha$ = 0.01 level, of an association between "
                     "age group and main way of getting to work among all workers in this area?"),
          fpart("c", "Which cell contributes the most to the chi-square statistic? Compare its observed and expected "
                     "counts and say what this tells you about the association.")]
    # Q5
    rows5, s5, r2, r2a = regout_rows(D.Q5_X, D.Q5_Y, "Hours")
    out5 = output_box(rows5, s5, r2, r2a, "Regression output: response $y$ = weekly visits (hundreds), "
                      "explanatory $x$ = open hours per week; 16 libraries.")
    s += [Spacer(1, 10), KeepTogether(flat([qhead(5, 15, 24, "Library hours (investigative task)"), Spacer(1, 5),
          P("A state library agency wants to know whether public libraries that are open more hours each week also "
            "get more visits. It chooses a random sample of 16 of the state\u2019s more than 300 public libraries. "
            "For each library it records $x$ = the number of hours the library is open per week and $y$ = the "
            "average number of visits per week, in hundreds. A scatterplot with the least-squares line, a residual "
            "plot and the regression output are shown. A dotplot of the residuals (not shown) is roughly symmetric "
            "with no outliers."),
          figure(F("q5_plots"), "Library data: scatterplot with the least-squares line, and the residual plot.",
                 width=TEXT_W * 0.98)])),
          out5,
          fpart("a", "Write the equation of the least-squares line, defining any symbols you use. Interpret the slope "
                     "in context."),
          fpart("b", "The agency will test $H_0$: $\\beta$ = 0 against $H_a$: $\\beta$ > 0. Use the description of "
                     "the study and the graphs to check whether the conditions for inference about the slope are "
                     "met."),
          fpart("c", "Use the output to give the test statistic and the P-value for this <b>one-sided</b> test. What "
                     "do you conclude at the $\\alpha$ = 0.05 level?"),
          KeepTogether(flat([fpart("d", "Because the sample is small, an analyst also checks the result with a simulation. "
                     "She keeps the 16 values of $x$, shuffles the 16 values of $y$ at random among them, fits a "
                     "least-squares line to the shuffled data and records its slope. She repeats this 200 times. The "
                     "dotplot shows the 200 simulated slopes (each dot is one slope, rounded to the nearest 0.01)."),
                        figure(F("q5_sim"), "Slopes from 200 shuffles of the library data.", width=TEXT_W * 0.8)])),
          RP("(i)&nbsp;&nbsp;Explain why the shuffled data show what slopes look like when $H_0$ is true.",
             ParagraphStyle("sub1", parent=part, leftIndent=70)),
          RP("(ii)&nbsp;&nbsp;Use the dotplot to estimate the P-value for the observed slope of 0.234.",
             ParagraphStyle("sub2", parent=part, leftIndent=70)),
          RP("(iii)&nbsp;&nbsp;Compare this estimate with your P-value from part (c). Do the two methods lead to the "
             "same conclusion?", ParagraphStyle("sub3", parent=part, leftIndent=70)),
          fpart("e", "Construct a 95% confidence interval for the slope $\\beta$ of the population regression line. "
                     "What does the interval tell the agency about libraries that are open one more hour per week? "
                     "Can the agency conclude that opening longer <b>causes</b> more visits? Explain."),
          Spacer(1, 6), P("<b>End of the exam.</b> If you have time left, check your work.", bodyc)]
    return s


def comb_table(rows):
    kt = table(rows, col_widths=[92, 70, 70, 80, 80, 90], caption_text="Expected counts and chi-square components.",
               align_left_cols=(0, 1), numbered=False, zebra=False)
    for f in kt._content:
        if isinstance(f, Table):
            cmds = [("SPAN", (0, r), (0, r + 1)) for r in (1, 3, 5)]
            cmds += [("BACKGROUND", (0, r), (-1, r + 1), GRAYROW) for r in (3,)]
            cmds += [("LINEABOVE", (0, r), (-1, r), 1.0, NAVY) for r in (3, 5)]
            f.setStyle(TableStyle(cmds))
    return kt
