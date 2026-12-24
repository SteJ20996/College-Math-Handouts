"""Parts 8-9, mixed practice, summary and answers for Statistics Handout 5."""
import re
from content_b import *
from data5 import m8


def mcq(opts):
    """Multiple-choice options as one indented paragraph per option."""
    st = ParagraphStyle("mcq", parent=part, spaceAfter=1.5)
    return [RP(f"({l})&nbsp;&nbsp;{o}", st) for l, o in zip("ABCDE", opts)]


# ------------------------------------------------------------------ Part 8
def part8():
    s = part_head("p8", "Part 8. Independence")
    s += [sec("8.1 What independence means"),
          P("In Example 6.1, knowing that a student plays a sport changed the chance of having a job (0.225 instead of "
            "0.25). Sometimes knowing that one event happened does <b>not</b> change the chance of the other. Then "
            "the events are independent."),
          box("Independent events", [
              "Events $A$ and $B$ are <b>independent</b> if knowing whether one of them happens does not change the "
              "probability of the other. In symbols:",
              disp("P(A \\mid B) = P(A)", size=12),
              "(This is the same as $P(B \\mid A) = P(B)$.) If the probabilities are different, the events are "
              "<b>not independent</b> (we also say <b>dependent</b>).",
              "<b>To check with a two-way table:</b> compare $P(A)$ with $P(A \\mid B)$. If they are equal, the "
              "events are independent."], "key"),
          P("Tosses of a coin, rolls of a die and spins of a spinner are independent: the coin has no memory (Part "
            "1). Draws <b>without replacement</b> are not independent, because the first draw changes what is left "
            "(Example 7.1).")]
    s += example("8.1", "Checking independence with a table", [
        "(a) In Table [[t_sj]], are \u201cplays a sport\u201d and \u201chas a job\u201d independent? "
        "(b) A class of 100 students has 60 males (12 of them left-handed) and 40 females (8 of them left-handed). "
        "Choose a student at random. Are \u201cleft-handed\u201d and \u201cmale\u201d independent?"], [
        labeled("(a)", f"$P(J)$ = {fr(50, 200)} = 0.25, but $P(J \\mid S)$ = {fr(18, 80)} = 0.225. These are "
                "different, so the events are <b>not independent</b>."),
        labeled("(b)", f"$P$(left) = {fr('12 + 8', 100)} = 0.20 and $P$(left | male) = {fr(12, 60)} = 0.20. These "
                "are equal, so the events are <b>independent</b>. (Check: $P$(left | female) = "
                f"{fr(8, 40)} = 0.20 too.)")])
    s += [sec("8.2 Independent is not the same as mutually exclusive"),
          P("Students often mix up these two ideas. They are very different:"),
          *bullets(["<b>Mutually exclusive:</b> the events cannot happen together, so $P(A \\cap B) = 0$. Then if "
                    "$A$ happens, $B$ is impossible: knowing $A$ changes $P(B)$ to 0.",
                    "<b>Independent:</b> knowing that $A$ happens does not change $P(B)$ at all."]),
          P("So two mutually exclusive events (each with probability above 0) are <b>never</b> independent.")]
    s += example("8.2", "Hearts, spades and kings", [
        "Draw one card at random from a standard deck. (a) Are \u201cheart\u201d and \u201cspade\u201d mutually "
        "exclusive? Independent? (b) Are \u201cheart\u201d and \u201cking\u201d mutually exclusive? Independent?"], [
        figure(F("indep_vs_me"), "Left: a card cannot be a heart and a spade. Right: one of the 4 kings is a heart, "
               "so the events overlap.", width=TEXT_W * 0.52, key="f_ime"),
        labeled("(a)", f"A card cannot be both, so they are <b>mutually exclusive</b>. $P$(spade) = {fr(13, 52)} = "
                "0.25, but $P$(spade | heart) = 0. Knowing it is a heart changes the probability, so they are "
                "<b>not independent</b>."),
        labeled("(b)", f"The king of hearts is both, so they are <b>not mutually exclusive</b>. $P$(king) = "
                f"{fr(4, 52)} = {fr(1, 13)}, and $P$(king | heart) = {fr(1, 13)} (1 king among the 13 hearts). They "
                "are equal, so the events are <b>independent</b>.")],
        max_blank=300)
    s += [sec("8.3 The multiplication rule for independent events"),
          P("If $A$ and $B$ are independent, then $P(B \\mid A) = P(B)$, so the general multiplication rule becomes "
            "simpler:"),
          box("Multiplication rule for independent events", [
              disp("P(A \\cap B) = P(A) \\times P(B)", size=12),
              "This works for more events too: if $A$, $B$ and $C$ are independent, "
              "$P(A \\cap B \\cap C) = P(A) \\times P(B) \\times P(C)$.",
              "<b>Use it only for independent events.</b> We can also use it to check independence: if "
              "$P(A \\cap B) = P(A) \\times P(B)$, the events are independent."], "key")]
    s += example("8.3", "Using the multiplication rule", [
        "The player from Example 2.1 makes 70% of her free throws, and her shots are independent. Find "
        "(a) $P$(she makes all four of her next four shots) and (b) $P$(she makes the first two and misses the "
        "last two)."], [
        labeled("(a)", "0.7 \u00d7 0.7 \u00d7 0.7 \u00d7 0.7 = $0.7^4$ = <b>0.2401</b>. Our simulation in Example "
                "2.1 estimated 0.223, which is close."),
        labeled("(b)", "0.7 \u00d7 0.7 \u00d7 0.3 \u00d7 0.3 = <b>0.0441</b>. A miss has probability "
                "1 \u2212 0.7 = 0.3.")])
    s += checkpoint(8, [
        ("8.1", "Are the two events independent? Answer yes or no and explain briefly.",
         ["Toss a coin twice. $A$: the first toss is heads. $B$: the second toss is heads.",
          "Draw two cards without replacement. $A$: the first card is an ace. $B$: the second card is an ace.",
          "Choose an adult at random. $A$: the person is over 6 feet tall. $B$: the person weighs over 200 pounds.",
          "Ana and Ben run in the same race, and only one person can win. $A$: Ana wins. $B$: Ben wins."]),
        ("8.2", "$A$ and $B$ are independent, with $P(A) = 0.3$ and $P(B) = 0.6$.",
         ["Find $P(A \\cap B)$.", "Find $P(A \\cup B)$."]),
        ("8.3", "About 45% of blood donors have type O blood. Donors arrive one at a time and are independent.",
         ["Find $P$(the next three donors all have type O).",
          "Find $P$(the first donor with type O is the third donor)."]),
        ("8.4", "A pet shop asked 250 customers whether they prefer cats or dogs. Choose a customer at random.",
         ["Find $P$(cat) and $P$(cat | under 40).", "Are preference and age group independent? Explain."], (),
         [table([["", "Cat", "Dog", "Total"], ["<b>Under 40</b>", "40", "60", "100"],
                 ["<b>40 or older</b>", "45", "105", "150"], ["<b>Total</b>", "85", "165", "250"]],
                col_widths=[100, 70, 70, 70], caption_text="Pet preference by age", key="t_pet")]),
        ("8.5", "For each pair of events, say whether they are independent, mutually exclusive, both or neither. Show "
                "your work.",
         ["$P(A) = 0.4$, $P(B) = 0.5$, $P(A \\cap B) = 0.2$",
          "$P(C) = 0.3$, $P(D) = 0.2$, $P(C \\cap D) = 0$"])])
    return s


# ------------------------------------------------------------------ Part 9
def part9():
    s = part_head("p9", "Part 9. \u201cAt Least One\u201d and Reversing a Condition")
    s += [sec("9.1 The probability of at least one"),
          P("\u201cAt least one\u201d means one, two, three or more. Adding up all of those cases is long. Its "
            "complement is short: the complement of \u201cat least one\u201d is <b>\u201cnone.\u201d</b>"),
          box("At least one", [
              disp("P(\\mathrm{at\\ least\\ one}) = 1 - P(\\mathrm{none})", size=12),
              "If the trials are independent, $P$(none) is the product of the probabilities of \u201cnot\u201d on "
              "each trial."], "key"),
          P("A common mistake is to add the probabilities. For two tosses of a coin, 0.5 + 0.5 = 1, but getting at "
            f"least one head in two tosses is not certain: TT can happen. The correct answer is 1 \u2212 {fr(1, 4)} = "
            f"{fr(3, 4)}.")]
    s += example("9.1", "Scratch cards", [
        "20% of a store's scratch cards win a prize, and the cards are independent. (a) You buy 5 cards. Find "
        "$P$(at least one winner). (b) How many cards must you buy so that $P$(at least one winner) is more than "
        "0.9?"], [
        labeled("(a)", "$P$(a card loses) = 0.8, so $P$(all 5 lose) = $0.8^5$ = 0.32768. "
                "$P$(at least one winner) = 1 \u2212 0.32768 = <b>0.67232</b>."),
        labeled("(b)", "We need $1 - 0.8^n > 0.9$, that is $0.8^n < 0.1$. Try values: $0.8^{10}$ \u2248 0.1074 "
                "(too big) and $0.8^{11}$ \u2248 0.0859 (less than 0.1). You must buy <b>11 cards</b>.")])
    s += [sec("9.2 Reversing a condition"),
          P("A tree gives $P(B \\mid A)$ on its second branches. Often we want the reverse, $P(A \\mid B)$. Use the "
            "conditional probability formula with the tree:"),
          disp("P(A \\mid B) = \\dfrac{P(A \\cap B)}{P(B)} = \\dfrac{\\mathrm{the\\ path\\ with\\ } A "
               "\\mathrm{\\ and\\ } B}{\\mathrm{sum\\ of\\ all\\ paths\\ with\\ } B}", size=11.5),
          P("This idea is sometimes called <b>Bayes's rule</b>. You do not need to memorize a new formula; a tree "
            "and the definition of conditional probability are enough.")]
    s += example("9.2", "A medical test", [
        "A disease affects 1% of a population. A test for the disease is positive for 95% of people who have the "
        "disease, and it is (wrongly) positive for 4% of people who do not. A person chosen at random tests "
        "positive. What is the probability that this person has the disease?"], [
        figure(F("tree_medical"), "Tree diagram for Example 9.2. The two paths that end in \u201cTest +\u201d are "
               "in orange.", width=TEXT_W * 0.84, key="f_med"),
        labeled("Step 1:", "$P$(test +) = 0.0095 + 0.0396 = 0.0491 (add the two \u201cTest +\u201d paths)."),
        labeled("Step 2:", "$P(\\mathrm{disease} \\mid \\mathrm{test}\\ +) = \\dfrac{P(\\mathrm{disease} \\cap \\mathrm{test}\\ +)}{P(\\mathrm{test}\\ +)} = "
                "\\dfrac{0.0095}{0.0491}$ \u2248 <b>0.1935</b>."),
        labeled("Meaning:", "Only about 19% of people who test positive have the disease! The disease is rare, so "
                "the few true positives are outnumbered by false positives from the huge healthy group."),
        labeled("Counts:", "Counts can make this easier to see. Imagine 10,000 people (Figure [[f_freq]]). Of the 491 "
                "who test positive, only 95 have the disease: $\\dfrac{95}{491} \\approx 0.1935$, the same answer."),
        figure(F("freq_tree"), "The same test with 10,000 people instead of probabilities.", width=TEXT_W * 0.78,
               key="f_freq")],
        max_blank=330)
    s += checkpoint(9, [
        ("9.1", "Roll a fair die 4 times. Find $P$(at least one 6)."),
        ("9.2", "Look back at Problem 2.4 (cereal boxes, 20% have a prize).",
         ["Find the exact probability of no prize in 8 boxes.",
          "Find $P$(at least one prize in 8 boxes).",
          "Compare (a) with the simulation estimate in Problem 2.4."]),
        ("9.3", "Use the complement to answer each question.",
         ["A student says: \u201cToss a coin three times. $P$(at least one head) = 0.5 + 0.5 + 0.5 = 1.5.\u201d "
          "Explain why this must be wrong, and find the correct probability.",
          "How many times must you roll a fair die so that $P$(at least one 6) is more than 0.9?"]),
        ("9.4", "Use the store in Example 7.2. A customer spent more than \\$50. Find the probability that the "
                "customer paid by card."),
        ("9.5", "20% of the emails a person gets are spam. A filter flags 90% of spam emails and 5% of emails that "
                "are not spam.",
         ["Draw a tree diagram.", "Find $P$(an email is flagged).",
          "An email is flagged. Find the probability that it is spam.",
          "An email is not flagged. Find the probability that it is spam."])])
    return s


# ------------------------------------------------------------------ Mixed practice
def mixed():
    fam, sizes, n3, used = m8()
    s = [CondPageBreak(200), Marker("mx"), Paragraph("Mixed Practice", h_part),
         P("These problems mix the ideas of the whole handout and go from easier to harder. M1 to M5 are "
           "multiple-choice questions like those on an exam. M6 to M12 are written like free-response questions: "
           "show your work and answer in context.")]
    probs = [
        ("M1", "An airline says that the probability its flight from Los Angeles to Denver arrives on time is 0.85. "
               "Which statement best explains this?", (),
         mcq(["Exactly 85 of the next 100 flights will arrive on time.",
              "The next flight will almost surely arrive on time.",
              "Over many, many flights, about 85% arrive on time.",
              "If the last 3 flights were late, the next one is more likely to be on time.",
              "About 85% of the passengers on each flight arrive on time."])),
        ("M2", "Which statement is the law of large numbers?", (),
         mcq(["In a small number of trials, the proportion of an outcome is always close to its probability.",
              "As the number of trials grows, the proportion of an outcome gets closer to its probability.",
              "After a long run of one outcome, the other outcome becomes more likely.",
              "Large samples are always free of bias.",
              "Every outcome happens equally often in the long run."])),
        ("M3", "Events $A$ and $B$ are mutually exclusive, with $P(A) = 0.3$ and $P(B) = 0.4$. What is "
               "$P(A \\cup B)$?", (),
         mcq(["0", "0.12", "0.58", "0.70", "It cannot be found from this information."])),
        ("M4", "Events $A$ and $B$ are independent, with $P(A) = 0.3$ and $P(B) = 0.4$. What is $P(A \\cup B)$?", (),
         mcq(["0.12", "0.58", "0.70", "0.82", "It cannot be found from this information."])),
        ("M5", "A club of 120 students chose a trip, A or B. Choose a student at random. What is "
               "$P$(senior | chose trip B)?", (),
         [table([["", "Trip A", "Trip B", "Total"], ["<b>Junior</b>", "30", "20", "50"],
                 ["<b>Senior</b>", "40", "30", "70"], ["<b>Total</b>", "70", "50", "120"]],
                col_widths=[80, 70, 70, 70], caption_text=None)] +
         mcq(["0.25", "0.42", "0.43", "0.60", "0.71"])),
        ("M6", "In a class of 30 students, 18 take Spanish, 12 take French and 5 take both.",
         ["Draw a Venn diagram with the count in each region.",
          "Choose a student at random. Find $P$(neither language).",
          "Find $P$(French | Spanish).",
          "Are \u201ctakes Spanish\u201d and \u201ctakes French\u201d independent? Explain."]),
        ("M7", "Roll two fair dice. Given that at least one die shows a 4, find the probability that the sum is 7."),
        ("M8", "A couple plans to have children until they have a girl or until they have 3 children, whichever comes "
               "first. Assume each child is equally likely to be a boy or a girl.",
         ["Use line 112 of Table [[t_rdt]] to simulate 15 families. Let 0 to 4 be a boy and 5 to 9 be a girl. "
          "Estimate the probability that the couple has 3 children.",
          "Find the exact probability that the couple has 3 children."]),
        ("M9", "$P(A) = 0.6$, $P(B) = 0.25$ and $P(A \\cup B) = 0.7$.",
         ["Find $P(A \\cap B)$.", "Are $A$ and $B$ independent? Are they mutually exclusive? Explain."]),
        ("M10", "A town surveyed 800 residents about a plan to build a new park.",
         ["Find $P$(a randomly chosen resident supports the plan).",
          "Find $P$(supports | lives in a rural area).",
          "Are support for the plan and area independent? Justify your answer.",
          "Two different residents are chosen at random from the 800. Find the probability that both support the "
          "plan."], (),
         [table([["", "Supports", "Does not", "Total"], ["<b>City</b>", "210", "90", "300"],
                 ["<b>Suburb</b>", "180", "120", "300"], ["<b>Rural</b>", "70", "130", "200"],
                 ["<b>Total</b>", "460", "340", "800"]],
                col_widths=[90, 80, 80, 70], caption_text="Park survey", key="t_park")]),
        ("M11", "A factory has two machines. Machine A makes 60% of the parts and 3% of its parts are defective. "
                "Machine B makes 40% of the parts and 5% of its parts are defective. A part is chosen at random.",
         ["Draw a tree diagram and find $P$(the part is defective).",
          "The part is defective. Find the probability that it came from machine B.",
          "Four parts are chosen at random (independently). Find the probability that at least one is defective."]),
        ("M12", "In a dice game you roll two fair dice once and win if the sum is 7 or 11.",
         ["Find the probability of winning one game.",
          "You play 3 games. Find the probability that you win at least once.",
          "A friend simulated 50 sets of 3 games and won at least once in 30 sets. He says your answer to (b) must "
          "be wrong. Do you agree? Explain."]),
    ]
    for p in probs:
        s += problem_flow(*p)
    return s


# ------------------------------------------------------------------ Summary
def summary():
    s = [CondPageBreak(300), Marker("sm"), Paragraph("Summary of Key Ideas", h_part)]
    rows = [["Idea", "What to remember"],
            ["Probability", "The long-run proportion of times an outcome happens. Always from 0 to 1."],
            ["Law of large numbers", "Over many trials, the proportion gets close to the probability. It says "
                                     "nothing about the short run (no \u201claw of averages\u201d)."],
            ["Simulation", "State, plan (which digits mean what; one trial), do (many trials), conclude in context."],
            ["Equally likely outcomes", "$P(A) = \\dfrac{\\mathrm{outcomes\\ in\\ } A}{\\mathrm{total\\ outcomes}}$. List the sample "
                                        "space with a tree or table."],
            ["Complement rule", "$P(A^C) = 1 - P(A)$."],
            ["Addition rules", "Mutually exclusive: $P(A \\cup B) = P(A) + P(B)$. Any events: "
                               "$P(A \\cup B) = P(A) + P(B) - P(A \\cap B)$."],
            ["Two-way tables, Venn", "Count over the grand total. In a Venn diagram, fill in the overlap first."],
            ["Conditional probability", "$P(A \\mid B) = \\dfrac{P(A \\cap B)}{P(B)}$. In a table, use only the row "
                                        "or column of the given event."],
            ["Multiplication rules", "$P(A \\cap B) = P(A) \\times P(B \\mid A)$. If independent: "
                                     "$P(A) \\times P(B)$."],
            ["Tree diagrams", "Multiply along a path, add paths. Branches from a point add to 1."],
            ["Independence", "$P(A \\mid B) = P(A)$. Mutually exclusive events (each with probability above 0) are not independent."],
            ["At least one", "$P(\\mathrm{at\\ least\\ one}) = 1 - P(\\mathrm{none})$."],
            ["Reverse condition", "$P(A \\mid B)$ = (path with $A$ and $B$) divided by (all paths with $B$)."]]
    s.append(table(rows, col_widths=[130, TEXT_W - 140], align_left_cols=(0, 1), caption_text=None))
    s.append(box(None, ["<b>Coming next (Handout 6):</b> random variables, their means and standard deviations, "
                        "and two important models: the binomial and geometric distributions."], "green"))
    return s


# ------------------------------------------------------------------ Answers
def ah(t):
    return [CondPageBreak(80), Paragraph(t, h_sec)]


_OPS = {"=": "=", "\u2248": "\\approx", "\u2212": "-", "\u00d7": "\\times", "+": "+"}


def glue(text):
    """Join a fraction chain such as 6/36 = 1/6 = 0.1667 into one math piece, so a line cannot break inside it."""
    pat_mm = re.compile(r"\$([^$]+)\$(?:&nbsp;| )(=|\u2248|\u2212|\u00d7|\+)(?:&nbsp;| )\$([^$]+)\$")
    pat_mn = re.compile(r"\$([^$]+)\$&nbsp;(=|\u2248)&nbsp;(\d+(?:\.\d+)?)(\.(?=\s|$))?")
    while True:
        t = pat_mm.sub(lambda m: f"${m.group(1)} {_OPS[m.group(2)]} {m.group(3)}$", text)
        t = pat_mn.sub(lambda m: f"${m.group(1)} {_OPS[m.group(2)]} {m.group(3)}{m.group(4) or ''}$", t)
        if t == text:
            return t
        text = t


def answers():
    s = [PageBreak(), Marker("an"), Paragraph("Answers with Steps", h_part),
         P("Answers are given as fractions and as decimals. Decimals are rounded to 4 places. Simulation answers "
           "depend on the digits used; yours should match if you used the same line.")]
    ans_st = ParagraphStyle("ans", parent=prob, leading=14.2, spaceAfter=2.5)

    def A(num, text, *extra):
        text = glue(text)
        items = answer(num, text, extra)
        items[0] = RP(f"<b>{num}</b>&nbsp;&nbsp;{text}", ans_st)
        s.extend(items)

    def AS(num, text, fig, lw):
        text = glue(text)
        s.append(side([RP(f"<b>{num}</b>&nbsp;&nbsp;{text}", ans_st)], [fig], lw))

    # ---------------- Checkpoint 1
    s.extend(ah("Checkpoint 1"))
    A("1.1", "(a) 0. (b) 0.5. (c) 0.99. (d) 1. (e) 0.01.")
    A("1.2", f"Could be probabilities: 0.35, {fr(3, 7)}, 0 and 1. Not: \u22120.2 (below 0), 1.4 (above 1), 120% "
             "(that is 1.2, above 1).")
    A("1.3", "If we looked at a very large number of new cars of this model, about 12% of them would need a repair "
             "in the first year.")
    A("1.4", "This is the law of averages mistake. The wheel has no memory: each spin is independent, so black is "
             "no more likely after 6 reds than at any other time.")
    A("1.5", f"(a) {fr(6, 10)}&nbsp;=&nbsp;0.6, {fr(22, 50)}&nbsp;=&nbsp;0.44, {fr(41, 100)}&nbsp;=&nbsp;0.41, {fr(188, 500)}&nbsp;=&nbsp;0.376, "
             f"{fr(381, 1000)}&nbsp;=&nbsp;0.381. (b) About 0.38 (the proportion after the most tosses). (c) By the law of "
             "large numbers, the proportion gets closer to the true probability as the number of tosses grows. "
             "After only 10 tosses the proportion can be far from it.")

    # ---------------- Checkpoint 2
    trials, heads, c3 = cp22()
    c23 = sim_cp23()[1]
    s.extend(ah("Checkpoint 2"))
    A("2.1", "(a) One digit: 0 to 4 = heads, 5 to 9 = tails (or even = heads). (b) One digit: 0 to 2 = sprouts, "
             "3 to 9 = does not. (c) Pairs: 00 to 24 = red, 25 to 99 = not red. (d) One digit: 1 to 3 = win, "
             "4 to 9 = lose, skip 0. (Other correct assignments are possible.)")
    A("2.2", f"(a) For each question, {C('randInt(1, 5)')} gives a number; let 1 = correct and 2 to 5 = wrong. One "
             "trial = 10 numbers. Record the number of 1s (correct answers). "
             f"(b) {fr(c23, 200)}&nbsp;=&nbsp;{c23 / 200:.2f}. (c) No. It happened in only about {c23 / 2:.0f}% of the trials, "
             "so it is unlikely (but not impossible).")
    A("2.3", "<b>State:</b> What is $P$(at least 3 heads in 4 tosses)? <b>Plan:</b> even digit = heads; 4 digits "
             "= one trial; record the number of heads. <b>Do:</b> Line 107 gives the trials " +
      ", ".join(digits(t) for t in trials) + " with " + ", ".join(str(h) for h in heads) +
      f" heads. <b>Conclude:</b> {c3} of the 10 trials had at least 3 heads, so the estimate is {fr(c3, 10)}&nbsp;=&nbsp;"
      f"{c3 / 10:.1f}. (The exact answer is {fr(5, 16)}&nbsp;=&nbsp;0.3125.)")
    c24 = sim_cp24()[1]
    A("2.4", "(a) One digit per box: 0 or 1 = prize, 2 to 9 = no prize. One trial = 8 digits; record whether there is "
             f"no 0 or 1. (b) {fr(c24, 100)}&nbsp;=&nbsp;{c24 / 100:.2f}. (c) No. Even if the claim is true, no prize in 8 "
             f"boxes happens about {c24}% of the time. That is not unusual, so it is not strong evidence.")

    # ---------------- Checkpoint 3
    s.extend(ah("Checkpoint 3"))
    A("3.1", f"(a) {fr(3, 6)}&nbsp;=&nbsp;0.5. (b) {{5, 6}}: {fr(2, 6)}&nbsp;=&nbsp;{fr(1, 3)}&nbsp;\u2248&nbsp;0.3333. (c) 0. (d) 1.")
    A("3.2", f"(a) 8 outcomes: red-H, red-T, blue-H, blue-T, green-H, green-T, yellow-H, yellow-T. "
             f"(b) {fr(1, 8)}&nbsp;=&nbsp;0.125. (c) {fr(4, 8)}&nbsp;=&nbsp;0.5.")
    A("3.3", "The 8 outcomes are BBB, BBG, BGB, BGG, GBB, GBG, GGB, GGG. "
             f"(a) BGG, GBG, GGB, GGG: {fr(4, 8)}&nbsp;=&nbsp;0.5. (b) BGG, GBG, GGB: {fr(3, 8)}&nbsp;=&nbsp;0.375. "
             f"(c) BBB, BGB, GBG, GGG: {fr(4, 8)}&nbsp;=&nbsp;0.5.")
    A("3.4", f"(a) (2,6), (3,5), (4,4), (5,3), (6,2): {fr(5, 36)}&nbsp;\u2248&nbsp;0.1389. (b) Sums 2, 3, 4: 1 + 2 + 3 = 6 "
             f"outcomes, {fr(6, 36)}&nbsp;=&nbsp;{fr(1, 6)}&nbsp;\u2248&nbsp;0.1667. (c) 6 in the last row + 6 in the last column "
             f"\u2212 1 counted twice = 11: {fr(11, 36)}&nbsp;\u2248&nbsp;0.3056. (d) (1,3), (3,1), (2,4), (4,2), (3,5), (5,3), "
             f"(4,6), (6,4): {fr(8, 36)}&nbsp;=&nbsp;{fr(2, 9)}&nbsp;\u2248&nbsp;0.2222.")
    A("3.5", "The 11 sums are not equally likely. A sum of 7 can happen in 6 ways, but a sum of 2 in only 1 way "
             f"(1,1). The correct probability is {fr(6, 36)}&nbsp;=&nbsp;{fr(1, 6)}&nbsp;\u2248&nbsp;0.1667.")

    # ---------------- Checkpoint 4
    s.extend(ah("Checkpoint 4"))
    A("4.1", "(a) Valid: all between 0 and 1 and the sum is 1. (b) Not valid: the sum is 1.1. (c) Not valid: "
             "\u22120.1 is negative (the sum is 1, but a probability cannot be negative).")
    A("4.2", "(a) Yes: 5 is odd, so they cannot both happen. (b) No: a student can play soccer and the piano. "
             "(c) Yes: a card has only one suit. (d) No: the king of hearts is both.")
    A("4.3", "(a) 1 \u2212 (0.30 + 0.25 + 0.10 + 0.20) = 1 \u2212 0.85 = 0.15. (b) 1 \u2212 0.30 = 0.70. "
             "(c) 0.25 + 0.10 = 0.35.")
    A("4.4", "(a) 1 \u2212 (0.22 + 0.31 + 0.25 + 0.11) = 0.11. (b) 0.31 + 0.25 = 0.56. (c) Grade A, B or C: "
             "0.22 + 0.31 + 0.25 = 0.78. (d) 1 \u2212 0.78 = 0.22 (check: D or F = 0.11 + 0.11 = 0.22).")
    A("4.5", "Playing a sport and being in the band are not mutually exclusive: some students may do both, and "
             "they would be counted twice. We need $P$(sport and band) and must use the general addition rule "
             "(Part 5).")

    # ---------------- Checkpoint 5
    s.extend(ah("Checkpoint 5"))
    A("5.1", "(a) Region 2. (b) Regions 1, 2 and 3. (c) Regions 3 and 4. (d) Region 1.")
    A("5.2", f"(a) {fr(195, 300)}&nbsp;=&nbsp;0.65. (b) {fr(75, 300)}&nbsp;=&nbsp;0.25. (c) $P$(HS) + $P$(no) \u2212 $P(\\mathrm{{HS}} \\cap \\mathrm{{no}})$ = "
             f"{fr(180, 300)} + {fr(105, 300)}&nbsp;\u2212&nbsp;{fr(75, 300)}&nbsp;=&nbsp;{fr(210, 300)}&nbsp;=&nbsp;0.70. Check: the complement "
             f"is middle school and ate breakfast, {fr(90, 300)}&nbsp;=&nbsp;0.30, and 1 \u2212 0.30 = 0.70.")
    A("5.3", "(a) Both 0.1; $A$ only 0.5 \u2212 0.1 = 0.4; $B$ only 0.3 \u2212 0.1 = 0.2; neither "
             "1 \u2212 0.7 = 0.3. (b) 0.5 + 0.3 \u2212 0.1 = 0.7. (c) 0.3. (d) 0.4.",
      figure(F("ans_53"), "Answer to Problem 5.3(a).", width=TEXT_W * 0.32))
    A("5.4", f"13 hearts + 12 face cards \u2212 3 face cards that are hearts (J, Q, K of hearts) = 22. "
             f"$P(\\mathrm{{heart\\ or\\ face\\ card}})$&nbsp;=&nbsp;{fr(22, 52)}&nbsp;=&nbsp;{fr(11, 26)}&nbsp;\u2248&nbsp;0.4231. We subtract because the 3 heart face cards are "
             "counted in both groups.")
    A("5.5", f"(a) 400 \u2212 60 = 340 pay for at least one. 160 + 220 \u2212 340 = 40 pay for both; "
             f"$P$(both)&nbsp;=&nbsp;{fr(40, 400)}&nbsp;=&nbsp;0.10. (b) S only 120, M only 180: {fr(300, 400)}&nbsp;=&nbsp;0.75. (c) See the "
             "table below.",
      table([["", "M yes", "M no", "Total"], ["<b>S yes</b>", "40", "120", "160"],
             ["<b>S no</b>", "180", "60", "240"], ["<b>Total</b>", "220", "180", "400"]],
            col_widths=[70, 60, 60, 60], caption_text="Answer to Problem 5.5(c)", key="t_a55"))

    # ---------------- Checkpoint 6
    s.extend(ah("Checkpoint 6"))
    A("6.1", f"$P(A \\mid B)$&nbsp;=&nbsp;{fr('0.15', '0.5')}&nbsp;=&nbsp;0.3. $P(B \\mid A)$&nbsp;=&nbsp;{fr('0.15', '0.4')}&nbsp;=&nbsp;0.375.")
    A("6.2", f"(a) {fr(90, 120)}&nbsp;=&nbsp;0.75. (b) {fr(105, 180)}&nbsp;\u2248&nbsp;0.5833. (c) {fr(90, 195)}&nbsp;\u2248&nbsp;0.4615. "
             "(d) Middle school students: 75% compared with about 58%.")
    A("6.3", f"(a) Sum 8: (2,6), (3,5), (4,4), (5,3), (6,2). One of the 5 is doubles: {fr(1, 5)}&nbsp;=&nbsp;0.2. "
             f"(b) First die 3: 6 outcomes, and only (3,5) has sum 8: {fr(1, 6)}&nbsp;\u2248&nbsp;0.1667.")
    A("6.4", "(a) $P(A \\mid B) = 0.30$. (b) $P(B \\mid A) = 0.02$. (c) The groups are different. (a) looks only at "
             "accidents, and many of them involve speeding. (b) looks at all speeding drivers, and most of them "
             "do not have an accident.")
    A("6.5", f"(a) {fr(220, 300)}&nbsp;\u2248&nbsp;0.7333. (b) {fr(220, 400)}&nbsp;=&nbsp;0.55. (c) {fr(80, 1600)}&nbsp;=&nbsp;0.05. (d) (a) is "
             "the one the filter needs. No: about 27% of emails with \u201cfree\u201d are not spam, so blocking all "
             "of them would block many good emails.")

    # ---------------- Checkpoint 7
    s.extend(ah("Checkpoint 7"))
    A("7.1", "0.6 \u00d7 0.3 = 0.18.")
    A("7.2", "(a) 0.3 \u00d7 0.4 = 0.12. (b) 0.12 + 0.7 \u00d7 0.1 = 0.12 + 0.07 = 0.19. (c) 0.7 \u00d7 0.9 = 0.63. "
             "(Check: 0.12 + 0.18 + 0.07 + 0.63 = 1.)")
    A("7.3", "(b) 0.55 \u00d7 0.2 + 0.45 \u00d7 0.4 = 0.11 + 0.18 = 0.29. (c) 0.45 \u00d7 0.6 = 0.27.",
      figure(F("ans_74"), "Answer to Problem 7.3(a).", width=TEXT_W * 0.5))
    A("7.4", f"(b) {fr(4, 10)} \u00d7 {fr(3, 9)}&nbsp;=&nbsp;{fr(12, 90)}&nbsp;=&nbsp;{fr(2, 15)}&nbsp;\u2248&nbsp;0.1333. (c) Both green or both "
             f"yellow: {fr(12, 90)} + {fr(6, 10)} \u00d7 {fr(5, 9)}&nbsp;=&nbsp;{fr(12, 90)} + {fr(30, 90)}&nbsp;=&nbsp;{fr(42, 90)}&nbsp;=&nbsp;"
             f"{fr(7, 15)}&nbsp;\u2248&nbsp;0.4667.",
      figure(F("ans_72"), "Answer to Problem 7.4(a).", width=TEXT_W * 0.5))
    A("7.5", f"(a) {fr(13, 52)} \u00d7 {fr(12, 51)} \u00d7 {fr(11, 50)}&nbsp;=&nbsp;{fr(1716, 132600)}&nbsp;\u2248&nbsp;0.0129. "
             f"(b) 39 cards are not hearts: {fr(39, 52)} \u00d7 {fr(38, 51)} \u00d7 {fr(37, 50)}&nbsp;=&nbsp;"
             f"{fr(54834, 132600)}&nbsp;\u2248&nbsp;0.4135.")

    # ---------------- Checkpoint 8
    s.extend(ah("Checkpoint 8"))
    A("8.1", "(a) Yes: the coin has no memory. (b) No: if the first card is an ace, only 3 aces are left in 51 cards, "
             f"so $P(B \\mid A)$&nbsp;=&nbsp;{fr(3, 51)}, not {fr(4, 52)}. (c) No: tall people are more likely to weigh more, "
             "so knowing $A$ changes the probability of $B$. (d) No: they are mutually exclusive. If Ana wins, "
             "$P$(Ben wins) becomes 0.")
    A("8.2", "(a) 0.3 \u00d7 0.6 = 0.18. (b) 0.3 + 0.6 \u2212 0.18 = 0.72.")
    A("8.3", "(a) $0.45^3$ = 0.091125 \u2248 0.0911. (b) Not O, not O, O: 0.55 \u00d7 0.55 \u00d7 0.45 = 0.136125 "
             "\u2248 0.1361.")
    A("8.4", f"(a) $P$(cat)&nbsp;=&nbsp;{fr(85, 250)}&nbsp;=&nbsp;0.34; $P$(cat | under 40)&nbsp;=&nbsp;{fr(40, 100)}&nbsp;=&nbsp;0.40. (b) Not "
             f"independent: 0.40 is not 0.34. (Also $P(\\mathrm{{cat}} \\mid \\mathrm{{40\\ or\\ older}})$&nbsp;=&nbsp;{fr(45, 150)}&nbsp;=&nbsp;0.30.) Younger "
             "customers are more likely to prefer cats.")
    A("8.5", "(a) 0.4 \u00d7 0.5 = 0.2 = $P(A \\cap B)$, so <b>independent</b>; not mutually exclusive because "
             "$P(A \\cap B) \\neq 0$. (b) $P(C \\cap D) = 0$, so <b>mutually exclusive</b>; not independent because "
             "0.3 \u00d7 0.2 = 0.06 is not 0.")

    # ---------------- Checkpoint 9
    s.extend(ah("Checkpoint 9"))
    A("9.1", f"1&nbsp;\u2212&nbsp;$\\left(\\dfrac{{5}}{{6}}\\right)^4$ = 1 \u2212 {fr(625, 1296)}&nbsp;=&nbsp;{fr(671, 1296)} "
             "\u2248 0.5177.")
    A("9.2", f"(a) $0.8^8$ \u2248 0.1678. (b) 1 \u2212 0.1678 = 0.8322. (c) The simulation gave "
             f"{fr(sim_cp24()[1], 100)}&nbsp;=&nbsp;{sim_cp24()[1] / 100:.2f}, close to the exact 0.1678.")
    A("9.3", f"(a) A probability cannot be more than 1. The events are not mutually exclusive, so we cannot add. "
             f"Correct: 1&nbsp;\u2212&nbsp;$P$(TTT) = 1 \u2212 {fr(1, 8)}&nbsp;=&nbsp;{fr(7, 8)}&nbsp;=&nbsp;0.875. (b) We need "
             "$\\left(\\dfrac{5}{6}\\right)^n < 0.1$. $\\left(\\dfrac{5}{6}\\right)^{12}$ \u2248 0.1122 and "
             "$\\left(\\dfrac{5}{6}\\right)^{13}$ \u2248 0.0935, so <b>13 rolls</b>.")
    A("9.4", f"$P(\\mathrm{{card}} \\mid \\mathrm{{over}})$&nbsp;=&nbsp;{fr('0.30', '0.40')}&nbsp;=&nbsp;0.75.")
    A("9.5", f"(b) 0.2 \u00d7 0.9 + 0.8 \u00d7 0.05 = 0.18 + 0.04 = 0.22. (c) {fr('0.18', '0.22')}&nbsp;\u2248&nbsp;0.8182. "
             f"(d) Not flagged: 0.02 + 0.76 = 0.78. {fr('0.02', '0.78')}&nbsp;\u2248&nbsp;0.0256.",
      figure(F("ans_95"), "Answer to Problem 9.5(a).", width=TEXT_W * 0.55))

    # ---------------- Mixed
    s.extend(ah("Mixed Practice"))
    A("M1", "<b>C.</b> A probability is a long-run proportion. It does not predict a short run (A) or a single "
            "flight (B), and past flights do not change it (D).")
    A("M2", "<b>B.</b>")
    A("M3", "<b>D.</b> Mutually exclusive, so add: 0.3 + 0.4 = 0.70.")
    A("M4", "<b>B.</b> $P(A \\cap B)$ = 0.3 \u00d7 0.4 = 0.12, so $P(A \\cup B)$ = 0.3 + 0.4 \u2212 0.12 = 0.58.")
    A("M5", f"<b>D.</b> Use only the trip B column: {fr(30, 50)}&nbsp;=&nbsp;0.60.")
    AS("M6", f"(a) Both 5, Spanish only 13, French only 7, neither 30 \u2212 25 = 5. (b) {fr(5, 30)}&nbsp;=&nbsp;{fr(1, 6)} "
            f"\u2248 0.1667. (c) {fr(5, 18)}&nbsp;\u2248&nbsp;0.2778. (d) Not independent: $P(\\mathrm{{French}})$&nbsp;=&nbsp;{fr(12, 30)}&nbsp;=&nbsp;0.4, "
            "but $P$(French | Spanish) \u2248 0.2778.",
      figure(F("ans_m6"), "Answer to Problem M6(a).", width=TEXT_W * 0.3), TEXT_W * 0.66)
    A("M7", f"At least one 4: 6 + 6 \u2212 1 = 11 outcomes. Of these, (3,4) and (4,3) have sum 7: {fr(2, 11)} "
            "\u2248 0.1818.")
    fam, sizes, n3, used = m8()
    fam_txt = ", ".join(digits(f) for f in fam)
    A("M8", f"(a) Read one digit at a time; stop a family at the first girl or after 3 children: {fam_txt}. "
            f"{n3} of the 15 families have 3 children, so the estimate is {fr(n3, 15)}&nbsp;=&nbsp;{n3 / 15:.1f}. "
            f"(b) The couple has 3 children exactly when the first two are boys: {fr(1, 2)} \u00d7 {fr(1, 2)}&nbsp;=&nbsp;"
            f"{fr(1, 4)}&nbsp;=&nbsp;0.25.")
    A("M9", "(a) 0.6 + 0.25 \u2212 0.7 = 0.15. (b) 0.6 \u00d7 0.25 = 0.15 = $P(A \\cap B)$, so independent. Not "
            "mutually exclusive, since $P(A \\cap B)$ = 0.15, not 0.")
    A("M10", f"(a) {fr(460, 800)}&nbsp;=&nbsp;0.575. (b) {fr(70, 200)}&nbsp;=&nbsp;0.35. (c) Not independent: $P$(supports) = 0.575 "
             f"but $P$(supports | rural) = 0.35 (and $P$(supports | city)&nbsp;=&nbsp;{fr(210, 300)}&nbsp;=&nbsp;0.70). Support depends "
             f"on the area. (d) Without replacement: {fr(460, 800)} \u00d7 {fr(459, 799)}&nbsp;\u2248&nbsp;0.3303.")
    A("M11", f"(a) 0.6 \u00d7 0.03 + 0.4 \u00d7 0.05 = 0.018 + 0.020 = 0.038. (b) {fr('0.020', '0.038')}&nbsp;\u2248&nbsp;"
             "0.5263. (c) $P$(not defective) = 0.962, so 1&nbsp;\u2212&nbsp;$0.962^4$ \u2248 1 \u2212 0.8564 = 0.1436.",
      figure(F("ans_m11"), "Answer to Problem M11(a).", width=TEXT_W * 0.58))
    A("M12", f"(a) Sum 7: 6 outcomes; sum 11: (5,6), (6,5). {fr(8, 36)}&nbsp;=&nbsp;{fr(2, 9)}&nbsp;\u2248&nbsp;0.2222. "
             f"(b) $P$(lose a game)&nbsp;=&nbsp;{fr(7, 9)}. "
             "$1 - \\left(\\dfrac{7}{9}\\right)^3 = 1 - \\dfrac{343}{729} = \\dfrac{386}{729} \\approx 0.5295$. (c) No. 50 sets is a small number of trials, so the "
             f"estimate {fr(30, 50)}&nbsp;=&nbsp;0.60 can easily be this far from 0.53 by chance. By the law of large numbers, "
             "many more simulated sets would give a proportion close to 0.5295.")
    return s
