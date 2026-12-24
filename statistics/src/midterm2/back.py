"""Formula sheet, tables, answer key, scoring guide and image credits for Statistics Midterm 2."""
from common import *
from scipy import stats as _st
from exam_q import QINFO

# ------------------------------------------------------------------ formula sheet
def formulas():
    s = [PageBreak(), Marker("fs"), Paragraph("Formula Sheet", h_part)]
    s.append(sec("I. Random variables"))
    rows = [["Idea", "Formula"],
            ["Mean (expected value)", "$\\mu_X = E(X) = \\sum x_i\\,p_i$"],
            ["Standard deviation", "$\\sigma_X = \\sqrt{\\sum (x_i - \\mu_X)^2\\,p_i}$"],
            ["Transforming: $Y = a + bX$", "$\\mu_Y = a + b\\,\\mu_X$ and $\\sigma_Y = |b|\\,\\sigma_X$"],
            ["Sums and differences", "$\\mu_{X \\pm Y} = \\mu_X \\pm \\mu_Y$. If $X$ and $Y$ are independent: "
                                     "$\\sigma_{X \\pm Y} = \\sqrt{\\sigma_X^2 + \\sigma_Y^2}$"],
            ["Binomial ($n$ trials, success probability $p$)",
             "$P(X = k) = \\genfrac{(}{)}{0}{0}{n}{k}\\,p^k(1-p)^{n-k}$, &nbsp; $\\mu_X = np$, &nbsp; "
             "$\\sigma_X = \\sqrt{np(1-p)}$"],
            ["Geometric (trials until the first success)",
             "$P(X = k) = (1-p)^{k-1}p$, &nbsp; $\\mu_X = \\dfrac{1}{p}$, &nbsp; "
             "$\\sigma_X = \\dfrac{\\sqrt{1-p}}{p}$"]]
    s.append(small_table(rows, [175, TEXT_W - 185], left=(0, 1)))
    s.append(sec("II. Sampling distributions and inference"))
    s.append(P("Standardized test statistic: $\\dfrac{\\mathrm{statistic} - \\mathrm{parameter}}"
               "{\\mathrm{standard\\ deviation\\ of\\ statistic}}$. &nbsp;&nbsp; Confidence interval: statistic "
               "\u00b1 (critical value)(standard error of statistic).", body))
    rows = [["Parameter", "Statistic", "Standard deviation of the statistic", "Standard error (used in intervals)"],
            ["$p$", "$\\hat{p}$", "$\\sqrt{\\dfrac{p(1-p)}{n}}$", "$\\sqrt{\\dfrac{\\hat{p}(1-\\hat{p})}{n}}$"],
            ["$p_1 - p_2$", "$\\hat{p}_1 - \\hat{p}_2$",
             "$\\sqrt{\\dfrac{p_1(1-p_1)}{n_1} + \\dfrac{p_2(1-p_2)}{n_2}}$",
             "$\\sqrt{\\dfrac{\\hat{p}_1(1-\\hat{p}_1)}{n_1} + \\dfrac{\\hat{p}_2(1-\\hat{p}_2)}{n_2}}$"],
            ["$\\mu$", "$\\bar{x}$", "$\\dfrac{\\sigma}{\\sqrt{n}}$", "$\\dfrac{s}{\\sqrt{n}}$"],
            ["$\\mu_1 - \\mu_2$", "$\\bar{x}_1 - \\bar{x}_2$",
             "$\\sqrt{\\dfrac{\\sigma_1^2}{n_1} + \\dfrac{\\sigma_2^2}{n_2}}$",
             "$\\sqrt{\\dfrac{s_1^2}{n_1} + \\dfrac{s_2^2}{n_2}}$"],
            ["$\\mu_{\\mathrm{diff}}$ (paired)", "$\\bar{x}_{\\mathrm{diff}}$",
             "$\\dfrac{\\sigma_{\\mathrm{diff}}}{\\sqrt{n}}$", "$\\dfrac{s_{\\mathrm{diff}}}{\\sqrt{n}}$"],
            ["$\\beta$ (slope)", "$b$", "$\\dfrac{\\sigma}{\\sigma_x\\sqrt{n}}$",
             "$\\mathrm{SE}_b = \\dfrac{s}{s_x\\sqrt{n-1}}$, &nbsp; $s = \\sqrt{\\dfrac{\\sum (y_i - \\hat{y}_i)^2}"
             "{n-2}}$"]]
    s.append(small_table(rows, [88, 74, 150, TEXT_W - 322]))
    s.append(P("Two-sample $z$-test for $p_1 - p_2$ (with $H_0$: $p_1 - p_2 = 0$): use the pooled proportion "
               "$\\hat{p}_C = \\dfrac{x_1 + x_2}{n_1 + n_2}$ and SE = $\\sqrt{\\hat{p}_C(1-\\hat{p}_C)\\left("
               "\\dfrac{1}{n_1} + \\dfrac{1}{n_2}\\right)}$. One-sample $z$-test for $p$: SD = "
               "$\\sqrt{\\dfrac{p_0(1-p_0)}{n}}$. Degrees of freedom: one sample or paired, $n$ \u2212 1; two "
               "samples (table), the smaller of $n_1$ \u2212 1 and $n_2$ \u2212 1; slope, $n$ \u2212 2.", body))
    s.append(sec("III. Chi-square tests"))
    s.append(P("$\\chi^2 = \\sum \\dfrac{(\\mathrm{observed} - \\mathrm{expected})^2}{\\mathrm{expected}}$. "
               "&nbsp; Goodness of fit: expected count = $n \\times p_i$, df = (number of categories) \u2212 1. "
               "&nbsp; Two-way table: expected count = $\\dfrac{(\\mathrm{row\\ total})(\\mathrm{column\\ total})}"
               "{\\mathrm{table\\ total}}$, df = (rows \u2212 1)(columns \u2212 1).", body))
    s.append(P("Critical values $z^*$: 90%, 1.645; 95%, 1.960; 99%, 2.576. Least-squares line: "
               "$\\hat{y} = a + bx$.", body))
    s.append(sec("IV. Conditions at a glance"))
    rows = [["Procedure", "Conditions to check (with numbers or a graph)"],
            ["Every procedure", "<b>Random:</b> random sample(s) or random assignment. <b>10%:</b> when sampling "
                                "without replacement, $n \\leq 0.10N$ (not needed for random assignment)."],
            ["$z$ procedures for proportions", "<b>Large Counts:</b> at least 10 successes and 10 failures "
                                               "(intervals: use $\\hat{p}$; tests: use $p_0$ or $\\hat{p}_C$)."],
            ["$t$ procedures for means", "<b>Normal/Large Sample:</b> population normal, or $n \\geq 30$, or a graph "
                                         "of the data (of the <b>differences</b> for paired data) with no strong "
                                         "skewness and no outliers."],
            ["Chi-square tests", "All <b>expected</b> counts at least 5. Goodness of fit: one sample, one variable. "
                                 "Homogeneity: several samples or groups. Independence: one sample, two variables."],
            ["$t$ procedures for the slope", "<b>LINER:</b> Linear pattern; Independent observations (10%); Normal "
                                             "residuals; Equal SD (even spread in the residual plot); Random."],
            ["Conclusions", "Reject $H_0$ when P-value < $\\alpha$. Random sampling: generalize to the population. "
                            "Random assignment: cause and effect."]]
    s.append(small_table(rows, [150, TEXT_W - 160], left=(0, 1)))
    return s


# ------------------------------------------------------------------ tables
TAILS = [.25, .20, .15, .10, .05, .025, .02, .01, .005, .0025, .001, .0005]
TLAB = (".25", ".20", ".15", ".10", ".05", ".025", ".02", ".01", ".005", ".0025", ".001", ".0005")
CONF = ["50%", "60%", "70%", "80%", "90%", "95%", "96%", "98%", "99%", "99.5%", "99.8%", "99.9%"]
DFS = list(range(1, 31)) + [40, 50, 60, 80, 100, 1000, None]
CDFS = list(range(1, 31)) + [40, 50, 60, 80, 100]


def ztable(neg):
    st = ParagraphStyle("zt", parent=cell, fontSize=8.4, leading=10)
    sth = ParagraphStyle("zth", parent=cellh, fontSize=8.4, leading=10)
    data = [[Paragraph("z", sth)] + [Paragraph(f".0{j}", sth) for j in range(10)]]
    rows = [-(34 - i) / 10 for i in range(35)] if neg else [i / 10 for i in range(35)]
    for r in rows:
        if neg:
            label = "\u2212" + f"{abs(r):.1f}"
            vals = [norm.cdf(r - j / 100) for j in range(10)]
        else:
            label = f"{r:.1f}"
            vals = [norm.cdf(r + j / 100) for j in range(10)]
        data.append([Paragraph(f"<b>{label}</b>", st)] + [Paragraph(f"{v:.4f}", st) for v in vals])
    t = Table(data, colWidths=[36] + [43] * 10, hAlign="CENTER", repeatRows=1)
    cmds = [("GRID", (0, 0), (-1, -1), 0.4, GRID), ("BACKGROUND", (0, 0), (-1, 0), NAVY),
            ("BACKGROUND", (0, 1), (0, -1), LIGHTBLUE), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 1.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.4)]
    for i in range(1, len(data)):
        if i % 2 == 0:
            cmds.append(("BACKGROUND", (1, i), (-1, i), GRAYROW))
        if i % 5 == 0 and i < len(data) - 1:
            cmds.append(("LINEBELOW", (0, i), (-1, i), 1.0, NAVY))
    t.setStyle(TableStyle(cmds))
    return t


def ztables():
    s = [PageBreak(), Marker("zt"), Paragraph("Table A: Standard Normal Probabilities", h_part),
         P("Each entry is the <b>area under the standard normal curve to the left of z</b>. Find the row for z to one "
           "decimal place and the column for the second decimal place. Example: z = \u22121.25 is in row \u22121.2, "
           "column .05: area 0.1056. For z below \u22123.49 the area is about 0.0000.", small),
         ztable(True), PageBreak(),
         Paragraph("Table A (continued): positive z", h_sec),
         P("Example: z = 1.25 is in row 1.2, column .05: area 0.8944. For z above 3.49 the area is about 1.0000.",
           small), ztable(False)]
    return s


def _grid_table(rows, n_body):
    cw = (TEXT_W - 30) / 12.6
    t = Table(rows, colWidths=[cw * 1.5] + [cw] * 12, hAlign="CENTER", repeatRows=1)
    cmds = [("GRID", (0, 0), (-1, -1), 0.4, GRID), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
            ("TOPPADDING", (0, 0), (-1, -1), 1.6), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.2),
            ("LEFTPADDING", (0, 0), (-1, -1), 1), ("RIGHTPADDING", (0, 0), (-1, -1), 1),
            ("BACKGROUND", (0, 0), (-1, 0), NAVY), ("BACKGROUND", (0, 1), (0, n_body), LIGHTBLUE)]
    for i in range(1, n_body + 1):
        if (i - 1) % 5 == 4:
            cmds.append(("LINEBELOW", (0, i), (-1, i), 1.0, NAVY))
    return t, cmds


def ttable():
    s = [PageBreak(), Marker("tt"), Paragraph("Table B: t Distribution Critical Values", h_part),
         P("Each entry is the value $t^*$ with the given <b>upper-tail probability</b> $p$ to its right. The bottom "
           "row gives the confidence level $C$ that uses this $t^*$. If df is not in the table, use the next "
           "smaller df. The last row ($\\infty$) gives the $z^*$ values.", small)]
    hs = ParagraphStyle("tth", fontName="Sans-Bold", fontSize=7.8, leading=9.5, alignment=TA_CENTER,
                        textColor=colors.white)
    cs = ParagraphStyle("ttc", fontName="Serif", fontSize=8.2, leading=9.6, alignment=TA_CENTER)
    csb = ParagraphStyle("ttcb", parent=cs, fontName="Serif-Bold")
    rows = [[Paragraph("df", hs)] + [Paragraph(lab, hs) for lab in TLAB]]
    for df in DFS:
        lab = "\u221e" if df is None else str(df)
        vals = [_st.norm.ppf(1 - p) if df is None else _st.t.ppf(1 - p, df) for p in TAILS]
        rows.append([Paragraph(lab, csb)] + [Paragraph(f"{v:.3f}", cs) for v in vals])
    rows.append([Paragraph("C", hs)] + [Paragraph(c, hs) for c in CONF])
    t, cmds = _grid_table(rows, len(rows) - 2)
    cmds.append(("BACKGROUND", (0, -1), (-1, -1), NAVY))
    t.setStyle(TableStyle(cmds))
    s += [Spacer(1, 2), t]
    return s


def chitable():
    s = [PageBreak(), Marker("ct"), Paragraph("Table C: Chi-Square Critical Values", h_part),
         P("Each entry is the value $\\chi^{2*}$ with the given <b>upper-tail probability</b> $p$ to its right, under "
           "the chi-square curve with the given df. A chi-square P-value is always an upper-tail area.", small)]
    hs = ParagraphStyle("cth", fontName="Sans-Bold", fontSize=7.8, leading=9.5, alignment=TA_CENTER,
                        textColor=colors.white)
    cs = ParagraphStyle("ctc", fontName="Serif", fontSize=8.2, leading=9.6, alignment=TA_CENTER)
    csb = ParagraphStyle("ctcb", parent=cs, fontName="Serif-Bold")
    rows = [[Paragraph("df", hs)] + [Paragraph(lab, hs) for lab in TLAB]]
    for df in CDFS:
        rows.append([Paragraph(str(df), csb)] + [Paragraph(f"{_st.chi2.isf(p, df):.2f}", cs) for p in TAILS])
    t, cmds = _grid_table(rows, len(rows) - 1)
    t.setStyle(TableStyle(cmds))
    s += [Spacer(1, 2), t]
    return s
