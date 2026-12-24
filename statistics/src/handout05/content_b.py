"""Parts 4-7 of Statistics Handout 5."""
from content_a import *


# ------------------------------------------------------------------ Part 4
def part4():
    s = part_head("p4", "Part 4. Basic Probability Rules")
    s += [P("Every probability model must follow a few simple rules. They come straight from the idea of "
            "probability as a long-run proportion."),
          box("Basic probability rules", [
              "<b>Rule 1.</b> For any event $A$, $0 \\leq P(A) \\leq 1$.",
              "<b>Rule 2.</b> The probabilities of all the outcomes in the sample space add up to 1: $P(S) = 1$.",
              "<b>Rule 3 (complement rule).</b> The <b>complement</b> of $A$, written $A^C$, is the event that $A$ "
              "does <b>not</b> happen. Then $P(A^C) = 1 - P(A)$.",
              "<b>Rule 4 (addition rule for mutually exclusive events).</b> Two events are <b>mutually exclusive</b> "
              "(also called <b>disjoint</b>) if they have no outcomes in common, so they cannot both happen. Then "
              "$P(A \\mathrm{\\ or\\ } B) = P(A) + P(B)$."], "key"),
          figure(F("venn_comp_disj"), "Venn diagrams. Left: the event $A$ and its complement $A^C$ fill the whole "
                 "sample space $S$. Right: two mutually exclusive events do not overlap.", width=TEXT_W * 0.84,
                 key="f_compdisj"),
          P("A picture like Figure [[f_compdisj]] is called a <b>Venn diagram</b>. The rectangle is the sample space "
            "and each circle is an event. The complement rule is very useful: when an event is hard to count "
            "directly, its complement is often easy.")]
    s += example("4.1", "Checking a probability model", [
        "Blood type in a large population follows this model."], [
        table([["Blood type", "O", "A", "B", "AB"], ["Probability", "0.45", "0.40", "0.11", "0.04"]],
              col_widths=[100, 60, 60, 60, 60], caption_text=None),
        P("(a) Is this a valid probability model? (b) Find $P$(not type O). (c) Find $P$(type A or type B)."),
        labeled("(a)", "Every probability is between 0 and 1, and 0.45 + 0.40 + 0.11 + 0.04 = 1. <b>Yes</b>, it is "
                "valid."),
        labeled("(b)", "Complement rule: $P$(not O) = 1 \u2212 0.45 = <b>0.55</b>."),
        labeled("(c)", "A person has only one blood type, so \u201ctype A\u201d and \u201ctype B\u201d are mutually "
                "exclusive. So $P(\\mathrm{type\\ A\\ or\\ type\\ B}) = 0.40 + 0.11 = \\mathbf{0.51}$.")])
    s += example("4.2", "Finding a missing probability", [
        "Choose a household in a town at random and count its cars. One probability is missing."], [
        table([["Number of cars", "0", "1", "2", "3", "4 or more"],
               ["Probability", "0.08", "0.33", "0.37", "?", "0.07"]],
              col_widths=[100, 55, 55, 55, 55, 70], caption_text=None),
        P("(a) Find $P$(3 cars). (b) Find $P$(at least one car). (c) Find $P$(more than 2 cars)."),
        labeled("(a)", "The probabilities add to 1: 0.08 + 0.33 + 0.37 + 0.07 = 0.85, so $P$(3) = 1 \u2212 0.85 = "
                "<b>0.15</b>."),
        labeled("(b)", "\u201cAt least one\u201d is the complement of \u201cnone.\u201d $P$(at least one) = "
                "1 \u2212 0.08 = <b>0.92</b>."),
        labeled("(c)", "More than 2 means 3 or 4 or more (mutually exclusive): 0.15 + 0.07 = <b>0.22</b>.")])
    s += [box("A standard deck of cards", [
        "Some problems use a standard deck of 52 playing cards. There are 4 <b>suits</b> (hearts and diamonds are "
        "red; clubs and spades are black) with 13 cards in each suit: A (ace), 2, 3, 4, 5, 6, 7, 8, 9, 10, J (jack), "
        "Q (queen) and K (king). The jack, queen and king are called <b>face cards</b>, so there are 12 face cards. "
        "\u201cDraw a card at random\u201d means all 52 cards are equally likely."], "note")]
    s += checkpoint(4, [
        ("4.1", "Is each a valid probability model? If not, explain why.",
         ["Outcomes W, X, Y, Z with probabilities 0.2, 0.3, 0.4, 0.1.",
          "Outcomes W, X, Y, Z with probabilities 0.3, 0.3, 0.3, 0.2.",
          "Outcomes X, Y, Z with probabilities 0.5, 0.6, \u22120.1."]),
        ("4.2", "Are the two events mutually exclusive? Answer yes or no and explain.",
         ["Roll a die. $A$: the number is even. $B$: the number is 5.",
          "Choose a student at random. $A$: plays soccer. $B$: plays the piano.",
          "Draw one card from a standard deck (see the box above). $A$: a heart. $B$: a spade.",
          "Draw one card. $A$: a heart. $B$: a king."]),
        ("4.3", "A random customer at an ice cream shop chooses one flavor.",
         ["Find the missing probability for mint.", "Find $P$(not vanilla).",
          "Find $P$(chocolate or strawberry)."], (),
         [table([["Flavor", "Vanilla", "Chocolate", "Strawberry", "Mint", "Other"],
                 ["Probability", "0.30", "0.25", "0.10", "?", "0.20"]],
                col_widths=[80, 62, 66, 70, 50, 50], caption_text=None)]),
        ("4.4", "Final grades in a large course are A, B, C, D or F. For a student chosen at random, "
                "$P(\\mathrm{grade\\ A}) = 0.22$, $P(\\mathrm{grade\\ B}) = 0.31$, $P(\\mathrm{grade\\ C}) = 0.25$ and "
                "$P(\\mathrm{grade\\ D}) = 0.11$.",
         ["Find $P$(grade F).", "Find $P$(grade B or grade C).", "Find $P$(grade is C or better).",
          "Use the complement rule and (c) to find $P$(grade is lower than C)."]),
        ("4.5", "At a school, $P$(a random student plays a sport) = 0.45 and $P$(a random student is in the band) = "
                "0.30. A friend says, \u201cso $P$(sport or band) = 0.45 + 0.30 = 0.75.\u201d Explain why this may be "
                "wrong. What else do we need to know?")])
    return s


# ------------------------------------------------------------------ Part 5
def part5():
    s = part_head("p5", "Part 5. Two-Way Tables, Venn Diagrams and the General Addition Rule")
    s += [sec("5.1 \u201cAnd\u201d and \u201cor\u201d"),
          *bullets(["$A \\cap B$ (read \u201c$A$ and $B$\u201d, the <b>intersection</b>) is the event that "
                    "<b>both</b> $A$ and $B$ happen.",
                    "$A \\cup B$ (read \u201c$A$ or $B$\u201d, the <b>union</b>) is the event that $A$ happens, or "
                    "$B$ happens, or <b>both</b> happen. In statistics, \u201cor\u201d always includes \u201cboth.\u201d So the $P(A \\mathrm{\\ or\\ } B)$ of Part 4 "
                    "is written $P(A \\cup B)$ from now on."]),
          figure(F("venn_union_inter"), "Left: $A \\cap B$ is the overlap. Middle: $A \\cup B$ is everything inside "
                 "either circle. Right: if we add $P(A)$ and $P(B)$, the overlap is counted twice.",
                 width=TEXT_W * 0.72, key="f_ui"),
          sec("5.2 The general addition rule"),
          P("When $A$ and $B$ can happen together, adding $P(A)$ and $P(B)$ counts the overlap twice (Figure "
            "[[f_ui]], right). So we subtract it once:"),
          box("General addition rule", [
              "For any two events $A$ and $B$:",
              disp("P(A \\cup B) = P(A) + P(B) - P(A \\cap B)", size=12),
              "If $A$ and $B$ are mutually exclusive, then $P(A \\cap B) = 0$, and this becomes Rule 4."], "key")]
    s += [P("A Venn diagram is a good way to organize the probabilities of two events. Write the probability "
            "(or count) of each of the four regions: $A$ only, both, $B$ only, and neither. Always fill in the <b>overlap first</b>.")]
    s += example("5.1", "Filling in a Venn diagram", [
        "In a town, 38% of households have a dog, 25% have a cat, and 10% have both. Choose a household at random. "
        "Find (a) $P$(dog or cat), (b) $P$(dog but no cat), (c) $P$(exactly one of the two), (d) $P$(neither)."], [
        side([labeled("Step 1:", "Overlap: dog and cat = 0.10."),
              labeled("Step 2:", "Dog only = 0.38 \u2212 0.10 = 0.28. Cat only = 0.25 \u2212 0.10 = 0.15."),
              labeled("Step 3:", "Neither = 1 \u2212 (0.28 + 0.10 + 0.15) = 0.47. See Figure [[f_pets]]."),
              labeled("(a)", "0.38 + 0.25 \u2212 0.10 = <b>0.53</b> (or 0.28 + 0.10 + 0.15)."),
              labeled("(b)", "Dog only = <b>0.28</b>."),
              labeled("(c)", "Dog only or cat only = 0.28 + 0.15 = <b>0.43</b>."),
              labeled("(d)", "<b>0.47</b> = 1 \u2212 0.53.")],
             [figure(F("venn_pets"), "Venn diagram for Example 5.1.", width=TEXT_W * 0.3, key="f_pets")],
             TEXT_W * 0.68)])
    s += [sec("5.3 Probabilities from a two-way table"),
          P("In Handout 3 we described categorical data with two-way tables. If we choose one individual <b>at "
            "random</b> from the group in a table, every individual is equally likely, so each probability is a "
            "count divided by the grand total.")]
    rows = [["", "Has a job", "No job", "Total"],
            ["<b>Plays a sport</b>", "18", "62", "80"],
            ["<b>No sport</b>", "32", "88", "120"],
            ["<b>Total</b>", "50", "150", "200"]]
    s += example("5.2", "Probabilities from a two-way table", [
        side([P("A survey asked 200 students at a school whether they play a sport and whether they have a "
                "part-time job. Choose one of these students at random. Let $S$ = plays a sport and $J$ = has a job.",
                step),
              P("Find (a) $P(S)$, (b) $P(J)$, (c) $P(S \\cap J)$, (d) $P(S \\cup J)$, (e) $P$(neither).", step)],
             [table(rows, col_widths=[85, 58, 55, 50], caption_text="Sport and job for 200 students", key="t_sj")],
             TEXT_W - 252)], [
        labeled("(a)", f"$P(S)$ = {fr(80, 200)} = 0.40.  &nbsp;&nbsp;<b>(b)</b>&nbsp; $P(J)$ = {fr(50, 200)} = 0.25."),
        labeled("(c)", f"Both a sport and a job: the cell in row 1, column 1. $P(S \\cap J)$ = {fr(18, 200)} = 0.09."),
        labeled("(d)", "General addition rule: $P(S \\cup J)$ = 0.40 + 0.25 \u2212 0.09 = <b>0.56</b>. "
                "Check: 18 + 62 + 32 = 112 students, and $\\dfrac{112}{200} = 0.56$."),
        labeled("(e)", f"Neither = no sport and no job: {fr(88, 200)} = 0.44. This is the complement of (d): "
                "1 \u2212 0.56 = 0.44.")])
    s += checkpoint(5, [
        ("5.1", "Use the Venn diagram. Which numbered region or regions make up each event?", (), (),
         [side([RP(f"({l})&nbsp;&nbsp;{t}", part) for l, t in zip("abcd", ["$A \\cap B$", "$A \\cup B$", "$A^C$",
                                                                          "$A$ but not $B$"])],
               [figure(F("venn_numbered"), "Venn diagram for Problem 5.1.", width=TEXT_W * 0.33)], TEXT_W * 0.55)]),
        ("5.2", "300 students were asked whether they ate breakfast today. Choose one of them at random.",
         ["Find $P$(ate breakfast).", "Find $P$(high school and did not eat breakfast).",
          "Find $P$(high school or did not eat breakfast). Check your answer with the complement."], (),
         [table([["", "Ate breakfast", "Did not", "Total"], ["<b>Middle school</b>", "90", "30", "120"],
                 ["<b>High school</b>", "105", "75", "180"], ["<b>Total</b>", "195", "105", "300"]],
                col_widths=[110, 90, 80, 70], caption_text="Breakfast survey", key="t_bf")]),
        ("5.3", "Events $A$ and $B$ have $P(A) = 0.5$, $P(B) = 0.3$ and $P(A \\cap B) = 0.1$.",
         ["Draw a Venn diagram and write the probability of each of the four regions.",
          "Find $P(A \\cup B)$.", "Find $P$(neither $A$ nor $B$).", "Find $P$($A$ but not $B$)."]),
        ("5.4", "Draw one card at random from a standard deck. Find $P$(heart or face card). Explain why you must "
                "subtract something."),
        ("5.5", "Of 400 adults in a survey, 160 pay for streaming service S, 220 pay for service M, and 60 pay for "
                "neither. Choose one of the adults at random.",
         ["How many pay for both? Find $P$(both).", "Find $P$(exactly one of the two services).",
          "Make a two-way table (S: yes/no, M: yes/no) with all the counts."])])
    return s


# ------------------------------------------------------------------ Part 6
def part6():
    s = part_head("p6", "Part 6. Conditional Probability")
    s += [sec("6.1 What \u201cgiven\u201d means"),
          P("Sometimes we already know that one event has happened, and we want the probability of another event. "
            "The probability that $A$ happens <b>given</b> that $B$ has happened is called a <b>conditional "
            "probability</b>. It is written $P(A \\mid B)$ and read \u201cthe probability of $A$ given $B$.\u201d "
            "The vertical bar means \u201cgiven.\u201d"),
          P("In a two-way table, \u201cgiven $B$\u201d means: <b>look only at the row or column for $B$</b>. That "
            "row or column becomes the new whole."),
          figure(F("cond_restrict"), "Given that the student plays a sport, we use only the 80 students in that row.",
                 width=TEXT_W * 0.74, key="f_cond"),
          sec("6.2 The formula"),
          P("Dividing the count 18 by 80 is the same as dividing the probability $\\dfrac{18}{200}$ by the "
            "probability $\\dfrac{80}{200}$. This gives a formula that works for any events:"),
          box("Conditional probability", [
              disp("P(A \\mid B) = \\dfrac{P(A \\cap B)}{P(B)}", size=13),
              "This needs $P(B) > 0$. In words: of the times that $B$ happens, what proportion also has $A$?",
              "<b>Order matters.</b> $P(A \\mid B)$ and $P(B \\mid A)$ are usually different numbers. The event "
              "after the bar is the one we know happened; its probability goes in the denominator."], "key")]
    s += example("6.1", "Conditional probability from a two-way table", [
        "Use Table [[t_sj]] (sport and job). Choose one of the 200 students at random. Find (a) "
        "$P(J \\mid S)$, (b) $P(S \\mid J)$, (c) $P(J \\mid S^C)$. (d) Compare (a) and (c)."], [
        labeled("(a)", f"Given a sport: use the Sport row (80 students). 18 of them have a job. "
                f"$P(J \\mid S)$ = {fr(18, 80)} = 0.225."),
        labeled("(b)", f"Given a job: use the Job column (50 students). 18 of them play a sport. "
                f"$P(S \\mid J)$ = {fr(18, 50)} = 0.36. Not the same as (a)!"),
        labeled("(c)", f"Given no sport: use the No sport row (120 students). $P(J \\mid S^C)$ = {fr(32, 120)} "
                "\u2248 0.2667."),
        labeled("(d)", "About 22.5% of the athletes have a job, compared with about 26.7% of the non-athletes. In "
                "this group, students who play a sport are a little less likely to have a job.")])
    s += example("6.2", "Using the formula", [
        "Use Example 5.1: $P$(dog) = 0.38, $P$(cat) = 0.25, $P(\\mathrm{dog} \\cap \\mathrm{cat}) = 0.10$. Find (a) $P$(cat | dog) and "
        "(b) $P$(dog | cat)."], [
        labeled("(a)", "$P(\\mathrm{cat} \\mid \\mathrm{dog}) = \\dfrac{P(\\mathrm{dog} \\cap \\mathrm{cat})}"
                "{P(\\mathrm{dog})} = \\dfrac{0.10}{0.38}$ \u2248 <b>0.2632</b>. About 26% of dog households also "
                "have a cat."),
        labeled("(b)", "$P(\\mathrm{dog} \\mid \\mathrm{cat}) = \\dfrac{0.10}{0.25}$ = <b>0.40</b>. 40% of cat "
                "households also have a dog.")])
    s += checkpoint(6, [
        ("6.1", "$P(A) = 0.4$, $P(B) = 0.5$ and $P(A \\cap B) = 0.15$. Find $P(A \\mid B)$ and $P(B \\mid A)$."),
        ("6.2", "Use Table [[t_bf]] (breakfast survey). Choose one of the 300 students at random.",
         ["Find $P$(ate breakfast | middle school).", "Find $P$(ate breakfast | high school).",
          "Find $P$(middle school | ate breakfast).",
          "Which group is more likely to eat breakfast? Use (a) and (b)."]),
        ("6.3", "Roll two fair dice (Figure [[f_dice]]).",
         ["Given that the sum is 8, find the probability of doubles.",
          "Given that the first die shows 3, find the probability that the sum is 8."]),
        ("6.4", "Choose a driver at random. Let $A$ = the driver was speeding and $B$ = the driver was in an accident. "
                "Write each statement with probability symbols.",
         ["Of drivers who were in an accident, 30% were speeding.",
          "Of drivers who were speeding, 2% were in an accident.",
          "Explain in words why the two probabilities can be so different."]),
        ("6.5", "An email service looked at 2,000 emails. Choose one of them at random.",
         ["Find $P$(spam | contains \u201cfree\u201d).", "Find $P$(contains \u201cfree\u201d | spam).",
          "Find $P$(contains \u201cfree\u201d | not spam).",
          "A spam filter sees the word \u201cfree.\u201d Which probability above tells the filter how likely the email "
          "is to be spam? Should the filter block every email with \u201cfree\u201d? Explain."], (),
         [table([["", "Contains \u201cfree\u201d", "Does not", "Total"], ["<b>Spam</b>", "220", "180", "400"],
                 ["<b>Not spam</b>", "80", "1,520", "1,600"], ["<b>Total</b>", "300", "1,700", "2,000"]],
                col_widths=[90, 100, 80, 70], caption_text="Emails", key="t_spam")])])
    return s


# ------------------------------------------------------------------ Part 7
def part7():
    s = part_head("p7", "Part 7. The General Multiplication Rule and Tree Diagrams")
    s += [sec("7.1 The general multiplication rule"),
          KeepTogether(flat([P("Multiply both sides of the conditional probability formula by $P(A)$ (with the letters "
                          "swapped) and we get a rule for \u201cand\u201d:"),
          box("General multiplication rule", [
              disp("P(A \\cap B) = P(A) \\times P(B \\mid A)", size=12),
              "In words: the probability that $A$ happens and then $B$ happens is the probability of $A$ times the "
              "probability of $B$ <b>given</b> that $A$ has happened."], "key")])),
          sec("7.2 Tree diagrams"),
          P("A <b>tree diagram</b> shows a chance process that happens in stages. Each branch is labeled with its "
            "probability. Branches after the first stage carry <b>conditional</b> probabilities."),
          *bullets(["The branches leaving any point add up to 1.",
                    "<b>Multiply</b> along a path to get the probability of that whole path "
                    "(the multiplication rule).",
                    "<b>Add</b> the paths that make up an event (the paths are mutually exclusive).",
                    "All the path probabilities together add up to 1. Use this to check your work."]),
          P("When we draw objects <b>without replacement</b>, the second draw depends on the first: the counts "
            "change after each draw.")]
    s += example("7.1", "Drawing without replacement", [
        "A bag holds 5 red and 3 blue marbles. Draw two marbles at random, one after the other, without putting the "
        "first one back. Find (a) $P$(both red) and (b) $P$(one red and one blue)."], [
        figure(F("tree_marbles"), "Tree diagram for Example 7.1. After a red marble is drawn, 4 red and 3 blue "
               "remain.", width=TEXT_W * 0.64, key="f_marb"),
        labeled("(a)", f"First red: {fr(5, 8)}. Given that, second red: {fr(4, 7)}. "
                f"$P$(both red) = {fr(5, 8)} \u00d7 {fr(4, 7)} = {fr(20, 56)} = {fr(5, 14)} \u2248 0.3571."),
        labeled("(b)", f"Two paths: red then blue, or blue then red. {fr(15, 56)} + {fr(15, 56)} = {fr(30, 56)} = "
                f"{fr(15, 28)} \u2248 0.5357."),
        labeled("Check:", f"{fr(20, 56)} + {fr(15, 56)} + {fr(15, 56)} + {fr(6, 56)} = {fr(56, 56)} = 1.")],
        max_blank=330)
    s += example("7.2", "A tree diagram in context", [
        "At a store, 40% of customers pay with cash and 60% pay by card. Of the cash customers, 25% spend more than "
        "\\$50. Of the card customers, 50% spend more than \\$50. Find (a) $P$(card and over \\$50) and "
        "(b) $P$(a random customer spends over \\$50)."], [
        figure(F("tree_store"), "Tree diagram for Example 7.2. The two paths that end in \u201cover \\$50\u201d are "
               "in orange.", width=TEXT_W * 0.64, key="f_store"),
        labeled("(a)", "$P(\\mathrm{card} \\cap \\mathrm{over}) = P(\\mathrm{card}) \\times "
                "P(\\mathrm{over} \\mid \\mathrm{card})$ = 0.60 \u00d7 0.50 = <b>0.30</b>."),
        labeled("(b)", "Add the two \u201cover \\$50\u201d paths: 0.40 \u00d7 0.25 + 0.60 \u00d7 0.50 = 0.10 + 0.30 "
                "= <b>0.40</b>."),
        labeled("Check:", "The four paths add to 1: 0.10 + 0.30 + 0.30 + 0.30 = 1.")], max_blank=330)
    s += checkpoint(7, [
        ("7.1", "$P(A) = 0.6$ and $P(B \\mid A) = 0.3$. Find $P(A \\cap B)$."),
        ("7.2", "The tree shows whether it rains on a school day and whether a student's bus is late.", (), (),
         [side([RP(f"({l})&nbsp;&nbsp;{t}", part) for l, t in zip("abc", ["Find $P$(rain and late).",
                                                                         "Find $P$(the bus is late).",
                                                                         "Find $P$(no rain and on time)."])],
               [figure(F("tree_rain"), "Tree diagram for Problem 7.2.", width=TEXT_W * 0.5)], TEXT_W * 0.48)]),
        ("7.3", "In a club, 55% of the members are juniors and 45% are seniors. 20% of the juniors and 40% of the "
                "seniors have a car. Choose a member at random.",
         ["Draw a tree diagram.", "Find $P$(the member has a car).", "Find $P$(senior and no car)."]),
        ("7.4", "A bag has 4 green and 6 yellow candies. You take two at random without replacement.",
         ["Draw a tree diagram with all branch probabilities.", "Find $P$(both green).",
          "Find $P$(both the same color)."]),
        ("7.5", "Deal 3 cards at random from a standard deck, without replacement.",
         ["Find $P$(all three are hearts).", "Find $P$(none of the three is a heart)."])])
    return s
