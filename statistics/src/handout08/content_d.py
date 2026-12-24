"""Mixed practice, summary and answers for Statistics Handout 8."""
from content_c import *
from reportlab.platypus import KeepTogether, Indenter, Table, TableStyle, Spacer


def mcq(opts, cols=1):
    st = ParagraphStyle("mcq", parent=part, spaceAfter=1.5)
    if cols == 1:
        return [RP(f"({l})&nbsp;&nbsp;{o}", st) for l, o in zip("ABCDE", opts)]
    cst = ParagraphStyle("mcqc", parent=st, leftIndent=0, firstLineIndent=0, spaceAfter=0)
    cells = [RP(f"({l})&nbsp;&nbsp;{o}", cst) for l, o in zip("ABCDE", opts)]
    rows = [cells[i:i + cols] for i in range(0, len(cells), cols)]
    rows[-1] += [""] * (cols - len(rows[-1]))
    ind = part.leftIndent + part.firstLineIndent
    cw = (TEXT_W - ind) / cols
    t = Table(rows, colWidths=[cw] * cols, hAlign="LEFT")
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 4), ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 3.5)]))
    return [Indenter(left=ind), t, Indenter(left=-ind), Spacer(1, 1.5)]


# ------------------------------------------------------------------ Mixed practice
def mixed():
    s = [CondPageBreak(200), Marker("mx"), Paragraph("Mixed Practice", h_part),
         P("These problems mix the ideas of the whole handout and go from easier to harder. M1 to M6 are "
           "multiple-choice questions like those on an exam. M7 to M12 are written like free-response questions: "
           "use the four steps (State, Plan, Do, Conclude), check the conditions, show your work and answer in "
           "context.")]
    probs = [
        ("M1", "A 95% confidence interval for a proportion $p$ is (0.41, 0.49). What does \u201c95% "
               "confidence\u201d mean?", (),
         mcq(["There is a 95% probability that $p$ is between 0.41 and 0.49.",
              "95% of the people in the sample gave answers between 0.41 and 0.49.",
              "If we took many random samples of the same size and made an interval from each, about 95% of the "
              "intervals would capture $p$.",
              "95% of all possible sample proportions are between 0.41 and 0.49.",
              "The true proportion is 0.45 with probability 0.95."])),
        ("M2", "A 95% confidence interval for $p$ is based on a random sample of 500 people. Which change would make "
               "the margin of error smaller?", (),
         mcq(["Use 99% confidence instead of 95%.", "Use a random sample of 200 instead of 500.",
              "Use a sample of 500 volunteers instead.", "Use $z^*$ = 2.576 instead of 1.960.",
              "Use a random sample of 1,000 instead of 500."], cols=2)),
        ("M3", "What is the smallest sample size that guarantees a margin of error of at most 0.05 at 95% confidence "
               "when there is no guess for $p$?", (),
         mcq(["20", "196", "384", "385", "1,537"], cols=5)),
        ("M4", "A test of $H_0$: $p$ = 0.4 against $H_a$: $p$ > 0.4 gives the test statistic $z$ = 1.2. What is "
               "the P-value?", (),
         mcq(["0.1151", "0.2302", "0.3849", "0.8849", "1.2"], cols=5)),
        ("M5", "A city tests $H_0$: $p$ = 0.10 against $H_a$: $p$ > 0.10, where $p$ is the proportion of all its "
               "streetlights that are broken. Which describes a Type II error?", (),
         mcq(["The city finds convincing evidence that more than 10% are broken, when really 10% are broken.",
              "The city finds convincing evidence that more than 10% are broken, when really more than 10% are "
              "broken.",
              "The city does not find convincing evidence that more than 10% are broken, when really 10% are "
              "broken.",
              "The city does not find convincing evidence that more than 10% are broken, when really more than "
              "10% are broken.",
              "The city concludes that exactly 10% of the streetlights are broken."])),
        ("M6", "In a random sample of 100 people from one city, 30 have a trait. In a random sample of 200 people "
               "from another city, 45 have the trait. What pooled proportion $\\hat{p}_C$ is used in a two-sample "
               "z-test?", (),
         mcq(["0.225", "0.25", "0.2625", "0.30", "0.525"], cols=5)),
        ("M7", "In a random sample of 1,200 adults in a large country, 636 say they exercise at least three times a "
               "week.",
         ["Construct and interpret a 95% confidence interval for the proportion of all adults in the country who "
          "exercise at least three times a week.",
          "Does the interval give convincing evidence that a majority of adults exercise this often? Explain.",
          "A researcher wants a new survey with a margin of error of at most 0.02 at 95% confidence. How large a "
          "sample is needed if she uses this survey\u2019s result as a guess? If she uses no guess?"]),
        ("M8", "A gym says that 40% of its 2,000 members come at least three times a week. The manager thinks the "
               "true proportion is lower. In a random sample of 120 members, 36 come at least three times a week.",
         ["Do the data give convincing evidence at the $\\alpha$ = 0.05 level that fewer than 40% of members come "
          "at least three times a week? Use the four steps.",
          "Interpret the P-value in context.",
          "Which type of error could the manager have made? Describe it in context."]),
        ("M9", "Some years ago, 22% of the households in a large town had a pet cat. In a new random sample of 250 "
               "households, 44 have a pet cat.",
         ["Is there convincing evidence at the $\\alpha$ = 0.05 level that the proportion of households with a pet "
          "cat has changed? Use the four steps.",
          "Construct a 95% confidence interval for the current proportion. Is it consistent with your answer to "
          "(a)? Explain."]),
        ("M10", "A doctor randomly assigns 200 patients with a knee injury to a new exercise program or the standard "
                "program, 100 in each. After 8 weeks, 82 patients in the new program and 70 in the standard program "
                "have recovered.",
         ["Construct a 95% confidence interval for the difference in the true recovery rates (new minus "
          "standard).",
          "Does the interval give convincing evidence that the new program works better? Can we say the program "
          "causes the improvement? Explain.",
          "The doctor says, \u201cThe new program raises the recovery rate by 12 percentage points.\u201d Comment."]),
        ("M11", "In a random sample of 400 adults in City A, 88 ride a bus every day. In a random sample of 500 adults "
                "in City B, 85 do.",
         ["Do the data give convincing evidence at the $\\alpha$ = 0.05 level that the proportions of all adults "
          "who ride a bus every day are different in the two cities? Use the four steps.",
          "Would the conclusion be different at $\\alpha$ = 0.10? Explain.",
          "Which type of error could you have made in (a)? Describe it in context."]),
        ("M12", "A researcher will test $H_0$: $p$ = 0.30 against $H_a$: $p$ > 0.30 using a random sample of "
                "$n$ = 200 and $\\alpha$ = 0.05.",
         ["Find the values of $\\hat{p}$ that would lead the researcher to reject $H_0$.",
          "Find the power of the test if the true proportion is $p$ = 0.36.",
          "Find the power against $p$ = 0.36 if the sample size is $n$ = 400 instead.",
          "Does the probability of a Type I error change when $n$ goes from 200 to 400? Explain."]),
    ]
    for p in probs:
        s += problem_flow(*p)
    s += [Spacer(1, 10), box("What AP graders look for in an inference answer", [
        "* <b>State:</b> name the parameter in context (\u201c$p$ = the proportion of <b>all</b> members of the gym "
        "who \u2026\u201d). Hypotheses use $p$ (or $p_1 - p_2$), never $\\hat{p}$. Give $\\alpha$ or the "
        "confidence level.",
        "* <b>Plan:</b> name the procedure (\u201cone-sample z-test for $p$\u201d). Check <b>each</b> condition "
        "with numbers, not just its name: \u201c10%: 120 < 0.10(2,000) = 200\u201d; \u201cLarge Counts: "
        "120(0.40) = 48 \u2265 10 and 120(0.60) = 72 \u2265 10\u201d. Tests use $p_0$ (or the pooled "
        "$\\hat{p}_C$); intervals use $\\hat{p}$.",
        "* <b>Do:</b> show the formula with the numbers in it, then the test statistic and the P-value (or the "
        "interval). If you use only a calculator, label the inputs: \u201c1-PropZTest with $p_0$ = 0.40, $x$ = 36, "
        "$n$ = 120, $p < p_0$\u201d.",
        "* <b>Conclude:</b> compare the P-value with $\\alpha$ (\u201cBecause 0.0125 < 0.05, we reject "
        "$H_0$\u201d), then answer in context: \u201cWe have convincing evidence that \u2026\u201d. For an "
        "interval: \u201cWe are 95% confident that the interval from __ to __ captures the true \u2026\u201d.",
        "* <b>Phrases that lose credit:</b> \u201caccept $H_0$\u201d, \u201cprove\u201d, \u201cthere is a 95% "
        "probability that $p$ is in the interval\u201d, a conclusion about $\\hat{p}$ instead of $p$, or a "
        "conclusion with no context.",
        "* <b>Scope:</b> random sampling lets you generalize to the population; random assignment lets you "
        "conclude cause and effect. Say which applies."], "green")]
    return s


# ------------------------------------------------------------------ Summary
def summary():
    s = [PageBreak(), Marker("sm"), Paragraph("Summary of Key Ideas", h_part)]
    rows = [["Idea", "What to remember"],
            ["Confidence interval", "statistic \u00b1 (critical value)(standard error). \u201cWe are C% confident "
                                    "that the interval from __ to __ captures [parameter in context].\u201d"],
            ["Confidence level", "In many random samples, about C% of the intervals capture the parameter. It is "
                                 "not a probability about one interval."],
            ["One-sample z-interval", "$\\hat{p} \\pm z^*\\sqrt{\\dfrac{\\hat{p}(1-\\hat{p})}{n}}$. Conditions: "
                                      "Random; 10% ($n \\leq 0.10N$); $n\\hat{p} \\geq 10$, "
                                      "$n(1-\\hat{p}) \\geq 10$."],
            ["Critical values", "90%: 1.645; 95%: 1.960; 99%: 2.576. Others: invNorm((1 + C)/2)."],
            ["Margin of error", "Smaller with a larger $n$ (4 times $n$ halves it) or a lower confidence level. "
                                "It covers chance only, not bias."],
            ["Sample size", "$n \\geq \\left(\\dfrac{z^*}{M}\\right)^2 p^*(1-p^*)$; use $p^*$ = 0.5 with no guess; "
                            "round up."],
            ["Hypotheses", "About a parameter: $H_0$: $p = p_0$; $H_a$: $p < p_0$, $p > p_0$ or $p \\neq p_0$."],
            ["P-value", "The probability, if $H_0$ is true, of a result as extreme as or more extreme than the one "
                        "observed. Small P-value: evidence for $H_a$."],
            ["Decision", "P-value < $\\alpha$: reject $H_0$, convincing evidence for $H_a$. P-value \u2265 "
                         "$\\alpha$: fail to reject; not convincing evidence. Never \u201caccept $H_0$\u201d."],
            ["One-sample z-test", "$z = \\dfrac{\\hat{p} - p_0}{\\sqrt{p_0(1-p_0)/n}}$. Large Counts use $p_0$: "
                                  "$np_0 \\geq 10$, $n(1-p_0) \\geq 10$."],
            ["Errors and power", "Type I: reject a true $H_0$ (probability $\\alpha$). Type II: fail to reject a "
                                 "false $H_0$. Power = 1 \u2212 P(Type II); larger with larger $n$, $\\alpha$ or "
                                 "distance from $p_0$."],
            ["Interval and test", "Two-sided test at $\\alpha$: reject $H_0$ when $p_0$ is outside the "
                                  "100(1 \u2212 $\\alpha$)% interval."],
            ["Two-sample z-interval", "$(\\hat{p}_1 - \\hat{p}_2) \\pm z^*\\sqrt{\\dfrac{\\hat{p}_1(1-\\hat{p}_1)}"
                                      "{n_1} + \\dfrac{\\hat{p}_2(1-\\hat{p}_2)}{n_2}}$. Is 0 in the interval?"],
            ["Two-sample z-test", "$H_0$: $p_1 - p_2 = 0$. Pool: $\\hat{p}_C = \\dfrac{x_1 + x_2}{n_1 + n_2}$; "
                                  "SE = $\\sqrt{\\hat{p}_C(1-\\hat{p}_C)(1/n_1 + 1/n_2)}$."],
            ["Scope of inference", "Random sampling: generalize to the population. Random assignment: cause and "
                                   "effect."],
            ["Four steps", "State (parameter, hypotheses, $\\alpha$), Plan (procedure, conditions), Do, Conclude "
                           "(in context)."]]
    kt = table(rows, col_widths=[112, TEXT_W - 122], align_left_cols=(0, 1), caption_text=None, font_size=9)
    for f in kt._content:
        if isinstance(f, Table):
            f.repeatRows = 1
    s += list(kt._content)
    return s


# ------------------------------------------------------------------ Answers
def ah(t):
    return [CondPageBreak(80), Paragraph(t, h_sec)]


def answers():
    s = [CondPageBreak(250), Marker("an"), Paragraph("Answers with Steps", h_part),
         P("Standard errors and standard deviations are rounded to 4 decimal places and then used. \u201cTable\u201d "
           "answers round $z$ to 2 decimal places and use the z-table; \u201ccalculator\u201d answers use "
           "1-PropZInt, 1-PropZTest, 2-PropZInt, 2-PropZTest, normalcdf or invNorm with unrounded values. Where they "
           "differ a little, both are given; either is correct. Four-step answers show the key phrases a grader looks "
           "for.")]
    ans_st = ParagraphStyle("ans", parent=prob, leading=14.2, spaceAfter=2.5)

    def A(num, text, *extra):
        items = answer(num, text, extra)
        items[0] = RP(f"<b>{num}</b>&nbsp;&nbsp;{text}", ans_st)
        s.append(KeepTogether(items))

    # ---------------- Checkpoint 1
    s.extend(ah("Checkpoint 1"))
    A("1.1", f"(a) Point estimate = {fr('0.38 + 0.46', 2)} = <b>0.42</b>; margin of error = "
             f"{fr('0.46 - 0.38', 2)} = <b>0.04</b>. (b) 0.40 is in the interval, so it is plausible. 0.50 is not "
             "in the interval, so it is not plausible.")
    A("1.2", "We are 95% confident that the interval from 0.38 to 0.46 captures the true proportion of all "
             "students at the college who live on campus.")
    A("1.3", "(a) 0.52 \u00b1 0.03 = <b>(0.49, 0.55)</b>. (b) No. The interval includes values of 0.50 or less (for "
             "example 0.49 and 0.50), so it is plausible that half or fewer of the voters support Measure B.")
    A("1.4", "(c) is correct. (a) is about the students, not about the method. (b) The true proportion is fixed; "
             "it is either in the interval or not, so there is no 95% probability for this one interval. (d) The "
             "interval is about the parameter, not about where sample proportions fall.")
    A("1.5", "(a) 0.90(40) = <b>36</b>. (b) The number that capture their parameters is binomial with $n$ = 40, "
             "$p$ = 0.90. $P(X = 40) = 0.90^{40}$ \u2248 <b>0.0148</b>. So it is very likely that at least one "
             "interval misses.")

    # ---------------- Checkpoint 2
    s.extend(ah("Checkpoint 2"))
    A("2.1", "(a) 90%: area to the left 0.95, $z^*$ = <b>1.645</b>. (b) 98%: area 0.99, $z^*$ = <b>2.326</b> "
             "(table 2.33). (c) 85%: area 0.925. Table: closest area 0.9251 at $z$ = 1.44, so $z^*$ \u2248 "
             f"<b>1.44</b>. Calculator: {C('invNorm(0.925)')} = <b>1.4395</b>.")
    A("2.2", "(a) 10% fails: 80 is more than 10% of 600 (60). (b) Random fails: voluntary response, not a random "
             "sample. (c) Large Counts fails: only 9 successes (< 10). (d) All conditions are met: random; 1,200 is "
             "far less than 10% of a large state; 540 and 660 are both \u2265 10.")
    A("2.3", f"Random sample \u2713; 250 is less than 10% of all drivers in a large city \u2713; 70 and 180 are "
             f"\u2265 10 \u2713. $\\hat{{p}}$ = {fr(70, 250)} = 0.28. SE = {sq('0.28(0.72)', 250)} \u2248 0.0284. "
             "ME = 1.645(0.0284) \u2248 0.0467. Interval: 0.28 \u00b1 0.0467 = <b>(0.233, 0.327)</b>. Calculator: "
             "(0.233, 0.327).")
    A("2.4", "<b>State:</b> 99% confidence interval for $p$ = the proportion of all adults in the country who cook "
             "dinner at home at least five nights a week. <b>Plan:</b> one-sample z-interval for $p$. Random sample "
             "\u2713; 1,000 < 10% of all adults \u2713; 610 and 390 \u2265 10 \u2713. <b>Do:</b> $\\hat{p}$ = "
             f"0.61, SE = {sq('0.61(0.39)', 1000)} \u2248 0.0154, ME = 2.576(0.0154) \u2248 0.0397, interval "
             "0.61 \u00b1 0.0397 = <b>(0.570, 0.650)</b> (calculator: (0.570, 0.650)). <b>Conclude:</b> We are 99% "
             "confident that the interval from 0.570 to 0.650 captures the proportion of all adults in the country "
             "who cook dinner at home at least five nights a week.")
    A("2.5", f"(a) $\\hat{{p}}$ = {fr('0.444 + 0.556', 2)} = <b>0.5</b>; ME = {fr('0.556 - 0.444', 2)} = "
             f"<b>0.056</b>. (b) 1.96{sq('0.5(0.5)', 'n')} = 0.056 gives $n$ = "
             f"$\\left(\\dfrac{{1.96}}{{0.056}}\\right)^2$(0.25) = 306.25, so about <b>306</b> people.")

    # ---------------- Checkpoint 3
    s.extend(ah("Checkpoint 3"))
    A("3.1", "(a) Wider. (b) Narrower (half the margin of error). (c) Wider (twice the margin of error). (d) About "
             "the same: the population size does not matter.")
    A("3.2", "No guess, so $p^*$ = 0.5: $n \\geq \\left(\\dfrac{1.645}{0.04}\\right)^2$(0.5)(0.5) = 422.8, so "
             "<b>423</b> people.")
    A("3.3", "$p^*$ = 0.10, $z^*$ = 2.576: $n \\geq \\left(\\dfrac{2.576}{0.02}\\right)^2$(0.10)(0.90) = 1,493.05, "
             "so <b>1,494</b> patients.")
    A("3.4", f"(a) Half the margin of error needs 4 times the sample size: <b>4$n$</b>. (b) The margin of error is "
             f"divided by $\\sqrt{{9}}$ = 3: {fr('0.05', 3)} \u2248 <b>0.0167</b>.")
    A("3.5", "(a) Only sampling variability: the chance differences between random samples. (b) Nonresponse: 70% "
             "of the households did not answer. If people who plan to buy a car are more (or less) willing to "
             "answer, the 41% will be too high (or too low), and the margin of error does not show this. "
             "(Undercoverage of households without phones is another answer.)")

    # ---------------- Checkpoint 4
    s.extend(ah("Checkpoint 4"))
    A("4.1", "(a) $p$ = the proportion of all teens who read for fun every day; $H_0$: $p$ = 0.30, $H_a$: $p$ > "
             "0.30. (b) $p$ = the proportion of all parts the machine makes that are defective; $H_0$: $p$ = 0.04, "
             "$H_a$: $p$ > 0.04. (c) $p$ = the proportion of all spins that land heads; $H_0$: $p$ = 0.5, $H_a$: "
             "$p \\neq$ 0.5.")
    A("4.2", "(a) Hypotheses must be about the parameter $p$, not the statistic $\\hat{p}$. (b) $H_0$ must be an "
             "equality ($p$ = 0.6), and $H_a$ the inequality: $H_0$: $p$ = 0.6, $H_a$: $p$ > 0.6. (c) The same "
             "number must be in both: for example $H_0$: $p$ = 0.45, $H_a$: $p \\neq$ 0.45.")
    A("4.3", "Assuming that 50% of all students at the school prefer a later start time, there is a 0.371 "
             "probability of getting a sample proportion at least as far from 0.5 as 0.45 (0.05 or more in either "
             "direction) in a random sample of 80 students, just by chance.")
    A("4.4", "(a) 0.003: reject $H_0$ at both levels. (b) 0.04: reject at $\\alpha$ = 0.05; fail to reject at "
             "$\\alpha$ = 0.01. (c) 0.07: fail to reject at both levels.")
    A("4.5", "Mistake 1: the P-value is computed <b>assuming</b> $H_0$ is true; it is not the probability that "
             "$H_0$ is true. Mistake 2: we never \u201caccept\u201d $H_0$; failing to find evidence does not prove "
             "$p$ = 0.5. Correct: 0.371 > 0.05, so we fail to reject $H_0$. We do not have convincing evidence that "
             "the proportion of all students who prefer a later start is different from 0.5.")

    # ---------------- Checkpoint 5
    s.extend(ah("Checkpoint 5"))
    A("5.1", f"200(0.6) = 120 and 200(0.4) = 80, both \u2265 10 \u2713. $\\hat{{p}}$ = {fr(132, 200)} = 0.66; "
             f"SD = {sq('0.6(0.4)', 200)} \u2248 0.0346; $z$ = {fr('0.66 - 0.6', '0.0346')} \u2248 <b>1.73</b>. "
             "P-value = $P(Z \\geq 1.73)$ = 1 \u2212 0.9582 = <b>0.0418</b>. Calculator: $z$ = 1.732, "
             "P-value = <b>0.0416</b>.")
    A("5.2", "(a) No: Large Counts fails, 60(0.10) = 6 < 10. (b) Yes: 60(0.25) = 15 and 60(0.75) = 45, both "
             "\u2265 10, and 60 is far less than 10% of a large population. (c) No: 10% fails, 50 is more than 10% "
             "of 300 (30).")
    A("5.3", "<b>State:</b> $H_0$: $p$ = 0.92, $H_a$: $p$ < 0.92, where $p$ = the proportion of all the company\u2019s "
             "packages that arrive on time; $\\alpha$ = 0.01. <b>Plan:</b> one-sample z-test for $p$. Random sample "
             "\u2713; 500 < 10% of all packages \u2713; 500(0.92) = 460 and 500(0.08) = 40 \u2265 10 \u2713. "
             f"<b>Do:</b> $\\hat{{p}}$ = {fr(445, 500)} = 0.89, SD = {sq('0.92(0.08)', 500)} \u2248 0.0121, "
             f"$z$ = {fr('0.89 - 0.92', '0.0121')} \u2248 \u22122.48. Table: P-value = <b>0.0066</b>. Calculator: "
             "$z$ = \u22122.473, P-value = <b>0.0067</b>. <b>Conclude:</b> The P-value is less than "
             "$\\alpha$ = 0.01, so we reject $H_0$. We have convincing evidence that fewer than 92% of the "
             "company\u2019s packages arrive on time.")
    A("5.4", "<b>State:</b> $H_0$: $p$ = 0.25, $H_a$: $p \\neq$ 0.25, where $p$ = the long-run proportion of spins "
             "that land on red; $\\alpha$ = 0.05. <b>Plan:</b> one-sample z-test. Random: the spins are independent "
             "random trials \u2713 (no 10% condition: we are not sampling from a finite population); 300(0.25) = 75 "
             f"and 300(0.75) = 225 \u2265 10 \u2713. <b>Do:</b> $\\hat{{p}}$ = {fr(90, 300)} = 0.30, SD = "
             f"{sq('0.25(0.75)', 300)} = 0.025, $z$ = {fr('0.30 - 0.25', '0.025')} = 2.00. P-value = "
             "2(1 \u2212 0.9772) = <b>0.0456</b> (calculator: 0.0455). <b>Conclude:</b> 0.0456 < 0.05, so we reject "
             "$H_0$. We have convincing evidence that the spinner does not land on red one-fourth of the time.")
    A("5.5", "(a) $z \\geq$ <b>1.645</b> (invNorm(0.95) = 1.645). (b) SD = $\\sqrt{0.5(0.5)/100}$ = 0.05, so "
             "reject when $\\hat{p} \\geq$ 0.5 + 1.645(0.05) = 0.58225. The smallest count is <b>59</b>. Check: 59 "
             "successes give $z$ = 1.8, P-value = 0.0359 < 0.05 (reject); 58 successes give $z$ = 1.6, P-value = "
             "0.0548 > 0.05 (fail to reject).")

    # ---------------- Checkpoint 6
    s.extend(ah("Checkpoint 6"))
    A("6.1", "<b>Type I:</b> the group finds convincing evidence that fewer than 92% of packages arrive on time, "
             "when really 92% do. <b>Type II:</b> the group does not find convincing evidence that fewer than 92% "
             "arrive on time, when really fewer than 92% do.")
    A("6.2", "(a) Type I: the factory finds convincing evidence that more than 2% of parts are defective when "
             "really 2% are; it stops the line for expensive repairs that were not needed. (b) Type II: the factory "
             "does not find convincing evidence of more than 2% defective when really there are more; it keeps "
             "making too many bad parts. (c) For car brakes, bad parts are dangerous, so a Type II error is worse. "
             "Use $\\alpha$ = <b>0.10</b>: a larger $\\alpha$ makes a Type II error less likely.")
    A("6.3", "(a) Increase. (b) Decrease. (c) Increase (0.42 is farther from 0.30). (d) Increase.")
    A("6.4", "If the true proportion of students who eat breakfast in the cafeteria is 0.38, there is a 0.68 "
             "probability that the test (with $n$ = 150 and $\\alpha$ = 0.05) will find convincing evidence that "
             "$p$ > 0.30. P(Type II error) = 1 \u2212 0.68 = <b>0.32</b>.")
    A("6.5", "(a) Reject when $\\hat{p} \\geq$ 0.5 + 1.645(0.05) = <b>0.58225</b> (about 0.582). (b) If $p$ = 0.6, "
             "SD = $\\sqrt{0.6(0.4)/100}$ \u2248 0.0490 (Large Counts: 60 and 40 \u2713). "
             f"$z$ = {fr('0.58225 - 0.6', '0.0490')} \u2248 \u22120.36. Power = 1 \u2212 0.3594 = <b>0.6406</b>. "
             f"Calculator: {zcalc('0.58225', '1E99', '0.6', '0.0490')} = <b>0.6414</b>. So power \u2248 0.64. "
             "(c) P(Type II) \u2248 1 \u2212 0.64 = <b>0.36</b>.")

    # ---------------- Checkpoint 7
    s.extend(ah("Checkpoint 7"))
    A("7.1", "(a) 0.50 is outside: reject. (b) 0.55 is inside: fail to reject. (c) 0.60 is inside: fail to "
             "reject. (d) 0.65 is outside: reject.")
    A("7.2", "The interval shows that 0.5 is <b>plausible</b>, but so are many other values, such as 0.48 or 0.55. "
             "We cannot conclude that $p$ is exactly 0.5; we can only say that we do not have convincing evidence "
             "that $p$ is different from 0.5.")
    A("7.3", "(a) 0.30 is outside the 99% interval: reject at $\\alpha$ = 0.01. (b) The P-value is less than 0.01, "
             "so it is also less than 0.05: reject. (c) 0.28 is inside: fail to reject at $\\alpha$ = 0.01. (d) We "
             "cannot tell from a 99% interval. The 95% interval is narrower and may or may not contain 0.28.")
    A("7.4", "P-value 0.02 < 0.05, so the test rejects at $\\alpha$ = 0.05: the 95% interval would <b>not</b> "
             "contain 0.5. P-value 0.02 > 0.01, so the test fails to reject at $\\alpha$ = 0.01: the 99% interval "
             "<b>would</b> contain 0.5. (For proportions this match is almost always true, but not exact.)")

    # ---------------- Checkpoint 8
    s.extend(ah("Checkpoint 8"))
    A("8.1", "(a) No: Large Counts fails (8 successes < 10). (b) No: the two groups are the same students, so the "
             "samples are not independent. (c) Yes: random samples; both far less than 10% of a large state; 120, "
             "180, 95 and 185 are all \u2265 10.")
    A("8.2", f"Conditions: random samples \u2713; both < 10% of a large school \u2713; 84, 116, 80, 170 \u2265 10 "
             f"\u2713. $\\hat{{p}}_A$ = 0.42, $\\hat{{p}}_B$ = 0.32. SE = $\\sqrt{{\\dfrac{{0.42(0.58)}}{{200}} + "
             f"\\dfrac{{0.32(0.68)}}{{250}}}}$ \u2248 0.0457, ME = 1.96(0.0457) \u2248 0.0896. 0.10 \u00b1 0.0896 = "
             "<b>(0.010, 0.190)</b>. We are 95% confident that the interval from 0.010 to 0.190 captures the true "
             "difference (A minus B) in the proportions of students who walk to school. It is all above 0, so we "
             "have convincing evidence that a higher proportion walk at school A.")
    A("8.3", "(a) Contains 0: no convincing evidence of a difference. (b) All positive: convincing evidence that "
             "$p_1 > p_2$, by about 3 to 11 percentage points. (c) All negative: convincing evidence that "
             "$p_1 < p_2$, by about 2 to 15 percentage points.")
    A("8.4", "<b>State:</b> 99% interval for $p_A - p_B$, the difference in the proportions of all adults in State "
             "A and State B who support the law. <b>Plan:</b> two-sample z-interval. Independent random samples "
             "\u2713; 800 and 700 are less than 10% of the adults in each state \u2713; 520, 280, 287, 413 \u2265 "
             "10 \u2713. <b>Do:</b> $\\hat{p}_A$ = 0.65, $\\hat{p}_B$ = 0.41. SE = $\\sqrt{\\dfrac{0.65(0.35)}{800} "
             "+ \\dfrac{0.41(0.59)}{700}}$ \u2248 0.0251; ME = 2.576(0.0251) \u2248 0.0647; 0.24 \u00b1 0.0647 = "
             "<b>(0.175, 0.305)</b>. <b>Conclude:</b> We are 99% confident that the interval from 0.175 to 0.305 "
             "captures the true difference (A minus B) in the proportions who support the law. The whole interval "
             "is above 0, so support is higher in State A, by about 18 to 30 percentage points.")
    A("8.5", "The interval contains values below 0.10 (such as 0.02 and 0.05), so it does <b>not</b> give "
             "convincing evidence of an increase of at least 10 points. But the whole interval is above 0 and the "
             "experiment was randomized, so it <b>does</b> give convincing evidence that the new design increases "
             "buying by some amount.")

    # ---------------- Checkpoint 9
    s.extend(ah("Checkpoint 9"))
    A("9.1", f"$\\hat{{p}}_C$ = {fr('36 + 24', '120 + 150')} = {fr(60, 270)} \u2248 <b>0.2222</b>. Counts: "
             "120(0.2222) \u2248 26.7, 120(0.7778) \u2248 93.3, 150(0.2222) \u2248 33.3, 150(0.7778) \u2248 116.7, "
             "all \u2265 10 \u2713.")
    A("9.2", "(a) Random samples, no random assignment: we can generalize to all drivers in the two cities, but "
             "not conclude cause and effect. (b) Random assignment of volunteers: cause and effect, but only for "
             "people like these volunteers. (c) Both: cause and effect, and we can generalize to all students at "
             "the school.")
    A("9.3", "<b>State:</b> $H_0$: $p_A - p_B = 0$, $H_a$: $p_A - p_B \\neq 0$, where $p_A$, $p_B$ = the proportions "
             "of all students at College A and College B who bike to campus; $\\alpha$ = 0.05. <b>Plan:</b> "
             "two-sample z-test. Independent random samples \u2713; 120 and 150 less than 10% of each college "
             "(assume the colleges are large) \u2713; Large Counts from 9.1 \u2713. <b>Do:</b> $\\hat{p}_A$ = 0.30, "
             "$\\hat{p}_B$ = 0.16. SE = $\\sqrt{0.2222(0.7778)(1/120 + 1/150)}$ \u2248 0.0509, "
             f"$z$ = {fr('0.30 - 0.16', '0.0509')} \u2248 2.75. P-value = 2(1 \u2212 0.9970) = <b>0.0060</b> "
             "(calculator: $z$ = 2.750, P-value = 0.0060). <b>Conclude:</b> 0.0060 < 0.05, so we reject $H_0$. We "
             "have convincing evidence that the proportions of students who bike to campus are different at the "
             "two colleges (higher at College A).")
    A("9.4", "<b>State:</b> $H_0$: $p_N - p_P = 0$, $H_a$: $p_N - p_P > 0$, where $p_N$, $p_P$ = the true "
             "quit rates with a nicotine patch and a placebo patch for smokers like these; $\\alpha$ = 0.05. "
             f"<b>Plan:</b> two-sample z-test. Random assignment \u2713. $\\hat{{p}}_C$ = {fr(69, 300)} = 0.23; "
             "150(0.23) = 34.5 and 150(0.77) = 115.5 in each group \u2713. <b>Do:</b> $\\hat{p}_N$ = 0.28, "
             "$\\hat{p}_P$ = 0.18. SE = $\\sqrt{0.23(0.77)(2/150)}$ \u2248 0.0486, "
             f"$z$ = {fr('0.10', '0.0486')} \u2248 2.06. P-value = 1 \u2212 0.9803 = <b>0.0197</b> (calculator: "
             "$z$ = 2.058, P-value = 0.0198). <b>Conclude:</b> 0.0197 < 0.05, so we reject $H_0$. We have "
             "convincing evidence that the nicotine patch increases the quit rate. Because of random assignment, "
             "the patch <b>causes</b> the increase (for smokers like these).")
    A("9.5", "(a) SE = $\\sqrt{\\dfrac{0.28(0.72)}{150} + \\dfrac{0.18(0.82)}{150}}$ \u2248 0.0482; 0.10 \u00b1 "
             "1.645(0.0482) = 0.10 \u00b1 0.0793 = <b>(0.021, 0.179)</b>. (b) The test assumes $H_0$ ($p_N = p_P$) "
             "is true, so it pools the two samples. The interval does not assume the proportions are equal, so it "
             "uses each $\\hat{p}$ separately. (c) Yes. The interval is entirely above 0, which matches rejecting "
             "$H_0$ in favor of $p_N - p_P > 0$ at $\\alpha$ = 0.05.")

    # ---------------- Mixed
    s.extend(ah("Mixed Practice"))
    A("M1", "<b>C</b>. The confidence level describes the method: about 95% of intervals from many samples capture "
            "$p$.")
    A("M2", "<b>E</b>. A larger sample gives a smaller margin of error. (A), (B) and (D) make it larger; (C) adds "
            "bias.")
    A("M3", "<b>D</b>. $n \\geq \\left(\\dfrac{1.96}{0.05}\\right)^2$(0.5)(0.5) = 384.16, so round up to 385.")
    A("M4", "<b>A</b>. $P(Z \\geq 1.2)$ = 1 \u2212 0.8849 = 0.1151.")
    A("M5", "<b>D</b>. A Type II error is failing to reject $H_0$ when $H_a$ is true.")
    A("M6", f"<b>B</b>. $\\hat{{p}}_C$ = {fr('30 + 45', '100 + 200')} = {fr(75, 300)} = 0.25. (0.2625 is the "
            "average of 0.30 and 0.225, which is wrong because the samples have different sizes.)")
    A("M7", "(a) <b>Plan:</b> one-sample z-interval; random sample \u2713; 1,200 < 10% of all adults \u2713; 636 "
            f"and 564 \u2265 10 \u2713. <b>Do:</b> $\\hat{{p}}$ = {fr(636, 1200)} = 0.53, SE = "
            f"{sq('0.53(0.47)', 1200)} \u2248 0.0144, ME = 1.96(0.0144) \u2248 0.0282, interval "
            "<b>(0.502, 0.558)</b> (calculator: (0.502, 0.558)). <b>Conclude:</b> We are 95% confident that the "
            "interval from 0.502 to 0.558 captures the proportion of all adults in the country who exercise at "
            "least three times a week. (b) Yes. Every value in the interval is above 0.5, so a majority is "
            "convincing. (c) $p^*$ = 0.53: $n \\geq \\left(\\dfrac{1.96}{0.02}\\right)^2$(0.53)(0.47) = 2,392.36, "
            "so <b>2,393</b>. With no guess, $p^*$ = 0.5: 2,401 exactly, so <b>2,401</b>.")
    A("M8", "(a) <b>State:</b> $H_0$: $p$ = 0.40, $H_a$: $p$ < 0.40, where $p$ = the proportion of all the gym\u2019s "
            "members who come at least three times a week; $\\alpha$ = 0.05. <b>Plan:</b> one-sample z-test. Random "
            "sample \u2713; 120 \u2264 0.10(2,000) = 200 \u2713; 120(0.40) = 48 and 120(0.60) = 72 \u2265 10 "
            f"\u2713. <b>Do:</b> $\\hat{{p}}$ = {fr(36, 120)} = 0.30, SD = {sq('0.40(0.60)', 120)} \u2248 0.0447, "
            f"$z$ = {fr('0.30 - 0.40', '0.0447')} \u2248 \u22122.24. Table: P-value = <b>0.0125</b>. Calculator: "
            "$z$ = \u22122.236, P-value = <b>0.0127</b>. <b>Conclude:</b> 0.0125 < 0.05, so we reject $H_0$. We "
            "have convincing evidence that fewer than 40% of the members come at least three times a week. "
            "(b) Assuming 40% of all members come at least three times a week, there is about a 0.0125 probability "
            "of getting a sample proportion of 0.30 or less in a random sample of 120 members, by chance. "
            "(c) Type I: the manager found convincing evidence that fewer than 40% come this often, but really "
            "40% do.")
    A("M9", "(a) <b>State:</b> $H_0$: $p$ = 0.22, $H_a$: $p \\neq$ 0.22, where $p$ = the proportion of all "
            "households in the town that now have a pet cat; $\\alpha$ = 0.05. <b>Plan:</b> one-sample z-test; random "
            "sample \u2713; 250 < 10% of the households in a large town \u2713; 250(0.22) = 55 and 250(0.78) = 195 "
            f"\u2713. <b>Do:</b> $\\hat{{p}}$ = {fr(44, 250)} = 0.176, SD = {sq('0.22(0.78)', 250)} \u2248 0.0262, "
            f"$z$ = {fr('0.176 - 0.22', '0.0262')} \u2248 \u22121.68, P-value = 2(0.0465) = <b>0.0930</b> "
            "(calculator: $z$ = \u22121.679, P-value = 0.0931). <b>Conclude:</b> 0.0930 > 0.05, so we fail to "
            "reject $H_0$. We do not have convincing evidence that the proportion of households with a cat has "
            f"changed. (b) SE = {sq('0.176(0.824)', 250)} \u2248 0.0241, ME = 1.96(0.0241) \u2248 0.0472, interval "
            "<b>(0.129, 0.223)</b>. It contains 0.22, so 0.22 is plausible: consistent with failing to reject in "
            "(a).")
    A("M10", "(a) Random assignment \u2713; 82, 18, 70, 30 \u2265 10 \u2713. SE = "
             "$\\sqrt{\\dfrac{0.82(0.18)}{100} + \\dfrac{0.70(0.30)}{100}}$ \u2248 0.0598; 0.12 \u00b1 1.96(0.0598) "
             "= 0.12 \u00b1 0.1172 = <b>(0.003, 0.237)</b>. (b) Yes. The interval is entirely above 0 (just barely), "
             "and the patients were randomly assigned, so we have convincing evidence that the new program "
             "<b>causes</b> a higher recovery rate for patients like these. (c) 12 points is only the point "
             "estimate. The true increase could be as small as about 0.3 points or as large as about 24 points.")
    A("M11", "(a) <b>State:</b> $H_0$: $p_A - p_B = 0$, $H_a$: $p_A - p_B \\neq 0$, where $p_A$, $p_B$ = the "
             "proportions of all adults in City A and City B who ride a bus every day; $\\alpha$ = 0.05. "
             "<b>Plan:</b> two-sample z-test; independent random samples \u2713; both < 10% of each city \u2713; "
             f"$\\hat{{p}}_C$ = {fr('88 + 85', '400 + 500')} = {fr(173, 900)} \u2248 0.1922; counts 76.9, 323.1, "
             "96.1, 403.9 \u2265 10 \u2713. <b>Do:</b> $\\hat{p}_A$ = 0.22, $\\hat{p}_B$ = 0.17. SE = "
             "$\\sqrt{0.1922(0.8078)(1/400 + 1/500)}$ \u2248 0.0264, "
             f"$z$ = {fr('0.05', '0.0264')} \u2248 1.89. P-value = 2(1 \u2212 0.9706) = <b>0.0588</b> (calculator: "
             "$z$ = 1.892, P-value = <b>0.0586</b>). <b>Conclude:</b> 0.0588 > 0.05, so we fail to reject $H_0$. We "
             "do not have convincing evidence that the proportions are different. (b) Yes. 0.0588 < 0.10, so at "
             "$\\alpha$ = 0.10 we would reject $H_0$. (c) Type II: we did not find convincing evidence of a "
             "difference, but the proportions really are different.")
    A("M12", "(a) SD = $\\sqrt{0.30(0.70)/200}$ \u2248 0.0324. Reject when $\\hat{p} \\geq$ 0.30 + 1.645(0.0324) "
             "\u2248 <b>0.3533</b>. (b) If $p$ = 0.36, SD = $\\sqrt{0.36(0.64)/200}$ \u2248 0.0339. "
             f"$z$ = {fr('0.3533 - 0.36', '0.0339')} \u2248 \u22120.20. Power = 1 \u2212 0.4207 = <b>0.5793</b>. "
             f"Calculator: {zcalc('0.3533', '1E99', '0.36', '0.0339')} = <b>0.5783</b>. So power \u2248 0.58. "
             "(c) $n$ = 400: SD = $\\sqrt{0.21/400}$ \u2248 0.0229, cut-off 0.30 + 1.645(0.0229) \u2248 0.3377. If "
             f"$p$ = 0.36, SD = $\\sqrt{{0.2304/400}}$ = 0.0240, $z$ = {fr('0.3377 - 0.36', '0.0240')} \u2248 "
             "\u22120.93, power = 1 \u2212 0.1762 = <b>0.8238</b> (calculator: <b>0.8236</b>). Doubling $n$ raises "
             "the power from about 0.58 to about 0.82. (d) No. P(Type I error) = $\\alpha$ = 0.05 for any sample "
             "size.")
    return s
