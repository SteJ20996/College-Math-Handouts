"""Parts 5-9 of Statistics Handout 4."""
from content_a import *
from data4 import sim, SIMS


# ------------------------------------------------------------------ Part 5
def part5():
    s = part_head("p5", "Part 5. Observational Studies, Experiments and Confounding")
    s += [sec("5.1 Two kinds of studies"),
          *bullets(["An <b>observational study</b> observes individuals and measures variables of interest, but does "
                    "<b>not</b> try to change or influence the responses. A sample survey is one kind of "
                    "observational study.",
                    "An <b>experiment</b> deliberately <b>imposes a treatment</b> on individuals (the researcher "
                    "decides who gets what) and then measures their responses."]),
          P("Ask one question: <b>did the researcher decide which treatment each individual gets?</b> If yes, it is "
            "an experiment. If the individuals were only observed (they chose for themselves, or the groups already "
            "existed), it is an observational study."),
          P("Observational studies can look back in time (<b>retrospective</b>, using records of the past) or follow "
            "individuals forward in time (<b>prospective</b>). Either way, nobody assigns the treatments."),
          sec("5.2 Confounding"),
          side([P("Suppose an observational study finds that people who drink more coffee have more heart problems. "
                  "Does coffee cause heart problems? Maybe not. Coffee drinkers may also smoke more, and smoking "
                  "affects the heart. We cannot tell whether the difference comes from coffee or from smoking."),
                box("Confounding", [
                    "Two variables are <b>confounded</b> when their effects on the response cannot be separated. A "
                    "<b>confounding variable</b> is related to the explanatory variable <b>and</b> affects the "
                    "response."], "key")],
               [figure(F("confound_generic"), "A confounding variable is linked to both the explanatory and the "
                       "response variable.", width=TEXT_W * 0.44, key="f_confgen")], TEXT_W * 0.55),
          box("How to explain confounding", [
              "Name the variable, then give <b>both links</b>: (1) how it is related to the explanatory variable, and "
              "(2) how it affects the response. Write both in the context of the study."], "green"),
          sec("5.3 Why experiments can show cause and effect"),
          P("In an observational study, the groups being compared may differ in many ways besides the explanatory "
            "variable, so confounding is always possible. In a well-designed experiment, the researcher uses "
            "<b>random assignment</b> to put individuals into treatment groups. Chance makes the groups roughly "
            "alike in every other way, so a large difference in the response can be blamed on the treatments."),
          ]
    s += example("5.1", "Observational study or experiment?", [
        "For each study, say whether it is an observational study or an experiment, and whether it can show cause "
        "and effect. (a) A researcher asks 400 randomly chosen adults how many hours they sleep and how many colds "
        "they had last year. (b) 60 volunteers are randomly assigned to take vitamin C or a fake pill every day for "
        "three months, and the number of colds is recorded. (c) A school compares the test scores of students who "
        "chose to join a tutoring program with those of students who did not."], [
        labeled("(a)", f"{kp('Observational study')}: the adults chose their own sleep habits; nothing was imposed. "
                "It cannot show that more sleep causes fewer colds."),
        labeled("(b)", f"{kp('Experiment')}: the researcher {kp('imposed')} the treatment (vitamin C or fake pill) by "
                f"random assignment, so it {kp('can show cause and effect')} for subjects like these volunteers."),
        labeled("(c)", f"{kp('Observational study')}: students chose for themselves whether to join. Students who "
                "choose tutoring may be more motivated, so the study cannot show that tutoring causes higher "
                "scores.")])
    s += [box("The key fact", [
              "Only a well-designed experiment can show <b>cause and effect</b>. An observational study can show an "
              "association, but not that one variable causes the other.",
              "Observational studies are still useful. Sometimes an experiment is impossible or would be wrong, for "
              "example making people smoke to see whether smoking causes disease."], "note")]
    s += example("5.2", "Explaining a confounding variable", [
        "An observational study finds that students who take music lessons have higher school grades, on average, "
        "than students who do not. Name a possible confounding variable and explain how it could account for the "
        "association."], [
        side([labeled("Variable:", f"{kp('family income')}."),
              labeled("Link 1:", "Families with higher income are more able to pay for music lessons, so "
                      f"{kp('students who take lessons tend to come from higher-income families')}."),
              labeled("Link 2:", "Higher-income families can often pay for tutors, books and a quiet place to study, "
                      f"which {kp('may lead to higher grades')}."),
              labeled("So:", "the higher grades might be caused by family income, not by the music lessons. The "
                      "effects of music lessons and family income are confounded.")],
             [figure(F("confound_music"), "Family income may be linked to both music lessons and grades.",
                     width=TEXT_W * 0.42, key="f_confmus")], TEXT_W * 0.57)])
    s += checkpoint(5, [
        ("5.1", "Observational study or experiment? Explain.",
         ["A doctor reviews the records of 2,000 patients to see whether people who eat more fish have lower blood "
          "pressure.",
          "A farmer plants a new kind of seed in 20 of her 40 fields, chosen at random, and the old kind in the other "
          "20, then compares the harvest.",
          "A website records how long visitors stay on two versions of a page; each visitor is shown one version at "
          "random."]),
        ("5.2", "A survey of 1,500 adults finds that people who own a dog have lower blood pressure, on average, than "
                "people who do not. A headline says, \u201cGet a dog to lower your blood pressure!\u201d",
         ["Is this an observational study or an experiment?",
          "Name a possible confounding variable and explain both of its links.",
          "Does the study show that owning a dog lowers blood pressure? Explain."]),
        ("5.3", "Students who eat breakfast every day have a higher average GPA than students who do not. Explain how "
                "<b>the number of hours of sleep</b> could be a confounding variable."),
        ("5.4", "Researchers want to know whether living near a busy highway causes asthma in children.",
         ["Explain why it would be wrong to do an experiment.",
          "Describe an observational study they could do instead. What is its main weakness?"]),
        ("5.5", "A study finds that children who sleep with a night light are more likely to need glasses later. A "
                "later study finds that parents who need glasses are more likely to leave a light on.",
         ["Explain how this could be confounding.",
          "Describe an experiment that could test whether night lights cause the need for glasses. Do you think it "
          "should be carried out? Explain."])])
    return s


# ------------------------------------------------------------------ Part 6
def part6():
    s = part_head("p6", "Part 6. The Language of Experiments")
    s += [sec("6.1 The words we use"),
          P("Experiments have their own vocabulary. Table [[t_vocab]] lists the words you need, with an example from "
            "one experiment: <i>A gardener tests whether a new plant food makes tomato plants grow taller.</i>")]
    s.append(table([["Word", "Meaning", "Example"],
                    ["Experimental units", "The objects that receive the treatments. When they are people, we call "
                                           "them <b>subjects</b>.", "The tomato plants"],
                    ["Explanatory variable (factor)", "A variable the researcher changes on purpose to see its "
                                                      "effect.", "Type of plant food"],
                    ["Levels", "The different values of a factor.", "New food, old food"],
                    ["Treatment", "A specific condition applied to the units. With one factor, each level is a "
                                  "treatment. With several factors, each combination of levels is a treatment.",
                     "New food; old food"],
                    ["Response variable", "The outcome that is measured.", "Height after 6 weeks"]],
                   col_widths=[118, 222, 110], align_left_cols=(0, 1, 2), caption_text="Experiment vocabulary",
                   key="t_vocab"))
    s += example("6.1", "Two factors", [
        "A gardener studies how the amount of plant food (none, 10 grams, 20 grams) and how often the plants are "
        "watered (once a day, twice a day) affect the height of bean plants after 4 weeks. She uses 60 bean plants. "
        "Identify the experimental units, the factors and their levels, the number of treatments, and the response "
        "variable. List the treatments."], [
        side([labeled("Units:", "the 60 bean plants."),
              labeled("Factors:", "amount of plant food (3 levels: none, 10 g, 20 g) and watering (2 levels: "
                      "once, twice a day)."),
              labeled("Treatments:", "each combination of one level of each factor, so 3 \u00d7 2 = "
                      "<b>6 treatments</b>, shown in the table.")],
             [table([["", "Water once a day", "Water twice a day"],
                     ["No plant food", "Treatment 1", "Treatment 2"], ["10 g plant food", "Treatment 3", "Treatment 4"],
                     ["20 g plant food", "Treatment 5", "Treatment 6"]], col_widths=[84, 76, 76], caption_text=None,
                    font_size=9)], TEXT_W - 246),
        labeled("Response:", "the height of each plant after 4 weeks. With 60 plants, each treatment can be given to "
                "60 \u00f7 6 = 10 plants.")])
    s += [sec("6.2 Control groups, placebos and blinding"),
          *bullets(["A <b>control group</b> gives a baseline for comparison. It may get no treatment, the usual "
                    "treatment, or a placebo.",
                    "A <b>placebo</b> is a fake treatment, such as a sugar pill, that looks like the real treatment.",
                    "The <b>placebo effect</b>: people often feel better just because they believe they are being "
                    "treated. A placebo group lets us measure how much of the improvement is due to this belief.",
                    "In a <b>single-blind</b> experiment, either the subjects or the people who measure the response "
                    "do not know which treatment each subject received.",
                    "In a <b>double-blind</b> experiment, <b>neither</b> the subjects <b>nor</b> the people who "
                    "interact with them and measure the response know which treatment each subject received."]),
          P("Blinding matters because knowing the treatment can change how subjects feel and act, and how a "
            "researcher judges the results.")]
    s += example("6.2", "Placebo and blinding", [
        "A company wants to test a new pill for headaches. 80 adults who often get headaches volunteer. Each "
        "subject will rate their pain (0 to 10) one hour after taking a pill during a headache.",
        "(a) Why should the control group get a placebo instead of nothing? (b) Explain how to make the experiment "
        "double-blind and why it matters here."], [
        labeled("(a)", f"Pain is a feeling, so it is easily affected by the {kp('placebo effect')}. If the control "
                "group got nothing, the pill group might report less pain just because they "
                f"{kp('expect the pill to work')}. A placebo makes both groups have the same expectations, so any "
                "difference can be blamed on the pill itself."),
        labeled("(b)", "Give the real pills and the placebo pills the same look and put them in bottles with code "
                f"numbers. {kp('Subjects')} do not know which pill they got, and the {kp('researchers who give the pills '
                'and record the pain ratings')} do not know either. Only a third person keeps the list of codes. This "
                "matters because subjects who know they got the placebo may report more pain, and a researcher who "
                "knows the treatment might treat the subjects or record their answers differently.")])
    s += checkpoint(6, [
        ("6.1", "A teacher wants to know whether playing calm music during a test improves scores. 50 students are "
                "randomly assigned to take the same test with music or without music. Identify the experimental "
                "units, the factor and its levels, the treatments and the response variable."),
        ("6.2", "A bakery tests how the baking temperature (175\u00b0C, 190\u00b0C, 205\u00b0C) and the baking time "
                "(25 minutes, 30 minutes) affect how moist a cake is, judged by a taster on a scale from 1 to 10.",
         ["Name the factors and the number of levels of each.", "How many treatments are there? List them.",
          "Name the response variable."]),
        ("6.3", "A study tests whether a new cream helps sore muscles heal faster. Explain why a placebo cream should "
                "be used for the control group."),
        ("6.4", "An experiment compares a 30-minute daily walking program with no program for lowering blood "
                "pressure.",
         ["Can the subjects be blinded? Explain.",
          "Who could still be blinded, and how does that help?"]),
        ("6.5", "An advertising company shows 240 volunteers an ad and then asks how likely they are to buy the "
                "product. It uses 3 kinds of ad (funny, serious, musical), 2 lengths (15 seconds, 30 seconds) and 2 "
                "times of day (morning, evening).",
         ["Identify the factors and their levels.", "How many treatments are there?",
          "If the treatments get equal numbers of volunteers, how many volunteers get each treatment?"])])
    return s


# ------------------------------------------------------------------ Part 7
def part7():
    s = part_head("p7", "Part 7. Principles of Design and the Completely Randomized Design")
    s += [sec("7.1 Four principles of experimental design"),
          box("Comparison, random assignment, control, replication", [
              "* <b>Comparison.</b> Use a design that compares two or more treatments (one may be a control group or "
              "a placebo).",
              "* <b>Random assignment.</b> Use chance to assign the experimental units to the treatments. This makes "
              "the groups roughly equal in every other way, so the treatments are the only systematic difference "
              "between them.",
              "* <b>Control.</b> Keep other variables that might affect the response the <b>same</b> for all groups "
              "(same soil, same test, same time of day). This reduces variability in the response.",
              "* <b>Replication.</b> Use enough experimental units in each group, so that chance differences "
              "between the groups tend to cancel out and a real effect can be seen."], "key"),
          P("Note the difference: <b>random sampling</b> chooses who is in a study (it helps us generalize to a "
            "population). <b>Random assignment</b> decides which treatment each unit gets (it helps us show cause "
            "and effect). An experiment may use volunteers, but it still uses random assignment."),
          sec("7.2 The completely randomized design"),
          P("In a <b>completely randomized design</b>, all the experimental units are assigned to the treatments "
            "completely at random. An <b>outline diagram</b> shows the plan: the units, the random assignment, the "
            "group sizes and treatments, and the response that is compared."),
          P("Ways to carry out the random assignment:"),
          *bullets(["<b>Slips of paper.</b> Write each unit's name on an equal slip, mix in a hat, and draw. The "
                    "first 20 drawn get treatment 1, the next 20 get treatment 2, and so on.",
                    f"<b>Technology.</b> Label the units 1 to <i>N</i>. Use {C('randInt(1, N)')} and ignore repeats; "
                    "the first units chosen get treatment 1, and so on until every group is full.",
                    "<b>Random digit table.</b> Give equal-length labels, read groups of digits, skip numbers that "
                    "are not labels and repeats, and fill the groups in order."]),
          box("Describing random assignment well", [
              "A full description says: (1) how the units are labeled, (2) how the random numbers are produced, "
              "(3) what to do with repeats, and (4) which units go to which treatment. Write it so that someone "
              "else could carry it out exactly."], "green")]
    s += example("7.1", "A completely randomized design", [
        "A grower wants to compare two fertilizers (A and B) on 60 tomato plants of the same kind. She also wants a "
        "group of plants with no fertilizer. The response is the total weight of tomatoes each plant produces. "
        "(a) Draw an outline of a completely randomized design. (b) Describe how to carry out the random assignment. "
        "(c) Why include plants with no fertilizer? (d) Name one variable she should control."], [
        labeled("(a)", "Three treatments, 20 plants each:"),
        figure(F("crd_tomato"), "Outline of the completely randomized design for Example 7.1.", width=TEXT_W * 0.86,
               key="f_crdtom"),
        labeled("(b)", f"{kp('Label')} the plants 1 to 60. Use {C('randInt(1, 60)')} to choose numbers, "
                f"{kp('ignoring repeats')}. The {kp('first 20 different numbers')} get fertilizer A, the next 20 "
                "get fertilizer B, and the remaining 20 get no fertilizer."),
        labeled("(c)", f"The no-fertilizer group is a {kp('control group')}. It shows how much the plants grow "
                "anyway, so we can see whether each fertilizer really helps, not only which one is better."),
        labeled("(d)", "For example, the amount of water and sunlight, the size of the pots, or the kind of soil. "
                "Keeping these the same for all groups reduces variability in the response.")])
    tr, ch = read(113, 1, rng_range(0, 9, 1), 5)
    rest = [str(d) for d in range(10) if str(d) not in ch]
    s += example("7.2", "Random assignment with the table", [
        "Ten volunteers will test two ways of learning new words. Five will use flash cards (treatment A) and five "
        "will use a phone app (treatment B). Label the volunteers 0 to 9 and use line 113 of Table [[t_rdt]] to "
        "assign the treatments."], [
        labeled("Read.", f"Line 113 is {digits(line_groups(113))}. Read one digit at a time and skip repeats: "
                + trace_text(tr) + "."),
        labeled("Assign.", f"The first five different digits are <b>{', '.join(ch)}</b>. These volunteers use flash "
                f"cards (A). The other volunteers, <b>{', '.join(sorted(rest))}</b>, use the phone app (B)."),
        labeled("Note.", "We do not need to read further: once group A is full, everyone else is in group B.")],
        max_blank=200)
    s += checkpoint(7, [
        ("7.1", "Name the principle of experimental design (comparison, random assignment, control or replication) "
                "described in each sentence.",
         ["All plants get the same amount of water every day.",
          "The researcher uses 30 plants in each group instead of 2.",
          "A computer decides which subjects get the new drug.",
          "One group gets the new drug and another group gets a placebo."]),
        ("7.2", "A teacher wants to compare two review methods. He lets the 40 students in his class choose which "
                "method they want to use, then compares their test scores.",
         ["Explain why this is not random assignment.",
          "Explain how this could lead to a misleading result."]),
        ("7.3", "A researcher has 16 plants, labeled 01 to 16. She will give 8 of them a new plant food. Use line 119 "
                "of Table [[t_rdt]] to find the first 4 plants that get the new food."),
        ("7.4", "A researcher wants to know whether chewing mint gum improves memory. 40 volunteers will take the "
                "same memory test; 20 will chew gum during the test and 20 will not.",
         ["Draw an outline of a completely randomized design.",
          "Describe how to carry out the random assignment using slips of paper.",
          "Explain why it helps to give every subject the same test in the same room."]),
        ("7.5", "A scientist has 40 rats for a diet experiment. She puts the 20 heaviest rats on the new diet and the "
                "20 lightest rats on the usual diet. After 8 weeks, she compares the weight gained.",
         ["Explain why this design is a problem. Use the word <i>confounded</i>.",
          "How should she decide which rats get the new diet?"])])
    return s


# ------------------------------------------------------------------ Part 8
def part8():
    s = part_head("p8", "Part 8. Blocking and Matched Pairs")
    s += [sec("8.1 Randomized block design"),
          P("Sometimes the units differ in a way that we <b>expect</b> to affect the response. For example, in a "
            "weight-loss experiment men and women may lose weight at different rates. If we assign the treatments "
            "completely at random, this difference adds extra variability, and it can hide the effect of the "
            "treatments."),
          box("Blocks", [
              "A <b>block</b> is a group of experimental units that are similar in some way that is expected to "
              "affect the response. In a <b>randomized block design</b>, the random assignment of units to "
              "treatments is carried out <b>separately within each block</b>.",
              "Blocking lets us compare the treatments among similar units. It <b>reduces the variability</b> that "
              "comes from the blocking variable, so it is easier to see a real difference between the treatments."],
              "key"),
          KeepTogether(P("A short rule to remember: <b>control</b> what you can, <b>block</b> on what you cannot control but can "
            "measure, and <b>randomize</b> to make the groups alike in everything else. Blocks are formed "
            "<b>before</b> the random assignment, and they are not formed by chance."))]
    s += example("8.1", "Blocking by sex", [
        "A fitness company wants to compare a new exercise program with the usual routine for weight loss. It has "
        "100 volunteers: 40 men and 60 women. (a) Explain why blocking by sex is a good idea. (b) Outline a "
        "randomized block design. (c) Describe the random assignment."], [
        labeled("(a)", f"Men and women often {kp('lose weight at different rates')}. Blocking by sex lets us compare "
                "the two programs among men and, separately, among women, so the difference between men and women "
                f"{kp('does not add to the variability')} in the comparison."),
        labeled("(b)", "Form two blocks, then use random assignment inside each block:"),
        figure(F("block_exercise"), "Outline of the randomized block design for Example 8.1.", width=TEXT_W * 0.88,
               key="f_block"),
        labeled("(c)", "Label the men 1 to 40. Use technology to choose 20 different numbers; those men use the new "
                "program and the other 20 men use the usual routine. Then label the women 1 to 60 and do the same, "
                "choosing 30 women for the new program. Compare the weight loss of the two programs "
                f"{kp('within each block')}.")])
    s += [sec("8.2 Matched pairs design"),
          P("A <b>matched pairs design</b> is a randomized block design for <b>two treatments</b> in which each "
            "block has only two units. There are two kinds."),
          *bullets(["<b>Pairs of similar units.</b> Make pairs of units that are as alike as possible (for example "
                    "twins, or two plots of land side by side). In each pair, use chance to decide which unit gets "
                    "treatment A; the other unit gets treatment B.",
                    "<b>Each unit gets both treatments.</b> Each subject is its own pair. Use chance to decide the "
                    "<b>order</b> of the treatments (or, for example, which arm or which side gets each "
                    "treatment)."]),
          P("We then look at the <b>difference</b> in response within each pair. Because the two units in a pair are "
            "so alike, the differences show the effect of the treatments clearly.")]
    digs = LINES[114][:6]
    rows = []
    for i, d in enumerate(digs, 1):
        even = int(d) % 2 == 0
        rows.append([str(i), digits(d), "even" if even else "odd", "left" if even else "right",
                     "right" if even else "left"])
    s += example("8.2", "Matched pairs: two sunscreens", [
        "A company compares two sunscreen creams, A and B. Six volunteers each use both creams: one cream on the "
        "left arm and the other on the right arm. After an hour in the sun, the redness of each arm is measured. "
        "(a) Use line 114 of Table [[t_rdt]] to decide which arm gets cream A: one digit for each person in order; "
        "an even digit means cream A goes on the left arm, an odd digit means the right arm. (b) Why is this design "
        "better than giving cream A to 3 people and cream B to the other 3?"], [
        labeled("(a)", f"The first six digits of line 114 are {digits(digs)}."),
        table([["Person", "Digit", "Even or odd", "Cream A on", "Cream B on"]] + rows,
              col_widths=[55, 55, 80, 80, 80], caption_text=None),
        figure(F("matched_sunscreen"), "Outline of the matched pairs design for Example 8.2.", width=TEXT_W * 0.82,
               key="f_matched"),
        labeled("(b)", f"People's skin reacts to the sun very differently. Testing both creams on the "
                f"{kp('same person')} removes these differences between people from the comparison, so we "
                f"{kp('compare the creams on the same skin')}. With only 3 people per cream, differences in skin type "
                "could easily hide a real difference between the creams. Using chance to choose the arm balances "
                "out any difference between left and right arms (for example, the arm nearer a car window).")],
        max_blank=120)
    s += checkpoint(8, [
        ("8.1", "Name the design: completely randomized, randomized block, or matched pairs.",
         ["Twenty students each try two reading apps, one per week; a coin flip decides which app each student uses first.",
          "Thirty patients are split into three age groups; within each age group, half are chosen at random to get "
          "a new drug.",
          "A computer randomly assigns 300 website visitors to see one of three page designs."]),
        ("8.2", "A school district wants to compare two ways of teaching fractions. It will use 18 classes: 6 in each "
                "of grades 4, 5 and 6.",
         ["Which variable should be used to form blocks? Explain why.",
          "Describe how to carry out the random assignment in a randomized block design."]),
        ("8.3", "A company wants to compare typing speed on two keyboards, X and Y. It has 20 typists. Describe a "
                "matched pairs design in which each typist uses both keyboards. Explain why the order should be "
                "chosen at random."),
        ("8.4", "A farmer wants to compare three kinds of corn (A, B, C). She has 36 plots of land. 12 plots get full "
                "sun and 24 plots are partly shaded.",
         ["Explain why blocking by sunlight is a good idea.",
          "Draw an outline of a randomized block design with equal numbers of plots for each kind of corn in each "
          "block."]),
        ("8.5", "Researchers want to know whether a new reading program improves reading scores. They can use 40 pairs "
                "of twins (80 children).",
         ["Describe a matched pairs design.",
          "Explain why this design is likely to give a clearer answer than a completely randomized design with the "
          "same 80 children."])])
    return s


# ------------------------------------------------------------------ Part 9
def part9():
    d91, o91, c91 = sim("ex91")
    s = part_head("p9", "Part 9. Statistical Significance, Scope of Inference and Ethics")
    s += [sec("9.1 Could the difference be due to chance?"),
          P("Even if a treatment has <b>no effect at all</b>, the random assignment will almost never make the "
            "groups exactly alike. So the treatment groups will show some difference just by chance. The question "
            "is whether the difference we saw is <b>larger than chance alone would usually produce</b>."),
          box("Statistically significant", [
              "An observed effect is <b>statistically significant</b> if it is so large that it would rarely happen "
              "by chance alone (from the random assignment, if the treatments really had no effect). A "
              "statistically significant result gives <b>convincing evidence</b> of a real effect."], "key"),
          P("We can check this with a <b>simulation</b>: pretend the treatment has no effect, redo the random "
            "assignment many times, and see how often chance alone gives a difference as large as the one we "
            "observed. In this handout, \u201crarely\u201d means about 5% of the time or less.")]
    s += example("9.1", "Is the difference significant?", [
        "Twenty patients with a skin rash were randomly assigned, 10 to a new cream and 10 to a placebo cream. After "
        "one week, 8 of the 10 patients with the new cream had improved, compared with 3 of the 10 with the placebo. "
        "Is this convincing evidence that the new cream works better?"], [
        labeled("Step 1.", "Observed difference in proportions: $\\dfrac{8}{10} - \\dfrac{3}{10} = 0.8 - 0.3 = "
                "0.5$."),
        labeled("Step 2.", "Suppose the cream has no effect. Then the 11 patients who improved would have improved "
                "in either group. To imitate the random assignment, take 20 cards: 11 marked \u201cimproved\u201d "
                "and 9 marked \u201cnot improved.\u201d Shuffle, deal 10 cards to the \u201cnew cream\u201d group "
                "and 10 to the \u201cplacebo\u201d group, and record the difference in proportions improved."),
        labeled("Step 3.", f"Repeat 100 times. Figure [[f_sim91]] shows the results. A difference of 0.5 or more "
                f"happened in only <b>{c91}</b> of the 100 trials (orange dots)."),
        figure(F("sim_ex91"), "100 simulated differences, assuming the cream has no effect.", width=TEXT_W * 0.78,
               key="f_sim91"),
        labeled("Step 4.", f"A difference of 0.5 or more happens only about {c91}% of the time "
                f"{kp('by chance alone')}. That is {kp('unlikely')}, so the result is "
                f"{kp('statistically significant')}. We have {kp('convincing evidence')} that the new cream "
                "helps more patients improve than the placebo, for patients like these.")])
    s += [sec("9.2 Scope of inference: what can we conclude?"),
          P("How the data were collected decides <b>what kind of conclusion</b> we may draw."),
          *bullets(["<b>Random sampling</b> (from a population) lets us <b>generalize</b> the results to that "
                    "population.",
                    "<b>Random assignment</b> (to treatments) lets us conclude <b>cause and effect</b>."])]
    s.append(table([["", "Units were randomly assigned to groups", "Units were not randomly assigned"],
                    ["Units were randomly chosen from a population",
                     "Generalize to the population <b>and</b> conclude cause and effect.",
                     "Generalize to the population, but <b>no</b> cause and effect."],
                    ["Units were not randomly chosen",
                     "Cause and effect, but only for units like those in the study.",
                     "Neither: only describe the units in the study, and no cause and effect."]],
                   col_widths=[130, 160, 160], align_left_cols=(0,), caption_text="The scope of inference",
                   key="t_scope"))
    s += example("9.2", "Scope of inference", [
        "For each study, say whether we can conclude cause and effect, and to whom we can generalize.",
        "(a) 200 volunteers are randomly assigned to two diets. (b) An SRS of 500 adults from a city is asked about "
        "their diet and their weight. (c) An SRS of 120 students from a school is chosen, and then each student is "
        "randomly assigned to one of two study methods."], [
        labeled("(a)", f"Random assignment, no random sample. We {kp('can conclude cause and effect')}, but only "
                f"{kp('for people like these volunteers')}; we cannot generalize to a larger population."),
        labeled("(b)", f"Random sample, no random assignment (observational). We {kp('can generalize to all adults in '
                'the city')}, but we {kp('cannot conclude cause and effect')}."),
        labeled("(c)", f"Both. We can conclude cause and effect and generalize to {kp('all students at the school')}.")])
    s += [sec("9.3 Ethics"),
          P("Studies use real people, so they must protect them. The basic rules are:"),
          *bullets(["<b>Review board.</b> A group of people (an institutional review board) must approve the plan "
                    "before the study starts, to protect the subjects from harm.",
                    "<b>Informed consent.</b> Every subject must be told, before the study, about its nature and any "
                    "risk of harm, and must agree in writing. A subject may leave at any time.",
                    "<b>Confidentiality.</b> Each person's data must be kept private. Only statistical summaries of "
                    "the group may be made public. (<b>Anonymity</b> is stronger: the researchers themselves do not "
                    "know who gave which answer.)"])]
    s += checkpoint(9, [
        ("9.1", "In an experiment, students who used a new study method scored higher on average than students who "
                "used the old method. The report says the difference was \u201cstatistically significant.\u201d "
                "Explain what this means in simple words."),
        ("9.2", "A researcher puts an ad on a website and gets 80 adult volunteers. She randomly assigns 40 to a "
                "mindfulness app and 40 to no app, and finds a statistically significant drop in stress for the app "
                "group.",
         ["Can she conclude that the app causes lower stress? Explain.",
          "Can she generalize the result to all adults? Explain."]),
        ("9.3", "A city chooses an SRS of 1,000 adults and finds that those who use the bike lanes report better "
                "health than those who do not.",
         ["Can the city generalize the association to all adults in the city? Explain.",
          "Can the city conclude that using bike lanes causes better health? Explain.",
          "The city plans to publish each person's name with their health answers. Which ethical rule does this "
          "break?"]),
        ("9.4", "Thirty students were randomly assigned to a new or an old way of learning to swim, 15 each. 11 of "
                "the 15 with the new way passed the swim test, compared with 4 of the 15 with the old way. Figure "
                "[[f_sim92]] shows 100 simulated differences assuming the method makes no difference.", [], [
            figure(F("sim_cp92"), "Simulation for Problem 9.4.", width=TEXT_W * 0.72, key="f_sim92"),
            RP("(a)&nbsp;&nbsp;Find the observed difference in proportions (new \u2212 old).", part),
            RP("(b)&nbsp;&nbsp;In how many of the 100 trials was the difference at least as large as the observed "
               "one?", part),
            RP("(c)&nbsp;&nbsp;Is the result statistically significant? What can you conclude?", part)]),
        ("9.5", "In another experiment with 15 subjects in each group, 9 of 15 in group 1 and 7 of 15 in group 2 "
                "improved. Figure [[f_sim93]] shows 100 simulated differences assuming no treatment effect.", [], [
            figure(F("sim_cp93"), "Simulation for Problem 9.5.", width=TEXT_W * 0.72, key="f_sim93"),
            RP("(a)&nbsp;&nbsp;Find the observed difference and estimate how often chance alone gives a difference "
               "this large or larger.", part),
            RP("(b)&nbsp;&nbsp;Is there convincing evidence that treatment 1 works better? Does this prove that the "
               "treatments have the same effect? Explain.", part)])])
    return s
