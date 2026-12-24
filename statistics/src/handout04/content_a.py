"""Front matter and Parts 1-4 of Statistics Handout 4."""
import os
from lib import *
from data4 import LINES, FIRST_LINE, N_LINES, line_groups, read, rng_range

F = lambda n: os.path.join(FIGDIR, n + ".png")


def C(s):
    """Calculator command in monospace."""
    return f'<font name="Mono" size="9.5">{s}</font>'


def part_head(key, title):
    return [CondPageBreak(160), Marker(key), Paragraph(title, h_part)]


def sec(t):
    return Paragraph(rich(t, 12.5), h_sec)


def kp(t):
    """Key phrase a grader looks for."""
    return f'<font color="#2F7D4F"><b>{t}</b></font>'


# ------------------------------------------------------------------ random digit helpers
def digits(s):
    return f'<font name="Mono" size="10">{s}</font>'


def trace_text(trace):
    """Readable record of a random digit reading."""
    out = []
    for lab, st in trace:
        if st == "pick":
            out.append(f"<b>{digits(lab)}</b>")
        elif st == "skip":
            out.append(f'<font color="#777777">{digits(lab)} (skip)</font>')
        else:
            out.append(f'<font color="#777777">{digits(lab)} (repeat, skip)</font>')
    return ", ".join(out)


def appendix():
    return [PageBreak(), Marker("ap"), Paragraph("Appendix: Table of Random Digits", h_part),
            P("Use this table for every random digit problem in this handout. Each line has 40 digits in groups of 5. "
              "Read across a line from left to right, and go on to the next line if you need more digits."),
            rdt_table()]


def rdt_table(caption=True):
    rows = [["Line"] + [f"{i * 5 + 1}\u2013{i * 5 + 5}" for i in range(8)]]
    for n in range(FIRST_LINE, FIRST_LINE + N_LINES):
        g = line_groups(n).split()
        rows.append([f"<b>{n}</b>"] + [f'<font name="Mono" size="9.5">{x}</font>' for x in g])
    return table(rows, col_widths=[40] + [52] * 8,
                 caption_text="Table of random digits. The column headings count the digits in each line."
                 if caption else None, key="t_rdt", font_size=9.5)


# ------------------------------------------------------------------ front
def front(m):
    title_st = ParagraphStyle("t", fontName="Sans-Bold", fontSize=24, leading=30, textColor=NAVY, alignment=TA_CENTER)
    pre_st = ParagraphStyle("pre", fontName="Sans", fontSize=12, leading=16, textColor=BLUE, alignment=TA_CENTER)
    sub_st = ParagraphStyle("sub", fontName="Sans", fontSize=11.5, leading=15, textColor=BLUE, alignment=TA_CENTER)
    s = [Spacer(1, 6), Paragraph("Statistics Handout 4", pre_st), Spacer(1, 6),
         Paragraph("Collecting Data", title_st), Spacer(1, 4),
         Paragraph("Sampling, surveys, bias, observational studies and experiments", sub_st),
         Spacer(1, 8)]
    s.append(box("What you will learn", [
        "* Population and sample, parameter and statistic, and why convenience and voluntary response samples "
        "give poor information",
        "* How to choose a simple random sample with a table of random digits or with technology",
        "* Stratified, cluster, systematic and multistage sampling, and when each one helps",
        "* The main kinds of bias in surveys, and the difference between bias and sampling variability",
        "* Observational studies and experiments, confounding, and the language and principles of experiments",
        "* Completely randomized, randomized block and matched pairs designs",
        "* What \u201cstatistically significant\u201d means, what conclusions a study allows, and basic ethics"], "key"))
    s.append(box("How to use this handout", [
        "Read each part in order. After each new idea there is a <b>Worked Example</b> with every step shown, "
        "followed by a <b>Checkpoint</b> of practice problems that go from easy to hard. Try every problem before you "
        "look at the answers.",
        "This handout has few formulas. Most answers are short written explanations. In the answers, the "
        f"{kp('green phrases')} are the key ideas a grader looks for, so check that your answer says the same "
        "things. At the end there is a <b>Mixed Practice</b> set with exam-style design questions, a one-page "
        "<b>Summary</b>, and full <b>Answers</b>."], "green"))
    head = Paragraph("Contents", ParagraphStyle("ch", fontName="Sans-Bold", fontSize=13, textColor=BLUE,
                                                spaceBefore=4, spaceAfter=6))
    s.append(head)
    toc = [("p1", "Part 1. Populations, Samples, Parameters and Statistics"),
           ("p2", "Part 2. Simple Random Samples"),
           ("p3", "Part 3. Other Random Sampling Methods"),
           ("p4", "Part 4. Bias in Sampling and Sampling Variability"),
           ("p5", "Part 5. Observational Studies, Experiments and Confounding"),
           ("p6", "Part 6. The Language of Experiments"),
           ("p7", "Part 7. Principles of Design and the Completely Randomized Design"),
           ("p8", "Part 8. Blocking and Matched Pairs"),
           ("p9", "Part 9. Statistical Significance, Scope of Inference and Ethics"),
           ("mx", "Mixed Practice"), ("sm", "Summary of Key Ideas"), ("ap", "Appendix: Table of Random Digits"),
           ("an", "Answers with Steps")]
    for k, t in toc:
        s.append(TOCLine(t, m.get(k, 0)))
    s.append(PageBreak())
    return s


# ------------------------------------------------------------------ Part 1
def part1():
    s = part_head("p1", "Part 1. Populations, Samples, Parameters and Statistics")
    s += [sec("1.1 Population, sample and census"),
          P("In Handouts 1 to 3 we always started with a data set that someone had already collected. In this "
            "handout we ask an earlier question: <b>how should the data be collected?</b> If the data are collected "
            "badly, no graph or calculation can fix them."),
          *bullets(["The <b>population</b> is the whole group of individuals we want information about.",
                    "A <b>sample</b> is the part of the population that we actually collect data from.",
                    "A <b>census</b> collects data from <b>every</b> individual in the population."]),
          figure(F("pop_sample"), "We collect data from a sample and use what we learn to say something about the "
                 "whole population.", width=TEXT_W * 0.70, key="f_popsamp"),
          P("Be specific when you name a population or a sample. \u201cStudents\u201d is too vague. \u201cAll "
            "1,800 students at Lincoln High School this year\u201d is a population. \u201cThe 120 Lincoln students "
            "who answered the survey\u201d is a sample."),
          sec("1.2 Parameters and statistics"),
          P("A number that describes the <b>population</b> is a <b>parameter</b>. A number that describes the "
            "<b>sample</b> is a <b>statistic</b>. We usually do not know the parameter, so we use a statistic to "
            "<b>estimate</b> it. A simple way to remember: <b>p</b>arameter goes with <b>p</b>opulation, "
            "<b>s</b>tatistic goes with <b>s</b>ample.")]
    s.append(table([["Quantity", "Parameter (population)", "Statistic (sample)"],
                    ["Proportion", "$p$", "$\\hat{p}$ (read \u201cp-hat\u201d)"],
                    ["Mean", "$\\mu$ (read \u201cmu\u201d)", "$\\bar{x}$ (read \u201cx-bar\u201d)"],
                    ["Standard deviation", "$\\sigma$ (read \u201csigma\u201d)", "$s$"]],
                   col_widths=[130, 150, 150], caption_text="Symbols for parameters and statistics", key="t_sym"))
    s += [P("You already used $\\bar{x}$ and $s$ in Handout 1, and $\\mu$ and $\\sigma$ for normal distributions in "
            "Handout 2. A parameter is a fixed number. A statistic changes from sample to sample, because different "
            "samples contain different individuals."),
          sec("1.3 Why use a sample?"),
          *bullets(["A census of a large population costs too much money and takes too much time.",
                    "Sometimes a census is impossible, or it would destroy what we study. To test how long a battery "
                    "lasts, we must use it up. Testing every battery would leave nothing to sell.",
                    "A well-chosen sample can give very accurate information. A cook tastes one spoonful of a "
                    "well-stirred soup, not the whole pot."])]
    s += example("1.1", "Population, sample, parameter and statistic", [
        "A city wants to know what proportion of its 52,000 households recycle plastic. Workers visit 600 randomly "
        "chosen households and find that 384 of them recycle plastic. Identify the population, the sample, the "
        "parameter and the statistic."], [
        labeled("Population:", "all 52,000 households in the city."),
        labeled("Sample:", "the 600 households that were visited."),
        labeled("Parameter:", "$p$ = the proportion of <b>all</b> 52,000 households that recycle plastic. We do not "
                "know its value."),
        labeled("Statistic:", "$\\hat{p} = \\dfrac{384}{600} = 0.64$, the proportion of the <b>sample</b> households "
                "that recycle plastic. The city uses 0.64 as its estimate of $p$.")])
    s += [sec("1.4 Bad ways to choose a sample"),
          P("The way we choose a sample matters more than its size. Two common methods are easy but usually give "
            "poor results."),
          *bullets(["A <b>convenience sample</b> uses individuals who are easy to reach, such as the people walking "
                    "past you at a mall.",
                    "A <b>voluntary response sample</b> lets people choose themselves, for example by answering an "
                    "online poll or calling a radio show. People with strong opinions, especially negative ones, are "
                    "the most likely to respond."]),
          box("Bias", [
              "A sampling method is <b>biased</b> if it tends to give estimates that are too high, or too low, "
              "again and again. Bias comes from the <b>method</b>, not from bad luck in one sample. To explain a "
              "bias, (1) name the problem, (2) say who is more (or less) likely to be in the sample, and (3) say "
              "whether the estimate is likely <b>too high</b> or <b>too low</b>, in context."], "key")]
    s += example("1.2", "Spotting a bad sample", [
        "(a) To estimate the average number of hours students at a high school spend on homework each week, a "
        "student surveys 50 students in the school library after school. (b) A radio host asks listeners to call in "
        "and say whether the city should spend tax money on a new stadium. Of the 420 callers, 78% say no.",
        "For each, name the type of sample, explain the likely bias and say whether the estimate is probably too high "
        "or too low."], [
        labeled("(a)", f"This is a {kp('convenience sample')}. Students who are in the library after school are "
                f"{kp('more likely to be studying')} than a typical student. The sample mean will "
                f"probably be {kp('too high')}: it will overestimate the average homework time of all students."),
        labeled("(b)", f"This is a {kp('voluntary response sample')}. Listeners decide for themselves whether to "
                f"call, and {kp('people with strong feelings')} (often people who are against the plan) are the most "
                f"likely to call. The 78% is probably {kp('too high')} as an estimate of the percent of all city "
                "residents who oppose the stadium.")])
    s += checkpoint(1, [
        ("1.1", "Identify the population and the sample.",
         ["A quality inspector tests 20 of the 2,000 light bulbs made at a factory today.",
          "A teacher asks 30 of the 240 ninth graders at her school how they get to school.",
          "A biologist catches and weighs 45 fish from a lake that holds about 6,000 fish of that kind."]),
        ("1.2", "Is each underlined number a parameter or a statistic? Give the symbol you would use.",
         ["The mean age of all 85 members of a chess club is <u>41.2</u> years.",
          "In a random sample of 250 voters, <u>52%</u> say they support a new park.",
          "The standard deviation of the weights of 40 apples picked from an orchard is <u>18 g</u>."]),
        ("1.3", "A company makes fireworks. To check a firework, it must be set off. Explain why the company uses a "
                "sample and not a census."),
        ("1.4", "A news website asks its readers, \u201cShould the school day start one hour later?\u201d and 3,500 "
                "readers vote. Name the type of sample and explain why its result may not describe the opinion of "
                "all students in the country."),
        ("1.5", "A town council wants to know what proportion of the town's 14,000 adults use the public library. A "
                "council member asks 200 adults as they leave the library.",
         ["Name the type of sample. Explain the bias and say whether the estimate is likely too high or too low.",
          "Will asking 2,000 adults at the library door fix the problem? Explain.",
          "Describe a better way to choose the sample."])])
    return s


# ------------------------------------------------------------------ Part 2
def part2():
    s = part_head("p2", "Part 2. Simple Random Samples")
    s += [sec("2.1 Let chance choose"),
          P("To avoid bias, we should not choose the sample ourselves, and we should not let people choose "
            "themselves. Instead, we let <b>chance</b> choose. Chance does not favor any person or any opinion."),
          box("Simple random sample (SRS)", [
              "A <b>simple random sample</b> of size <i>n</i> is chosen so that <b>every group of <i>n</i> "
              "individuals</b> in the population has the same chance to be the sample.",
              "In an SRS every individual also has the same chance to be chosen, but that alone is not enough. The "
              "definition is about every possible <b>group</b>."], "key"),
          sec("2.2 Choosing an SRS by hand: the hat method"),
          P("Write each individual's name on a slip of paper. Use slips of the same size and shape. Put the slips in "
            "a hat, mix them well, and draw <i>n</i> slips <b>without putting them back</b>. The people on those "
            "slips are the sample. This works well for small populations."),
          sec("2.3 Choosing an SRS with a table of random digits"),
          P("A <b>table of random digits</b> is a long list of the digits 0 to 9 with two properties: each digit is "
            "equally likely to be any of 0, 1, \u2026, 9, and the digits are independent (knowing one digit tells "
            "you nothing about the next). The digits are printed in groups of 5 only to make them easy to read. "
            "Table [[t_rdt]] in the Appendix (page " + str(Marker.registry.get("ap", "?")) + ") is the table we use in "
            "this handout. Each worked example below also prints the line it uses.")]
    s.append(box("Four steps to choose an SRS with the table", [
        "* <b>Label.</b> Give each individual a numerical label. Every label must have the <b>same number of "
        "digits</b>: use 01, 02, \u2026, 25 (not 1, 2, \u2026, 25).",
        "* <b>Read.</b> Start at the given line. Read groups of digits of the same length as the labels, from left "
        "to right, ignoring the spaces. Go on to the next line if you need to.",
        "* <b>Skip.</b> Skip any group that is not a label, and skip a label that has already been chosen.",
        "* <b>Stop.</b> Stop when you have <i>n</i> different labels. The individuals with those labels are the "
        "sample."], "green"))
    tr, ch = read(112, 2, rng_range(1, 25, 2), 4)
    s += example("2.1", "An SRS with the table", [
        "A class has 25 students. The teacher wants to choose 4 of them at random to present a project. Use line "
        "112 of Table [[t_rdt]] to choose an SRS of 4 students."], [
        labeled("Label.", "Number the students from the class list as 01, 02, 03, \u2026, 25. Each label has two "
                "digits."),
        labeled("Read.", f"Line 112 is {digits(line_groups(112))}. Read it two digits at a time."),
        labeled("Skip.", "Skip 00 and the numbers 26 to 99, and skip any repeat: " + trace_text(tr) + "."),
        labeled("Stop.", f"We now have 4 different labels: <b>{', '.join(ch)}</b>. The students with these labels "
                "are the sample.")])
    s += [sec("2.4 Choosing an SRS with technology"),
          P("A calculator or a computer can make random integers. On a TI-83/84, use "
            f"{C('MATH')} \u2192 {C('PROB')} \u2192 {C('randInt(')}. For example, {C('randInt(1, 350)')} gives a "
            "random whole number from 1 to 350. Press ENTER again for the next number. Labels for technology do "
            "<b>not</b> need the same number of digits. Example 2.2 shows the steps.")]
    s += example("2.2", "An SRS with technology, and a sample that is not an SRS", [
        "A college dorm has 350 rooms. The manager wants to inspect 5 rooms chosen at random.",
        "(a) Describe how to choose an SRS of 5 rooms with technology. (b) The calculator gives 128, 47, 301, 47, 220, "
        "9, 16. Which rooms are in the sample? (c) Another plan: choose one of the 7 floors at random and inspect 5 "
        "rooms next to the stairs on that floor. Is this an SRS? Explain."], [
        labeled("(a)", "Label the rooms 1 to 350. Use {0} to make random integers. Ignore any repeated number. Stop "
                "when there are 5 different numbers, and inspect the rooms with those labels.".format(
                    C("randInt(1, 350)"))),
        labeled("(b)", "The second 47 is a repeat, so we ignore it. The sample is rooms <b>128, 47, 301, 220 and "
                "9</b>. We do not need the last number, 16."),
        labeled("(c)", "<b>No.</b> Two rooms on different floors can never be in the sample together, so not every "
                "group of 5 rooms has the same chance to be chosen. (The rooms near the stairs are also not chosen "
                "at random.)")])
    tr2, ch2 = read(107, 1, rng_range(1, 9, 1), 3)
    s += checkpoint(2, [
        ("2.1", "Which of these methods give a simple random sample of 5 students from a class of "
                                  "30? Explain each answer.",
         ["Put the 30 names on equal slips in a hat, mix, and draw 5 slips.",
          "The teacher picks the 5 students who sit in the front row.",
          "The 30 desks are in 6 rows of 5. Roll a die and choose all 5 students in that row.",
          "Flip a coin for each student and choose every student who gets heads."]),
        ("2.2", "A coach has 9 players, labeled 1 to 9. Use line 107 of Table [[t_rdt]], reading <b>one</b> digit at a "
                "time, to choose 3 players at random to carry the equipment."),
        ("2.3", "A club has 40 members. Label them 01 to 40 and use line 110 of Table [[t_rdt]] to choose an SRS of 5 "
                "members. Show which digit pairs you skip."),
        ("2.4", "A school has 450 students, labeled 001 to 450. Use line 104 of Table [[t_rdt]] to choose an SRS of 4 "
                "students. How many digits should you read at a time?"),
        ("2.5", "A company has 85 workers labeled 01 to 85. Explain what is wrong with each plan for choosing an SRS "
                "with the table.",
         ["Label the workers 1, 2, \u2026, 85 and read two digits at a time.",
          "Read two digits at a time; if the number is larger than 85, subtract 85 and use the result.",
          "If a label comes up a second time, choose that worker again so the sample still has the right size."])])
    return s


# ------------------------------------------------------------------ Part 3
def part3():
    s = part_head("p3", "Part 3. Other Random Sampling Methods")
    s += [P("An SRS is not the only good way to sample. The methods below also use chance, but they are often "
            "cheaper, easier, or more precise. Each one is a <b>random sample</b>, but none of them is an SRS."),
          sec("3.1 Stratified random sample"),
          side([P("First divide the population into groups of similar individuals, called <b>strata</b> (one group "
                  "is a <b>stratum</b>). Then choose a <b>separate SRS from every stratum</b> and combine them."),
                P("Stratify by a variable that you expect to be <b>related to the response</b>. Stratified sampling "
                  "works best when individuals inside each stratum are <b>similar</b> to each other and the strata "
                  "are <b>different</b> from each other. Then it gives a more precise estimate (less variability) "
                  "than an SRS of the same size, and every group is sure to be in the sample.")],
               [figure(F("stratified"), "A stratified sample: three students chosen at random from every grade.",
                       width=TEXT_W * 0.44, key="f_strat")], TEXT_W * 0.55),
          sec("3.2 Cluster sample"),
          side([P("Divide the population into groups of individuals that are <b>near each other</b>, called "
                  "<b>clusters</b>, such as classrooms, city blocks or boxes in a shipment. Choose some clusters "
                  "<b>at random</b> and use <b>every individual</b> in the chosen clusters."),
                P("Cluster sampling saves time and money, because the individuals in a cluster are in one place. It "
                  "works best when each cluster is <b>mixed</b>, like a small copy of the population.")],
               [figure(F("cluster"), "A cluster sample: three whole groups chosen at random.", width=TEXT_W * 0.42,
                       key="f_clus")], TEXT_W * 0.57),
          box("Do not mix them up", [
              "* <b>Stratified:</b> strata are alike inside; choose <b>some</b> individuals from <b>every</b> "
              "stratum. Purpose: more precise estimates.",
              "* <b>Cluster:</b> clusters are mixed inside; choose <b>all</b> individuals from <b>some</b> clusters. "
              "Purpose: save time and money."], "note"),
          sec("3.3 Systematic random sample"),
          P("When the individuals are in a line or a list, find $k = \\dfrac{N}{n}$ (population size divided by sample "
            "size). Choose a random <b>starting point</b> among the first <i>k</i> individuals, then take every "
            "<i>k</i>th individual after it."),
          figure(F("systematic"), "A systematic sample of 5 from 40 individuals: k = 8, random start 3, so the sample "
                 "is 3, 11, 19, 27 and 35.", width=TEXT_W * 0.86, key="f_syst"),
          P("Systematic sampling is easy to carry out, for example \u201cevery 20th customer through the door.\u201d "
            "It can go wrong if the list has a pattern that repeats every <i>k</i> individuals."),
          sec("3.4 Multistage sample"),
          P("Large national surveys combine methods in <b>stages</b>. For example, choose some states at random, then "
            "some counties at random inside those states, then some city blocks (clusters), and finally some "
            "households on each chosen block. This is a <b>multistage sample</b>.")]
    s += example("3.1", "Three ways to choose 80 students", [
        "A high school has 1,200 students: 300 in each of grades 9, 10, 11 and 12. There are 60 homerooms of 20 "
        "students each, and each homeroom has students from all four grades. The principal wants a sample of 80 "
        "students to ask about the school lunch. Describe (a) a stratified random sample, (b) a cluster sample, and "
        "(c) a systematic random sample. (d) Which method is easiest to carry out?"], [
        labeled("(a)", "Use the four grades as strata. Label the 300 students in each grade 1 to 300 and use "
                "technology to choose an SRS of 20 students from <b>each</b> grade. The sample has 4 \u00d7 20 = 80 "
                "students."),
        labeled("(b)", "Use the homerooms as clusters. Label them 1 to 60, choose 4 homerooms at random (4 \u00d7 20 "
                "= 80 students) and survey <b>every</b> student in those homerooms."),
        labeled("(c)", "Put all 1,200 students in alphabetical order. Then $k = \\dfrac{1200}{80} = 15$. Choose a "
                "random start from 1 to 15, say 7, and take students 7, 22, 37, 52, \u2026 on the list."),
        labeled("(d)", "The cluster sample is easiest: the principal visits only 4 rooms and does not need to find "
                "80 students all over the school.")])
    trs, chs = read(120, 1, rng_range(1, 8, 1), 2)
    trj, chj = read(117, 2, rng_range(1, 20, 2), 3)
    s += example("3.2", "A stratified sample with the table, and choosing strata", [
        "(a) A school club has 8 seniors and 20 juniors. Choose a stratified random sample of 2 seniors and 3 "
        "juniors. Label the seniors 1 to 8 and use line 120 of Table [[t_rdt]]. Label the juniors 01 to 20 and use "
        "line 117. (b) A college wants to estimate how many hours its students work at paid jobs each week. "
        "Should it stratify by full-time or part-time students, or by the first letter of the last name? Explain."], [
        labeled("(a)", "Seniors (one digit at a time, skip 0 and 9): " + trace_text(trs) +
                f". Seniors <b>{' and '.join(chs)}</b>."),
        labeled("", "Juniors (two digits at a time): " + trace_text(trj) + f". Juniors <b>{', '.join(chj)}</b>."),
        labeled("(b)", f"Stratify by {kp('full-time or part-time')}. Part-time students probably work many more "
                "hours than full-time students, so hours worked are "
                f"{kp('similar within each stratum and different between strata')}. This gives a "
                f"{kp('more precise estimate')} than an SRS. The first letter of a name is not related to hours "
                "worked, so it would not help.")])
    s += checkpoint(3, [
        ("3.1", "Name the sampling method.",
         ["A store gives a survey to every 25th customer, starting with the 9th customer of the day.",
          "A city chooses 5 of its 60 apartment buildings at random and interviews every family in them.",
          "A university chooses an SRS of 50 students from each of its five colleges.",
          "A state chooses 10 school districts at random, then 2 schools in each district at random, then 1 class "
          "in each school at random."]),
        ("3.2", "A list of 600 customers is in order of the date they joined. A manager wants a systematic random "
                "sample of 30 customers.",
         ["Find <i>k</i>.", "The random start is 7. List the first five customers chosen and the last one."]),
        ("3.3", "A large apartment complex has 40 buildings with 12 apartments in each building. A manager wants to "
                "ask 120 households about a new parking fee.",
         ["Describe a cluster sample.",
          "Explain one reason why the cluster sample is easier to carry out than an SRS of 120 households."]),
        ("3.4", "A college wants to estimate the proportion of its students who support a new \\$50 parking fee. Some "
                "students drive to school and some do not.",
         ["Which variable should the college use to form strata? Explain why stratifying by it helps.",
          "Explain why stratifying by birthday month would not help."]),
        ("3.5", "A school has 60 boys and 40 girls in grade 12. A teacher chooses a stratified random sample of 6 "
                "boys and 4 girls.",
         ["Does every student have the same chance to be chosen? Explain.",
          "Is this sample an SRS of 10 students? Explain by describing a group of 10 students that cannot be "
          "chosen."])])
    return s


# ------------------------------------------------------------------ Part 4
def part4():
    s = part_head("p4", "Part 4. Bias in Sampling and Sampling Variability")
    s += [sec("4.1 Problems that random sampling does not fix"),
          P("A random sample removes the bias that comes from <b>choosing</b> the individuals. But a survey can still "
            "be biased in other ways."),
          *bullets(["<b>Undercoverage</b>: some members of the population cannot be chosen, or are less likely to be "
                    "chosen. Example: a phone survey that only calls home landlines misses people who only have a "
                    "cell phone.",
                    "<b>Nonresponse</b>: an individual is <b>chosen</b> for the sample but cannot be reached or "
                    "refuses to take part. People who do not respond are often different from people who do.",
                    "<b>Response bias</b>: people give answers that are not true. This happens with sensitive "
                    "questions (drug use, cheating, income), when people want to please the interviewer, or when "
                    "they do not remember well.",
                    "<b>Wording of questions</b>: a confusing or leading question pushes people toward one answer. "
                    "Example: \u201cDo you agree that the city should stop wasting money on art?\u201d"]),
          box("Nonresponse or voluntary response?", [
              "In a voluntary response sample, people <b>choose themselves</b>. Nonresponse happens when the "
              "researcher <b>chooses</b> people at random, but some of them do not answer. A survey can have "
              "nonresponse even when the sample was chosen well."], "note")]
    s += example("4.1", "Name the bias and its direction", [
        "Name the most likely kind of bias and say whether the result is probably too high or too low.",
        "(a) To estimate the percent of adults in a city who have a home internet connection, a researcher emails a "
        "survey to a random sample of email addresses. (b) A random sample of 1,000 adults is mailed a long survey "
        "about how much free time they have. Only 220 return it. (c) A teacher stands beside each student and "
        "asks, \u201cHave you ever copied homework from a friend?\u201d Only 8% say yes. (d) A survey asks, "
        "\u201cGiven the danger of fast traffic near our school, do you support a lower speed limit?\u201d and 85% "
        "say yes."], [
        labeled("(a)", f"{kp('Undercoverage')}. Adults without email (often without home internet) cannot be "
                f"chosen. The estimate is probably {kp('too high')}."),
        labeled("(b)", f"{kp('Nonresponse')}. People with little free time are less likely to complete a long "
                "survey, so the people who answered probably have more free time than average. The estimate of free "
                f"time is probably {kp('too high')}."),
        labeled("(c)", f"{kp('Response bias')}. Students do not want to admit copying to a teacher who is standing "
                f"next to them. The 8% is probably {kp('too low')}."),
        labeled("(d)", f"{kp('Wording of the question')}. The words \u201cthe danger of fast traffic\u201d lead "
                f"people toward saying yes. The 85% is probably {kp('too high')}. A fair question: \u201cDo you "
                "support or oppose lowering the speed limit near the school?\u201d")])
    s += [sec("4.2 Bias and sampling variability"),
          P("Suppose we take many random samples from the same population and compute the statistic for each one. "
            "The values will not all be the same, because each sample has different individuals. This natural "
            "variation from sample to sample is called <b>sampling variability</b>. It is not a mistake."),
          *bullets(["<b>Bias</b> is about the <b>center</b>: a biased method gives statistics whose center is away "
                    "from the true parameter.",
                    "<b>Variability</b> is about the <b>spread</b>: high variability means the statistic changes a "
                    "lot from sample to sample."]),
          figure(F("bias_var"), "Each dot is the sample proportion from one sample (80 samples in each panel). The "
                 "dashed line is the true population proportion p = 0.60.", width=TEXT_W * 0.92, key="f_biasvar"),
          P("A good sampling method has <b>low bias and low variability</b>, like the top left panel of Figure "
            "[[f_biasvar]]. Random sampling removes the bias from choosing individuals. A <b>larger random sample</b> "
            "reduces the variability, as Figure [[f_size]] shows."),
          figure(F("sample_size"), "Sample proportions from 100 random samples of size 25 and of size 200. Larger "
                 "samples give values closer to the truth.", width=TEXT_W * 0.84, key="f_size"),
          box("A bigger sample does not fix bias", [
              "Increasing the sample size reduces <b>variability</b>, but it does <b>not</b> reduce <b>bias</b>. A "
              "biased method with a huge sample just gives a precise wrong answer. A voluntary response poll with "
              "100,000 votes is still a voluntary response poll."], "key")]
    s += example("4.2", "A big poll or a small random sample?", [
        "A news website asks readers to vote on whether a new law is a good idea, and 50,000 people vote. A polling "
        "company asks an SRS of 1,000 adults the same question. (a) Which result should we trust more? Explain. "
        "(b) The polling company plans to use an SRS of 4,000 adults next time. How will this change the bias and "
        "the variability of its estimate?"], [
        labeled("(a)", f"Trust the {kp('SRS of 1,000')}. The website poll is a {kp('voluntary response sample')}, "
                "so it is likely biased toward people with strong opinions who visit that site. Its large size "
                "cannot remove this bias. The SRS uses chance to choose people, so it has no bias from the choosing, "
                "and 1,000 people give fairly low variability."),
        labeled("(b)", f"The larger SRS will have {kp('less variability')}: its estimate will tend to be closer to "
                f"the true proportion. It will {kp('not change any bias')}, for example bias from nonresponse or the "
                "wording of the question.")])
    s += checkpoint(4, [
        ("4.1", "Name the kind of bias: undercoverage, nonresponse, response bias, or wording of the question.",
         ["A survey about housing uses a list of home owners, so renters cannot be chosen.",
          "An interviewer in a police uniform asks drivers whether they always obey the speed limit.",
          "Of 500 people chosen at random for a phone survey, 310 do not answer the phone.",
          "\u201cDon't you agree that students who skip breakfast do worse in class?\u201d"]),
        ("4.2", "A survey asks, \u201cDo you support the cruel practice of testing makeup on animals?\u201d",
         ["Explain why the wording may cause bias and say whether the percent who support testing is likely too "
          "high or too low.", "Rewrite the question in a fair way."]),
        ("4.3", "A random sample of 500 students gives $\\hat{p}$ = 0.42 for the proportion who use the school bus. The "
                "school then uses the same method with 2,000 students.",
         ["How does the variability of $\\hat{p}$ change?",
          "If the original method had bias from undercoverage, does the larger sample remove it? Explain."]),
        ("4.4", "College records show that a proportion $p$ = 0.35 of all students live on campus. To practice sampling, "
                "a class estimated $p$ once a week for 24 weeks. The class changed its method in week 9 and again in "
                "week 17. Figure [[f_cp43]] shows the three methods and the results.", [], [
            figure(F("cp43"), "Weekly estimates of p from three sampling methods. The dashed line is p = 0.35.",
                   width=TEXT_W * 0.94, key="f_cp43"),
            RP("(a)&nbsp;&nbsp;What did the change in week 9 improve? What problem did it not fix?", part),
            RP("(b)&nbsp;&nbsp;Why do you think the estimates in weeks 1 to 16 are too high?", part),
            RP("(c)&nbsp;&nbsp;How did the change in week 17 affect the bias and the variability?", part)]),
        ("4.5", "During the week of final exams, a school emails a survey about stress to a random sample of 300 "
                "students. Only 54 students answer.",
         ["What percent of the chosen students responded?",
          "Name the kind of bias and explain in context why the results could be wrong.",
          "Suggest one way the school could reduce this problem."])])
    return s
