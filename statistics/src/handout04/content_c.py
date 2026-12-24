"""Mixed practice, summary and answers for Statistics Handout 4."""
from content_b import *


def grader(items):
    """A 'what a grader looks for' list, in green, kept together."""
    green = colors.HexColor("#2F7D4F")
    st = ParagraphStyle("gr", parent=body, leftIndent=36, firstLineIndent=-10, spaceAfter=1, fontSize=10,
                        leading=13, textColor=green)
    out = [RP("<b>What a grader looks for:</b>", ParagraphStyle("grh", parent=body, leftIndent=25, spaceAfter=1,
                                                               fontSize=10, leading=13.5, textColor=green))]
    out += [RP("\u2022&nbsp;&nbsp;" + t, st) for t in items]
    return [KeepTogether(out), Spacer(1, 4)]


# ------------------------------------------------------------------ Mixed practice
def mixed():
    d12, o12, c12 = sim("m12")
    s = [CondPageBreak(200), Marker("mx"), Paragraph("Mixed Practice", h_part),
         P("These problems mix the ideas of the whole handout and go from easier to harder. Problems M9 to M12 are "
           "written like free-response questions on an exam. Answer them in full sentences, in context.")]
    probs = [
        ("M1", "A polling company contacts an SRS of 1,500 adults in a country and finds that 870 of them exercise at "
               "least three times a week.",
         ["Identify the population and the sample.", "Describe the parameter in words and give its symbol.",
          "Find the value of the statistic and give its symbol."]),
        ("M2", "A magazine for video game players asks readers on its website, \u201cDo video games help you learn?\u201d "
               "Of the 4,200 readers who vote, 92% say yes.",
         ["Name two problems with this sample.",
          "Is 92% likely to be too high or too low as an estimate for all adults? Explain."]),
        ("M3", "An apple farm has 50 rows of 50 trees on a hillside. Rows 1 to 25 are near the top of the hill and "
               "get more sun; rows 26 to 50 are lower and get less sun. The farmer wants to estimate the mean number "
               "of apples per tree from a sample of 100 trees.",
         ["Describe a stratified random sample and explain why it is a good choice here.",
          "Describe a cluster sample that uses the rows as clusters.",
          "Which of the two samples is likely to give the more precise estimate? Explain."]),
        ("M4", "A teacher has 45 students, labeled 01 to 45. Use line 115 of Table [[t_rdt]] to choose 3 students for "
               "a short interview. Show the digit pairs you skip."),
        ("M5", "A researcher calls an SRS of 100 people from a list of registered voters, but 40 of them do not "
               "answer. Next time she plans to call an SRS of 400 people from the same list.",
         ["Name the kind of bias in the first survey.",
          "Will the larger sample reduce this bias? Explain.",
          "What will the larger sample reduce?"]),
        ("M6", "A study of 3,000 adults finds that people who take a vitamin pill every day have fewer sick days, on "
               "average, than people who do not.",
         ["Is this an observational study or an experiment?",
          "Name a confounding variable and explain both of its links.",
          "Briefly describe an experiment that could show whether the vitamin causes fewer sick days."]),
        ("M7", "A school counselor plans a study of sleep and grades. She plans to (i) give students a survey without "
               "telling them it is for a study, and (ii) save each student's answers with the student's name in a "
               "folder that every teacher can open. Name the ethical rule that each part breaks, and say how to fix "
               "it."),
        ("M8", "45 volunteers are randomly assigned to drink a cola with 0 mg, 50 mg or 100 mg of caffeine (the drinks "
               "taste the same). Thirty minutes later, each person's reaction time is measured by a computer test "
               "that a lab assistant runs.",
         ["Identify the experimental units, the factor, its levels and the response variable.",
          "Explain how to make the experiment double-blind.",
          "Why is the 0 mg group important?"]),
        ("M9", "A school wants to know whether a new vocabulary study app works better than the usual way of "
               "studying (word lists). Fifty students volunteer. After four weeks, every student takes the same "
               "vocabulary test.",
         ["Identify the treatments, the experimental units and the response variable.",
          "Describe how to assign the treatments in a completely randomized design with equal group sizes.",
          "Explain the purpose of random assignment in this study.",
          "The app group scores much higher, and the difference is statistically significant. What can the school "
          "conclude, and about whom?"]),
        ("M10", "A running coach wants to compare two 8-week training programs, X and Y, by the change in each "
                "runner's 5 km time. There are 60 runners: 20 beginners and 40 experienced runners.",
         ["Explain why the coach should block by experience.",
          "Draw an outline of a randomized block design.",
          "A friend suggests a completely randomized design instead. Explain one disadvantage of that design here."]),
        ("M11", "A company wants to compare how much the soles of two kinds of running shoes, A and B, wear down. It "
                "has 30 runners. Each runner will wear one kind for a week and the other kind for the next week, and "
                "the wear is measured with a gauge.",
         ["Describe a matched pairs design, including the random part.",
          "Why should the order be random instead of A first for everyone?",
          "Explain why this design is better than giving shoe A to 15 runners and shoe B to the other 15."]),
        ("M12", "An office has 24 volunteer workers with back pain. Twelve are randomly assigned to use a standing desk "
                "and twelve to keep a regular desk. After a month, 9 of the 12 with standing desks say their back "
                "pain is better, compared with 3 of the 12 with regular desks. In 100 simulated random assignments "
                f"that assume the desk makes no difference, a difference of 0.5 or more happened {c12} times.",
         ["Find the observed difference in proportions.",
          "Is the result statistically significant? Explain using the simulation.",
          "What conclusion can be drawn, and to whom does it apply?"]),
    ]
    for p in probs:
        s += problem_flow(*p)
    return s


# ------------------------------------------------------------------ Summary
def summary():
    s = [PageBreak(), Marker("sm"), Paragraph("Summary of Key Ideas", h_part)]
    rows = [["Idea", "What to remember"],
            ["Population and sample", "Population: everyone we want to know about. Sample: those we collect data "
                                      "from. Census: everyone."],
            ["Parameter and statistic", "Parameter describes the population ($p$, $\\mu$, $\\sigma$); statistic "
                                        "describes the sample ($\\hat{p}$, $\\bar{x}$, $s$)."],
            ["Bad samples", "Convenience and voluntary response samples are usually biased. Explain: who is more "
                            "likely to be in the sample, and is the estimate too high or too low?"],
            ["SRS", "Every group of <i>n</i> individuals has the same chance. Table: label (same length), read, skip "
                    "(non-labels and repeats), stop."],
            ["Other random samples", "Stratified: SRS from every stratum (alike inside); more precise. Cluster: all "
                                     "of some clusters (mixed inside); cheaper. Systematic: every <i>k</i>th after a "
                                     "random start. Multistage: methods in stages."],
            ["Bias in surveys", "Undercoverage, nonresponse, response bias, wording of questions."],
            ["Bias and variability", "Bias: center is off. Variability: spread. Larger random samples reduce "
                                     "variability, not bias."],
            ["Study types", "Observational study: no treatment imposed; association only. Experiment: treatment "
                            "imposed with random assignment; can show cause and effect."],
            ["Confounding", "A variable linked to the explanatory variable that also affects the response. Give "
                            "both links."],
            ["Experiment words", "Units (subjects), factors, levels, treatments, response, control group, placebo, "
                                 "single-blind and double-blind."],
            ["Principles", "Comparison, random assignment, control, replication."],
            ["Designs", "Completely randomized; randomized block (random assignment within blocks of similar "
                        "units); matched pairs (pairs, or each unit gets both treatments in random order)."],
            ["Significance", "A difference too large to happen often by chance alone (about 5% or less in a "
                             "simulation)."],
            ["Scope of inference", "Random sampling: generalize to the population. Random assignment: cause and "
                                   "effect."],
            ["Ethics", "Review board, informed consent, confidentiality."]]
    s.append(table(rows, col_widths=[120, TEXT_W - 130], align_left_cols=(0, 1), caption_text=None))
    s.append(box(None, ["<b>Coming next (Handout 5):</b> probability: the rules of chance, simulation, two-way "
                        "tables, conditional probability and independence."], "green"))
    return s


# ------------------------------------------------------------------ Answers
def ah(t):
    return [CondPageBreak(80), Paragraph(t, h_sec)]


def answers():
    s = [PageBreak(), Marker("an"), Paragraph("Answers with Steps", h_part),
         P("Many answers here are explanations. Your words can be different, but they should say the same things. "
           f"The {kp('green phrases')} are the key ideas a grader looks for. Always answer in the context of the "
           "problem.")]
    ans_st = ParagraphStyle("ans", parent=prob, leading=14.4, spaceAfter=3.5)

    def A(num, text, *extra):
        items = answer(num, text, extra)
        items[0] = RP(f"<b>{num}</b>&nbsp;&nbsp;{text}", ans_st)
        s.extend(items)

    # ---------------- Checkpoint 1
    s.extend(ah("Checkpoint 1"))
    A("1.1", "(a) Population: all 2,000 light bulbs made today. Sample: the 20 bulbs tested. (b) Population: all 240 "
             "ninth graders at the school. Sample: the 30 students asked. (c) Population: all (about 6,000) fish of "
             "that kind in the lake. Sample: the 45 fish caught.")
    A("1.2", "(a) <b>Parameter</b>, $\\mu$ = 41.2 years (it describes all 85 members). (b) <b>Statistic</b>, "
             "$\\hat{p}$ = 0.52. (c) <b>Statistic</b>, $s$ = 18 g.")
    A("1.3", f"Testing a firework {kp('destroys it')}. A census would set off every firework, leaving none to sell. A "
             "sample gives the information and keeps the rest.")
    A("1.4", f"A {kp('voluntary response sample')}. Readers choose whether to vote, and "
             f"{kp('people with strong opinions are more likely to vote')}. Also only readers of this website could "
             "vote, and many of them may not be students. The result may be far from the opinion of all students.")
    A("1.5", f"(a) A {kp('convenience sample')}. People leaving the library are library users, so the sample has "
             "a much larger share of library users than the town does. The estimate will be "
             f"{kp('too high')}. (b) <b>No.</b> A larger sample with the same method has the "
             f"{kp('same bias')}; it would just give a precise wrong answer. (c) Take an SRS of adults from a list of "
             "all adults in the town (for example voter or tax records), and contact them at home.")

    # ---------------- Checkpoint 2
    s.extend(ah("Checkpoint 2"))
    A("2.1", f"(a) <b>Yes</b>, this is an SRS: every group of 5 names is equally likely. (b) <b>No</b>: the teacher "
             "chooses, not chance; it is a convenience sample. (c) <b>No</b>: only the 6 rows can be the sample, so "
             "two students in different rows can never be chosen together. (d) <b>No</b>: the choice is random, but "
             "the sample size is not fixed at 5 (it could be any number from 0 to 30), so it is not an SRS of size 5.")
    tr, ch = read(107, 1, rng_range(1, 9, 1), 3)
    A("2.2", "Read one digit at a time and skip 0: " + trace_text(tr) + f". Players <b>{', '.join(ch)}</b>.")
    tr, ch = read(110, 2, rng_range(1, 40, 2), 5)
    A("2.3", "Read two digits at a time; skip 00, 41 to 99 and repeats: " + trace_text(tr) +
             f". Members <b>{', '.join(ch)}</b>.")
    tr, ch = read(104, 3, rng_range(1, 450, 3), 4)
    A("2.4", "Labels have <b>three digits</b>, so read three at a time; skip 000, 451 to 999 and repeats: "
             + trace_text(tr) + f". Students <b>{', '.join(ch)}</b>.")
    A("2.5", f"(a) The labels {kp('do not all have the same number of digits')}. Reading two digits, the label "
             "\u201c7\u201d can never come up as written (07 is not a label), so workers 1 to 9 cannot be chosen. "
             f"(b) Then {kp('some labels are more likely than others')}: 03 can come from 03 or from 88, but 50 can only "
             "come from 50. Workers 01 to 14 get two chances, so it is not an SRS. (c) A sample must have "
             f"{kp('different individuals')}. Skip repeats and keep reading until you have 5 different workers.")

    # ---------------- Checkpoint 3
    s.extend(ah("Checkpoint 3"))
    A("3.1", "(a) Systematic random sample. (b) Cluster sample. (c) Stratified random sample (the colleges are the "
             "strata). (d) Multistage sample.")
    A("3.2", "(a) $k = \\dfrac{600}{30} = 20$. (b) Customers 7, 27, 47, 67, 87, \u2026; the last is "
             "$7 + 29 \\times 20 = 587$.")
    A("3.3", "(a) Label the buildings 1 to 40. Use technology to choose <b>10 different buildings</b> at random, and "
             "ask <b>every household</b> in those buildings (10 \u00d7 12 = 120 households). (b) The manager only goes "
             f"to 10 buildings instead of up to 40, so it {kp('saves time and effort')}.")
    A("3.4", f"(a) Stratify by {kp('whether the student drives to school')}. Drivers will pay the fee, so they are "
             "likely to oppose it more than non-drivers. Opinions are "
             f"{kp('similar within each stratum and different between the strata')}, so the estimate is "
             f"{kp('more precise')} and both groups are sure to be in the sample. (b) Birthday month is not related "
             "to opinions about parking, so the strata would be mixed just like the whole population; it would give "
             "no gain over an SRS.")
    A("3.5", "(a) <b>Yes</b>: each boy has chance $\\dfrac{6}{60} = 0.1$ and each girl has chance "
             "$\\dfrac{4}{40} = 0.1$. (b) <b>No.</b> A group of 10 boys (or of 7 boys and 3 girls) can never be "
             f"chosen, so {kp('not every group of 10 students has the same chance')}. Equal chances for each "
             "individual are not enough for an SRS.")

    # ---------------- Checkpoint 4
    s.extend(ah("Checkpoint 4"))
    A("4.1", "(a) Undercoverage. (b) Response bias. (c) Nonresponse. (d) Wording of the question.")
    A("4.2", f"(a) The word \u201ccruel\u201d {kp('leads people')} to say no. The percent who support testing is "
             f"likely {kp('too low')}. (b) \u201cDo you support or oppose testing makeup on animals?\u201d")
    A("4.3", f"(a) The variability {kp('decreases')}: values of $\\hat{{p}}$ from samples of 2,000 will be closer "
             f"together and closer to the center. (b) <b>No.</b> {kp('A larger sample does not reduce bias')}. The "
             "same students are still missing from the list, so the estimate is still pushed in the same direction.")
    A("4.4", f"(a) The estimates became {kp('less variable')} (larger samples). The {kp('bias')} stayed: they are still "
             "centered near 0.56. (b) Students who live on campus are more likely to be there at night, so they are "
             f"asked too often. (c) The SRS {kp('removed the bias')}: the center is now near 0.35. The variability is "
             "about the same (still 80 students).")
    A("4.5", "(a) $\\dfrac{54}{300} = 0.18$, so <b>18%</b>. (b) "
             f"{kp('Nonresponse')}. Students who are very stressed during finals may be too busy to answer, or "
             "students with strong feelings about stress may be more likely to answer. Either way, the 54 students who "
             f"answered {kp('may differ from the 246 who did not')}, so the results may not describe all students. "
             "(c) For example, send the survey at a calmer time, keep it short, send reminders, or follow up "
             "personally with students who did not answer.")

    # ---------------- Checkpoint 5
    s.extend(ah("Checkpoint 5"))
    A("5.1", "(a) <b>Observational study</b> (retrospective): the patients chose their own diets; nothing was "
             "imposed. (b) <b>Experiment</b>: the farmer imposed the seed type and assigned it at random. (c) "
             "<b>Experiment</b>: the website imposed the page version on each visitor at random.")
    A("5.2", "(a) Observational study: people chose whether to own a dog. (b) For example, "
             f"{kp('exercise')}: dog owners walk their dogs, so {kp('dog owners tend to exercise more')}, and "
             f"{kp('exercise lowers blood pressure')}. (Age or income are also possible, with both links explained.) "
             f"(c) <b>No.</b> It is an observational study, so it {kp('cannot show cause and effect')}; the lower blood "
             "pressure may be due to a confounding variable such as exercise.")
    A("5.3", f"Students who {kp('sleep more may have time to eat breakfast')} (they are less rushed in the morning), "
             f"and students who {kp('sleep more may also do better in school')} because they are more rested. So the "
             "higher GPA might be due to sleep, not to breakfast.")
    A("5.4", "(a) It is not ethical to make children live near a highway (assign a harmful treatment) to see whether "
             "they get asthma. (b) Compare the asthma rates of children who already live near busy highways with "
             "children who live far from them. Weakness: it is observational, so there may be "
             f"{kp('confounding')}; for example, families near highways may have lower incomes or older houses, which "
             "may also affect asthma. It cannot prove cause and effect.")
    A("5.5", f"(a) {kp('Parents who need glasses')} are more likely to leave a night light on, and their "
             f"{kp('children are more likely to need glasses because of genes')} passed on by the parents. So the "
             "night light and the parents' eyesight are confounded. (b) Randomly assign many babies to sleep with a "
             "night light or without one, and compare how many need glasses years later. Random assignment would "
             "balance the parents' eyesight between the groups. It would take many years and it asks families to "
             "accept a possible harm, so many people would think it should not be done without strong safety "
             "reasons.")

    # ---------------- Checkpoint 6
    s.extend(ah("Checkpoint 6"))
    A("6.1", "Units: the 50 students (subjects). Factor: music during the test, with 2 levels (music, no music). "
             "Treatments: taking the test with music; taking the test without music. Response: the test score.")
    A("6.2", "(a) Temperature (3 levels) and time (2 levels). (b) 3 \u00d7 2 = <b>6 treatments</b>: 175\u00b0C for 25 "
             "min, 175\u00b0C for 30 min, 190\u00b0C for 25 min, 190\u00b0C for 30 min, 205\u00b0C for 25 min, "
             "205\u00b0C for 30 min. (c) The moistness rating (1 to 10) given by the taster.")
    A("6.3", f"Subjects may feel their muscles heal faster just because they {kp('believe they are being treated')} "
             f"(the {kp('placebo effect')}). A placebo cream lets the researchers see whether the real cream does "
             "better than the belief alone.")
    A("6.4", "(a) <b>No</b>: subjects know whether they are walking every day. (b) The "
             f"{kp('person who measures blood pressure')} can be blinded (not told which group each subject is in). "
             "Then that person cannot, even by accident, record the measurements differently for the two groups.")
    A("6.5", "(a) Type of ad (3 levels: funny, serious, musical), length (2 levels: 15 s, 30 s), time of day (2 "
             "levels: morning, evening). (b) 3 \u00d7 2 \u00d7 2 = <b>12 treatments</b>. (c) "
             "$\\dfrac{240}{12} = 20$ volunteers per treatment.")

    # ---------------- Checkpoint 7
    s.extend(ah("Checkpoint 7"))
    A("7.1", "(a) Control. (b) Replication. (c) Random assignment. (d) Comparison.")
    A("7.2", f"(a) The {kp('students chose')} their own method; chance did not decide. (b) Students who choose a "
             "method may differ from the others, for example stronger students may choose the harder method. Then a "
             f"difference in scores could be caused by {kp('the kind of student, not the method')} (confounding).")
    tr, ch = read(119, 2, rng_range(1, 16, 2), 4)
    A("7.3", "Read two digits at a time; skip 00, 17 to 99 and repeats: " + trace_text(tr) +
             f". The first four plants are <b>{', '.join(ch)}</b>.")
    A("7.4", "(a) See Figure [[f_a74]]. (b) Write the 40 names on equal slips of paper, put them in a hat and mix "
             "well. Draw 20 slips without replacement: those people chew mint gum. The other 20 do not chew gum. "
             f"(c) It is {kp('control')}: keeping the test and the room the same removes other sources of variability, "
             "so any difference in scores is more likely due to the gum.",
      figure(F("ans_cp74"), "Answer to Problem 7.4(a).", width=TEXT_W * 0.72, key="f_a74"))
    A("7.5", f"(a) The diet is {kp('confounded with starting weight')}. Heavy and light rats may gain weight at "
             "different rates, so we cannot tell whether a difference is due to the diet or to the starting weight. "
             f"(b) Use {kp('random assignment')}: label the rats 1 to 40 and use technology to choose 20 different "
             "numbers for the new diet; the rest get the usual diet. (She could also block by weight.)")

    # ---------------- Checkpoint 8
    s.extend(ah("Checkpoint 8"))
    A("8.1", "(a) Matched pairs (each student uses both apps, in random order). (b) Randomized block (blocks are "
             "the age groups). (c) Completely randomized.")
    A("8.2", f"(a) Block by {kp('grade')}. Students in different grades know different amounts about fractions, so "
             "grade is expected to affect the response. (b) Within each grade, label the 6 classes 1 to 6, and use "
             "technology to choose 3 different numbers: those classes use method 1, the other 3 classes use method "
             "2. Do this separately for grades 4, 5 and 6, then compare the methods within each grade.")
    A("8.3", "Each typist types the same kind of passage on both keyboards. For each typist, flip a coin: heads, "
             "keyboard X first, then Y; tails, Y first, then X. Record the typing speed on each keyboard and look at "
             f"the {kp('difference X \u2212 Y for each typist')}. The order should be random because typists may get "
             f"{kp('faster with practice')} (or slower when tired) on the second test; random order balances this "
             "out so it does not favor one keyboard.")
    A("8.4", f"(a) Sunlight is {kp('likely to affect corn yield')}. Blocking by sunlight lets us compare the kinds of "
             "corn among plots with the same amount of sun, which reduces variability. (b) See Figure [[f_a84]]: in "
             "each block, randomly assign one third of the plots to each kind of corn.",
      figure(F("ans_cp84"), "Answer to Problem 8.4(b).", width=TEXT_W * 0.8, key="f_a84"))
    A("8.5", "(a) For each pair of twins, flip a coin to decide which twin uses the new program; the other twin uses "
             "the usual program. At the end, compare the reading scores within each pair (new \u2212 usual). (b) "
             f"Twins are {kp('very similar')} in home life, schooling and often ability. Comparing within pairs "
             f"{kp('removes much of the variability between children')}, so a real effect of the program is easier "
             "to see.")

    # ---------------- Checkpoint 9
    s.extend(ah("Checkpoint 9"))
    A("9.1", f"The difference in average scores was {kp('so large that it would rarely happen by chance alone')}, "
             "if the two methods were really equally good. So there is convincing evidence that the new method "
             "really works better.")
    A("9.2", f"(a) <b>Yes.</b> The subjects were {kp('randomly assigned')}, and the difference is statistically "
             "significant, so the app caused the drop in stress for these subjects. (b) <b>No.</b> The subjects "
             f"were {kp('volunteers, not a random sample')} of all adults. The result applies to adults like these "
             "volunteers (people who answer an ad on that website).")
    A("9.3", f"(a) <b>Yes.</b> It was a {kp('random sample')} of the city's adults. (b) <b>No.</b> No treatment was "
             f"imposed ({kp('observational study')}); healthier people may simply be more likely to ride bikes. (c) "
             f"{kp('Confidentiality')}: individual data must be kept private.")

    d92, o92, c92 = sim("cp92")
    A("9.4", "(a) $\\dfrac{11}{15} - \\dfrac{4}{15} = \\dfrac{7}{15} \\approx 0.47$. (b) " + f"<b>{c92}</b> of the "
             "100 trials (one dot at 0.47 or more). (c) <b>Yes.</b> A difference this large happens only about "
             f"{c92}% of the time {kp('by chance alone')}, so the result is {kp('statistically significant')}. There is "
             "convincing evidence that the new way helps more students pass, for students like these.")
    d93, o93, c93 = sim("cp93")
    A("9.5", "(a) $\\dfrac{9}{15} - \\dfrac{7}{15} = \\dfrac{2}{15} \\approx 0.13$. A difference of 0.13 or more "
             f"happened in <b>{c93}</b> of the 100 trials, about {c93}% of the time. (b) <b>No.</b> A difference this "
             f"size {kp('happens often by chance alone')}, so it is not statistically significant. This does "
             f"{kp('not prove')} the treatments are the same; the experiment simply does not give convincing evidence "
             "of a difference.")
    # ---------------- Mixed
    s.extend(ah("Mixed Practice"))
    A("M1", "(a) Population: all adults in the country. Sample: the 1,500 adults contacted. (b) $p$ = the proportion "
            "of <b>all</b> adults in the country who exercise at least three times a week. (c) "
            "$\\hat{p} = \\dfrac{870}{1500} = 0.58$.")
    A("M2", f"(a) It is a {kp('voluntary response sample')} (readers choose to vote), and there is "
            f"{kp('undercoverage')}: only readers of a video game magazine can vote, not all adults. (b) Probably "
            f"{kp('too high')}: video game players, and people with strong positive feelings about games, are much "
            "more likely to answer.")
    A("M3", "(a) Use two strata: the top rows (1 to 25) and the lower rows (26 to 50), each with 1,250 trees. Choose "
            "an SRS of 50 trees from each stratum. Sun probably affects the number of apples, so trees are "
            f"{kp('alike within a stratum and different between strata')}; the estimate will be more precise. (b) "
            "Label the rows 1 to 50, choose 2 rows at random and count the apples on every tree in those 2 rows "
            "(2 \u00d7 50 = 100 trees). (c) The <b>stratified</b> sample. "
            "Each row lies at one height on the hill, so a row is not a mixed group; if the chosen rows happen to be "
            f"mostly sunny (or mostly shady), the estimate is far off. The cluster sample has {kp('more variability')}.")
    tr, ch = read(115, 2, rng_range(1, 45, 2), 3)
    A("M4", "Skip 00, 46 to 99 and repeats: " + trace_text(tr) + f". Students <b>{', '.join(ch)}</b>.")
    A("M5", f"(a) {kp('Nonresponse')} (40% did not answer). (b) <b>No.</b> The same kind of people will still not "
            f"answer, so {kp('a larger sample does not reduce bias')}. (c) The {kp('sampling variability')} of the "
            "estimate.")
    A("M6", "(a) Observational study. (b) For example, a healthy lifestyle: people who take vitamins every day are "
            f"{kp('more likely to exercise and eat well')}, and {kp('exercise and a good diet lead to fewer sick days')}. "
            "(c) Get volunteers and randomly assign half to take a vitamin pill and half to take a placebo pill that "
            "looks the same, for example for a year, without telling anyone who gets which (double-blind). Compare "
            "the mean number of sick days.")
    A("M7", f"(i) {kp('Informed consent')}: students must be told about the study and agree before they take part "
            "(with a parent's consent for students under 18). (ii) "
            f"{kp('Confidentiality')}: store answers with code numbers instead of names, keep the file where only the "
            "researcher can open it, and publish only group summaries. The plan should also be approved by a review "
            "board.")
    A("M8", "(a) Units: the 45 volunteers (subjects). Factor: amount of caffeine, with 3 levels (0, 50, 100 mg). "
            "Response: reaction time. (b) The drinks look and taste the same and are labeled only with codes, so "
            f"{kp('the volunteers')} do not know how much caffeine they got, and {kp('the lab assistant')} who runs "
            "the test does not know either. (c) It is the "
            f"{kp('control (placebo) group')}: it shows what reaction times are without caffeine, including any "
            "effect of just drinking a cola and expecting to be faster.")
    A("M9", "(a) Treatments: the study app; the usual word lists. Units: the 50 student volunteers. Response: the "
            "score on the vocabulary test after four weeks. (b) See Figure [[f_am9]]. "
            f"{kp('Label')} the students 1 to 50. Use {C('randInt(1, 50)')} to choose numbers, "
            f"{kp('ignoring repeats')}, until there are {kp('25 different numbers')}; those students use the app, "
            f"and the other 25 use word lists. (c) Random assignment makes the two groups {kp('roughly equal')} in "
            "things like reading ability and motivation, so a difference in scores can be "
            f"{kp('attributed to the study method')}. (d) The school can conclude that the "
            f"{kp('app causes higher scores')} (random assignment), but {kp('only for students like these volunteers')} "
            "(no random sample).",
      figure(F("ans_m9"), "Answer to Problem M9(b).", width=TEXT_W * 0.78, key="f_am9"),
      *grader(["the treatments named and units identified as the volunteers",
               "a random method that someone else could follow (labels, how numbers are made, repeats ignored, how "
               "the groups are filled)",
               "random assignment creates groups that are alike, so differences can be blamed on the treatment",
               "conclusion: cause and effect, but only for volunteers like these"]))
    A("M10", f"(a) Beginners usually {kp('improve much more')} than experienced runners in 8 weeks, so experience "
             "affects the response. Blocking lets the coach compare X and Y among similar runners, which "
             f"{kp('reduces variability')} and makes a real difference easier to see. (b) See Figure [[f_am10]]. "
             f"Within each block, {kp('randomly assign')} half of the runners to X and half to Y: "
             "10 beginners to each program, and 20 experienced runners to each program. (c) In a completely "
             "randomized design, one program could by chance get many more beginners. Then the gap between beginners and "
             "experienced runners would add variability, or could even look like a program effect.",
      figure(F("ans_m10"), "Answer to Problem M10(b).", width=TEXT_W * 0.8, key="f_am10"),
      *grader(["blocking variable linked to the response (beginners improve more)",
               "random assignment inside each block, with group sizes",
               "comparison made within blocks; blocking reduces variability"]))
    A("M11", "(a) Each runner wears both shoes. For each runner, flip a coin: heads, shoe A in week 1 and shoe B in "
             "week 2; tails, the other order. Measure the wear after each week and find the "
             f"{kp('difference A \u2212 B for each runner')}. (b) Weeks may differ (weather, distance run, a race in "
             f"one week). Random order makes sure these {kp('do not always favor the same shoe')}. (c) Runners "
             "differ a lot in weight, speed and how far they run, and these affect wear. In matched pairs "
             f"{kp('each runner is compared with themselves')}, so these differences are removed and a real "
             "difference between the shoes is easier to detect.",
      figure(F("ans_m11"), "Answer to Problem M11(a).", width=TEXT_W * 0.78, key="f_am11"),
      *grader(["both treatments on each runner, with the order decided by chance",
               "the response is the difference within each runner",
               "explanation that differences between runners are removed, reducing variability"]))
    d12, o12, c12 = sim("m12")
    A("M12", "(a) $\\dfrac{9}{12} - \\dfrac{3}{12} = \\dfrac{6}{12} = 0.50$. (b) <b>Yes.</b> In the simulation, which "
             f"assumes the desk makes no difference, a difference of 0.50 or more happened in only {c12} of 100 random assignments (about "
             f"{c12}%). This is {kp('unlikely to happen by chance alone')}, so the result is "
             f"{kp('statistically significant')}. (c) Because the workers were {kp('randomly assigned')}, the standing "
             "desks caused the greater improvement in back pain. But the workers were "
             f"{kp('volunteers, not a random sample')}, so the result applies only to workers like these.",
      *grader(["observed difference 0.50", "uses the simulation: the observed difference rarely happens by chance",
               "cause and effect because of random assignment",
               "generalize only to volunteers like these (no random sample)"]))
    return s
