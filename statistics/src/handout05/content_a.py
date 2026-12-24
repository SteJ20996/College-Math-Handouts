"""Front matter and Parts 1-3 of Statistics Handout 5 (Probability)."""
import os
from lib import *
from data5 import LINES, FIRST_LINE, N_LINES, line_groups, ex21, ex22, cp22, sim_ex21, sim_ex22, sim_cp23, sim_cp24

F = lambda n: os.path.join(FIGDIR, n + ".png")


def C(s):
    """Calculator command in monospace."""
    return f'<font name="Mono" size="9.5">{s}</font>'


def part_head(key, title):
    return [CondPageBreak(160), Marker(key), Paragraph(title, h_part)]


def sec(t):
    return Paragraph(rich(t, 12.5), h_sec)


def fr(a, b):
    """Stacked fraction."""
    return f"$\\dfrac{{{a}}}{{{b}}}$"


def w(s):
    """Words inside math: \\mathrm with spaces kept."""
    return "\\mathrm{" + s.replace(" ", "\\ ") + "}"


def Pr(a, b=None):
    """P(a) or P(a | b) in math. One-letter events stay italic."""
    fa = a if (len(a) <= 3 and " " not in a and a.isascii() and not a.islower()) else w(a)
    if b is None:
        return f"$P({fa})$"
    fb = b if (len(b) <= 3 and " " not in b and not b.islower()) else w(b)
    return f"$P({fa} \\mid {fb})$"


def digits(s):
    return f'<font name="Mono" size="10">{s}</font>'


def kp(t):
    return f'<font color="#2F7D4F"><b>{t}</b></font>'


# ------------------------------------------------------------------ appendix
def appendix():
    return [PageBreak(), Marker("ap"), Paragraph("Appendix: Table of Random Digits", h_part),
            P("This is the same table as in Handout 4. Each line has 40 digits in groups of 5. Read across a line "
              "from left to right, and go on to the next line if you need more digits."),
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
    s = [Spacer(1, 6), Paragraph("Statistics Handout 5", pre_st), Spacer(1, 6),
         Paragraph("Probability", title_st), Spacer(1, 4),
         Paragraph("Chance, simulation, probability rules, conditional probability and independence", sub_st),
         Spacer(1, 8)]
    s.append(box("What you will learn", [
        "* What probability means, and the law of large numbers",
        "* How to estimate a probability with a simulation (random digits or technology)",
        "* Sample spaces, events and probability models, including equally likely outcomes",
        "* The basic rules: complement rule, addition rules, and how to use two-way tables and Venn diagrams",
        "* Conditional probability, the general multiplication rule and tree diagrams",
        "* Independent events, and how they differ from mutually exclusive events",
        "* \u201cAt least one\u201d problems, and reversing a condition with a tree (a medical test)"], "key"))
    s.append(box("How to use this handout", [
        "Read each part in order. After each new idea there is a <b>Worked Example</b> with every step shown, "
        "followed by a <b>Checkpoint</b> of practice problems that go from easy to hard. Try every problem before you "
        "look at the answers.",
        f"Probabilities are written as fractions such as {fr(3, 8)} and as decimals such as 0.375. Round decimals to "
        "four places unless the problem says otherwise. At the end there is a <b>Mixed Practice</b> set with "
        "exam-style multiple-choice and free-response questions, a one-page <b>Summary</b>, a table of random "
        "digits, and full <b>Answers</b>."], "green"))
    head = Paragraph("Contents", ParagraphStyle("ch", fontName="Sans-Bold", fontSize=13, textColor=BLUE,
                                                spaceBefore=4, spaceAfter=6))
    s.append(head)
    toc = [("p1", "Part 1. Randomness, Probability and the Law of Large Numbers"),
           ("p2", "Part 2. Simulation"),
           ("p3", "Part 3. Probability Models and Equally Likely Outcomes"),
           ("p4", "Part 4. Basic Probability Rules"),
           ("p5", "Part 5. Two-Way Tables, Venn Diagrams and the General Addition Rule"),
           ("p6", "Part 6. Conditional Probability"),
           ("p7", "Part 7. The General Multiplication Rule and Tree Diagrams"),
           ("p8", "Part 8. Independence"),
           ("p9", "Part 9. \u201cAt Least One\u201d and Reversing a Condition"),
           ("mx", "Mixed Practice"), ("sm", "Summary of Key Ideas"), ("ap", "Appendix: Table of Random Digits"),
           ("an", "Answers with Steps")]
    for k, t in toc:
        s.append(TOCLine(t, m.get(k, 0)))
    s.append(PageBreak())
    return s


# ------------------------------------------------------------------ Part 1
def part1():
    s = part_head("p1", "Part 1. Randomness, Probability and the Law of Large Numbers")
    s += [sec("1.1 Chance behavior"),
          P("In Handout 4 we used chance on purpose: we chose random samples and assigned treatments at random. "
            "In this handout we study chance itself. A <b>chance process</b> (also called a random process) is a "
            "process whose result we cannot predict in advance, such as tossing a coin, rolling a die, or "
            "choosing a person at random. Each repetition of a chance process is called a <b>trial</b>."),
          P("Chance behavior has two sides. In the <b>short run</b> it is unpredictable: you cannot say whether the "
            "next toss of a coin will be heads. In the <b>long run</b> it has a clear pattern: in many tosses, about "
            "half are heads. Probability describes this long-run pattern."),
          figure(F("lln"), "Two people each toss a fair coin 2,000 times. After each toss we record the proportion of "
                 "heads so far. The first few tosses jump around a lot. As the number of tosses grows, both lines "
                 "settle close to 0.5.", width=TEXT_W * 0.86, key="f_lln"),
          box("Probability", [
              "The <b>probability</b> of an outcome is the proportion of times the outcome would happen in a "
              "<b>very long series of repetitions</b> of the chance process.",
              "A probability is always a number from 0 to 1. A probability of 0 means the outcome never happens, and "
              "a probability of 1 means it always happens. We can also write a probability as a percent: 0.25 and "
              "25% say the same thing."], "key"),
          sec("1.2 The law of large numbers"),
          P("Figure [[f_lln]] shows a fact that holds for every chance process:"),
          box("Law of large numbers", [
              "If we repeat a chance process more and more times, the proportion of times that a particular outcome "
              "happens gets closer and closer to a single number. That number is the probability of the outcome."],
              "key"),
          P("This is why we can <b>estimate</b> a probability by repeating a process many times and finding the "
            "proportion of times an outcome happens. The more repetitions, the better the estimate. A handful of "
            "repetitions can give a proportion far from the true probability (look at the first 10 tosses in Figure "
            "[[f_lln]])."),
          sec("1.3 Common mistakes about chance"),
          *bullets(["<b>The \u201claw of averages\u201d is not real.</b> After five heads in a row, many people "
                    "think tails is \u201cdue.\u201d But a coin has no memory. The chance of tails on the next "
                    "toss is still 0.5. The long-run proportion settles down because the early tosses become a tiny "
                    "part of a huge number of tosses, not because later tosses make up for them.",
                    "<b>Probability does not predict the short run.</b> A probability of 0.5 does not mean exactly 5 "
                    "heads in every 10 tosses. Short runs can look very uneven.",
                    "<b>Random results can look like patterns.</b> Streaks such as HHHHH happen more often than "
                    "people expect. A streak alone is not proof that something other than chance is at work."])]
    s += example("1.1", "Interpreting a probability", [
        "A basketball player makes 80% of her free throws, so the probability that she makes a free throw is 0.8.",
        "(a) Explain what 0.8 means. (b) She has just missed three free throws in a row. Is she \u201cdue\u201d to "
        "make the next one? (c) Will she make exactly 8 of her next 10 free throws?"], [
        labeled("(a)", "If she shoots a very large number of free throws, she will make <b>about 80%</b> of them "
                "in the long run. It does not say what happens on any one shot."),
        labeled("(b)", "<b>No.</b> If her shots do not affect each other, her chance on the next shot is still 0.8. "
                "Past misses do not make a make more likely. Thinking she is \u201cdue\u201d is the law of averages "
                "mistake."),
        labeled("(c)", "<b>Not necessarily.</b> 10 shots is a short run. She might make 6, 8 or all 10. The "
                "proportion 0.8 only appears in the long run, over many shots.")])
    s += checkpoint(1, [
        ("1.1", "Match each probability with the best description: 0, 0.01, 0.5, 0.99, 1.",
         ["The outcome will never happen.", "The outcome will happen about as often as it will not.",
          "The outcome will happen in almost every trial, but not in every trial.",
          "The outcome will always happen.", "The outcome is possible but very unlikely."]),
        ("1.2", "Which of these numbers could be a probability? 0.35, \u22120.2, 1.4, "
                f"{fr(3, 7)}, 0, 120%, 1. For each one that could not, say why."),
        ("1.3", "The probability that a randomly chosen new car of a certain model needs a repair in its first year "
                "is 0.12. Explain what this means."),
        ("1.4", "A roulette wheel has red and black slots. A gambler sees red come up 6 times in a row and bets on "
                "black, saying \u201cblack is due.\u201d Explain the mistake."),
        ("1.5", "A student tosses a thumbtack and records whether it lands point up. The table shows her results.",
         ["Find the proportion of tosses that landed point up after 10, 50, 100, 500 and 1,000 tosses.",
          "Give your best estimate of the probability that this thumbtack lands point up.",
          "Explain why the estimate after 1,000 tosses is better than the estimate after 10 tosses."],
         (), [table([["Number of tosses", "10", "50", "100", "500", "1,000"],
                     ["Point up (total so far)", "6", "22", "41", "188", "381"]],
                    col_widths=[130, 52, 52, 52, 52, 52], caption_text=None)])])
    return s


# ------------------------------------------------------------------ Part 2
def part2():
    trials, made, all4 = ex21()
    xs21, c21 = sim_ex21()
    t22, k22, c22 = ex22()
    xs22, cs22 = sim_ex22()
    s = part_head("p2", "Part 2. Simulation")
    s += [P("Sometimes it is hard to work out a probability with rules. Instead, we can <b>imitate</b> the chance "
            "process with a simple chance device, such as random digits, and repeat it many times. This is called a "
            "<b>simulation</b>. By the law of large numbers, the proportion of trials in which the outcome happens is "
            "an estimate of its probability."),
          sec("2.1 The four steps of a simulation"),
          figure(F("sim_steps"), "Every simulation follows four steps.", width=TEXT_W * 0.98, key="f_steps"),
          *bullets(["<b>State:</b> What is the question? What chance process are we studying?",
                    "<b>Plan:</b> Describe how to use a chance device to imitate <b>one trial</b>. Say exactly which "
                    "digits (or numbers) stand for which outcomes, what to do with repeats or unused digits, and "
                    "what you will record.",
                    "<b>Do:</b> Carry out many trials. Record the results.",
                    "<b>Conclude:</b> Use the proportion from the trials to answer the question in context."]),
          sec("2.2 Assigning digits to outcomes"),
          P("Each digit 0 to 9 is equally likely, so each digit has probability 0.1. To imitate an outcome with "
            "probability 0.7, let 7 of the 10 digits stand for it, for example 0 to 6. For a probability with two "
            "decimal places, such as 0.42, use <b>pairs</b> of digits: 00 to 41 is 42 of the 100 pairs. If a "
            "probability does not fit tens or hundreds, such as $\\dfrac{1}{3}$, we can <b>skip</b> some digits: let 1 to 3 "
            "stand for the outcome, 4 to 9 for \u201cnot the outcome,\u201d and skip 0.")]
    s.append(table([["Probability", "Digits for the outcome", "Digits for \u201cnot\u201d", "Notes"],
                    ["0.5", "0 to 4", "5 to 9", "or even and odd"],
                    ["0.7", "0 to 6", "7 to 9", "one digit per trial"],
                    ["0.42", "00 to 41", "42 to 99", "pairs of digits"],
                    [fr(1, 3), "1 to 3", "4 to 9", "skip 0"]],
                   col_widths=[80, 130, 110, 120], caption_text="Ways to assign random digits", key="t_assign"))
    tr_rows = [["Trial"] + [str(i + 1) for i in range(10)],
               ["Digits"] + [f'<font name="Mono" size="9">{t}</font>' for t in trials],
               ["Made"] + [str(m) for m in made],
               ["All 4?"] + [("<b>yes</b>" if m == 4 else "no") for m in made]]
    s += example("2.1", "Simulating with random digits", [
        "The player in Example 1.1 now makes 70% of her free throws. Estimate the probability that she makes "
        "<b>all four</b> of her next four free throws. Assume her shots do not affect each other. Use line 101 of the "
        "table of random digits in the Appendix."], [
        labeled("State:", "What is the probability that a 70% shooter makes all 4 of 4 free throws?"),
        labeled("Plan:", f"Let the digits 0 to 6 stand for a make and 7 to 9 for a miss. One trial = 4 digits "
                "(4 shots). Record whether all 4 digits are 0 to 6. Line 101 has 40 digits, which is 10 trials."),
        labeled("Do:", "Line 101 starts " + digits(line_groups(101)[:23]) + " \u2026 Splitting the line into groups "
                "of 4 gives:"),
        table(tr_rows, col_widths=[50] + [38] * 10, caption_text=None, font_size=9),
        labeled("Conclude:", f"Only {all4} of the 10 trials had 4 makes, so our estimate is {fr(all4, 10)} = "
                f"{all4 / 10:.1f}. Ten trials is far too few for a good estimate. A computer ran 1,000 trials and "
                f"got 4 makes in {c21} of them, so a better estimate is {fr(c21, 1000)} = {c21 / 1000:.3f}. "
                "(In Part 8 we will find the exact probability, 0.2401.)")], max_blank=300)
    s += [sec("2.3 Simulating with technology"),
          P(f"A calculator or computer can make random numbers much faster than a table. On a TI-83/84 calculator, "
            f"{C('randInt(1, 100)')} gives a random whole number from 1 to 100, and {C('randInt(1, 100, 5)')} gives "
            "five of them at once. On many calculators you can set a <b>seed</b> first (for example "
            f"{C('7 &#8594; rand')}) so that the same numbers come out again. That makes a simulation "
            "<b>reproducible</b>: someone else can check it.")]
    first3 = []
    for i in range(3):
        prs = " ".join(t22[i])
        typ = ", ".join(p for p in t22[i] if int(p) <= 41) or "none"
        first3.append(labeled(f"Trial {i + 1}:", f"{digits(prs)} \u2192 type A pairs: {typ} \u2192 "
                              f"<b>{k22[i]}</b> type A"))
    s += example("2.2", "Pairs of digits, and a computer simulation", [
        "About 42% of people in a large population have blood type A. A blood bank receives 5 donors chosen at random. "
        "Estimate the probability that <b>at least 2</b> of the 5 donors have type A blood."], [
        labeled("State:", "What is the probability that at least 2 of 5 randomly chosen donors have type A blood, "
                "when 42% of the population has type A?"),
        labeled("Plan:", "Use pairs of digits. 00 to 41 = type A (42 of the 100 pairs), 42 to 99 = not type A. One "
                "trial = 5 pairs (10 digits). Record the number of type A donors. Start at line 102 and continue "
                "through line 106 (20 trials). Repeats are allowed, because the population is large."),
        labeled("Do:", "The first three trials from line 102:"),
        *first3,
        P(f"The 20 trials gave these counts of type A donors: {', '.join(str(k) for k in k22)}. In {c22} of the 20 "
          "trials there were 2 or more."),
        labeled("Conclude:", f"Our estimate is {fr(c22, 20)} = {c22 / 20:.2f}. A computer ran 1,000 trials "
                f"(Figure [[f_simbar]]); {cs22} had at least 2 type A donors, so a better estimate is "
                f"{fr(cs22, 1000)} = {cs22 / 1000:.3f}. About {round(cs22 / 10)}% of the time, at least 2 of 5 donors have type A blood."),
        figure(F("sim_bar"), "Results of 1,000 computer trials of 5 donors each.", width=TEXT_W * 0.66,
               key="f_simbar")], max_blank=330)
    tr22, h22, c22b = cp22()
    s += checkpoint(2, [
        ("2.1", "Describe how to assign random digits to imitate each outcome.",
         ["A fair coin lands heads.", "A seed sprouts, when 30% of seeds sprout.",
          "A spinner lands on red, when 25% of the spinner is red.",
          f"A player wins a game, when the probability of winning is {fr(1, 3)}."]),
        ("2.2", "A quiz has 10 multiple-choice questions, each with 5 choices. A student guesses on every question.",
         [f"Describe how to use {C('randInt(1, 5)')} to imitate one trial (one quiz). What do you record?",
          f"A computer ran 200 trials. The student got 5 or more right in {sim_cp23()[1]} of them. Estimate the "
          "probability of getting 5 or more right by guessing.",
          "Is it likely that a student who guesses on every question gets 5 or more right? Explain."]),
        ("2.3", "Use random digits to estimate the probability of <b>at least 3 heads in 4 tosses</b> of a fair coin. "
                "Let an even digit (0, 2, 4, 6, 8) be heads and an odd digit be tails. One trial = 4 digits. Use all "
                "of line 107 (10 trials). State, plan, do and conclude."),
        ("2.4", "A cereal company says that 1 in 5 boxes (20%) has a prize. Sam opens 8 boxes and finds no prize.",
         ["Describe how to use one random digit per box to imitate opening 8 boxes.",
          f"In 100 simulated trials of 8 boxes, {sim_cp24()[1]} trials had no prize. Estimate the probability of no "
          "prize in 8 boxes.",
          "Does Sam's result give strong evidence that the company's claim is false? Explain."])])
    return s


# ------------------------------------------------------------------ Part 3
def part3():
    s = part_head("p3", "Part 3. Probability Models and Equally Likely Outcomes")
    s += [sec("3.1 Sample space, events and probability models"),
          *bullets(["The <b>sample space</b> $S$ is the list of <b>all possible outcomes</b> of a chance process.",
                    "An <b>event</b> is any collection of outcomes. We name events with capital letters such as "
                    "$A$ and $B$. We write $P(A)$ for \u201cthe probability of event $A$.\u201d",
                    "A <b>probability model</b> is the sample space together with a probability for each outcome."]),
          P("For one roll of a die, $S$ = {1, 2, 3, 4, 5, 6}, and each outcome has probability "
            f"{fr(1, 6)}. The event $A$ = \u201croll an even number\u201d is the set {{2, 4, 6}}."),
          sec("3.2 Equally likely outcomes"),
          P("When all outcomes in the sample space are <b>equally likely</b>, finding a probability is a matter of "
            "counting:"),
          disp("P(A) = \\dfrac{\\mathrm{number\\ of\\ outcomes\\ in\\ } A}{\\mathrm{total\\ number\\ of\\ outcomes\\ in\\ } S}",
               size=12),
          P(f"For the die, $P(\\mathrm{{even}}) = {fr(3, 6)[1:-1]} = \\dfrac{{1}}{{2}}$ = 0.5. Be careful: this formula "
            "works <b>only</b> when the outcomes are equally likely. A tree diagram or a table helps us list a "
            "sample space without missing outcomes.")]
    s += example("3.1", "Listing outcomes with a tree diagram", [
        "Toss a fair coin three times. (a) List the sample space. (b) Find the probability of exactly 2 heads. "
        "(c) Find the probability of at least one head."], [
        side([labeled("(a)", "Each toss branches into H or T (Figure [[f_coins]]). Following every path gives "
                      "8 equally likely outcomes:"),
              P("$S$ = {HHH, HHT, HTH, HTT, THH, THT, TTH, TTT}."),
              labeled("(b)", f"Exactly 2 heads: HHT, HTH, THH. So $P$(exactly 2 heads) = {fr(3, 8)} = 0.375."),
              labeled("(c)", "Every outcome has at least one head except TTT, so 7 outcomes. "
                      f"$P$(at least one head) = {fr(7, 8)} = 0.875.")],
             [figure(F("tree_coins"), "Tree diagram for three tosses. The three outcomes with exactly 2 heads are "
                     "in orange.", width=TEXT_W * 0.47, key="f_coins")], TEXT_W * 0.5)])
    s += example("3.2", "Rolling two dice", [
        "Roll a red die and a green die. Find (a) $P$(sum is 7), (b) $P$(sum is at least 10), and (c) "
        "$P$(doubles, that is, both dice show the same number)."], [
        side([P("The sample space has 6 \u00d7 6 = <b>36</b> equally likely outcomes (Figure [[f_dice]]). "
                "We write (first die, second die), so (3, 4) and (4, 3) are <b>different</b> outcomes."),
              labeled("(a)", f"Sum 7: (1,6), (2,5), (3,4), (4,3), (5,2), (6,1). That is 6 outcomes, so the "
                      f"probability is {fr(6, 36)} = {fr(1, 6)} \u2248 0.1667."),
              labeled("(b)", f"Sum 10, 11 or 12: (4,6), (5,5), (6,4), (5,6), (6,5), (6,6). The probability is "
                      f"{fr(6, 36)} = {fr(1, 6)} \u2248 0.1667."),
              labeled("(c)", f"Doubles: (1,1), (2,2), \u2026, (6,6). The probability is "
                      "$\\dfrac{6}{36} = \\dfrac{1}{6} \\approx 0.1667$.")],
             [figure(F("dice_grid"), "The 36 outcomes for two dice. The 6 outcomes with sum 7 are shaded.",
                     width=TEXT_W * 0.42, key="f_dice")], TEXT_W * 0.55)])
    s += checkpoint(3, [
        ("3.1", "Roll one fair die. Find each probability.",
         ["$P$(even number)", "$P$(number greater than 4)", "$P$(7)", "$P$(number from 1 to 6)"]),
        ("3.2", "Spin a spinner with four equal sections (red, blue, green, yellow) and then toss a coin.",
         ["List the sample space. How many outcomes are there?", "Find $P$(red and heads).",
          "Find $P$(heads)."]),
        ("3.3", "A family has three children. Assume each child is equally likely to be a boy or a girl. (Hint: use a "
                "tree like Figure [[f_coins]].)",
         ["Find $P$(at least 2 girls).", "Find $P$(exactly one boy).",
          "Find $P$(the first and last child are the same sex)."]),
        ("3.4", "Roll two fair dice. Use Figure [[f_dice]] to find each probability.",
         ["$P$(sum is 8)", "$P$(sum is 4 or less)", "$P$(at least one die shows 6)",
          "$P$(the two numbers differ by exactly 2)"]),
        ("3.5", "A student says: \u201cThe sum of two dice can be 2, 3, 4, \u2026, 12. That is 11 possible sums, so "
                f"the probability of a sum of 7 is {fr(1, 11)}.\u201d Explain the mistake and give the correct "
                "probability.")])
    return s
