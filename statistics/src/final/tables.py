"""Formula sheet and Tables A (z), B (t), C (chi-square)."""
from common import *
from scipy import stats as _st
from scipy.stats import norm

FS = ParagraphStyle("fs", parent=body, fontSize=9.8, leading=12.5, spaceAfter=2)


def fcell(t):
    return RP(t, ParagraphStyle("fc", parent=FS, spaceAfter=0, leading=13.5))


def ftable(rows, widths):
    data = [[fcell(c) if not isinstance(c, Flowable) else c for c in r] for r in rows]
    t = Table(data, colWidths=widths, hAlign="CENTER")
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, GRID), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("TOPPADDING", (0, 0), (-1, -1), 1.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5),
                           ("LEFTPADDING", (0, 0), (-1, -1), 6), ("BACKGROUND", (0, 0), (0, -1), LIGHTBLUE)]))
    return t


def m(tex):
    path, w, h, d = math_img(tex, 9.2)
    im = Image(path, width=w, height=h)
    im.hAlign = "LEFT"
    return im


NS = ParagraphStyle("ns", parent=small, fontSize=9, leading=11.3, spaceAfter=1)


def fsec(t):
    return Paragraph(rich(t, 11.5), ParagraphStyle("fss", parent=h_sec, fontSize=11.5, spaceBefore=2, spaceAfter=2))


def formula_sheet():
    s = [PageBreak(), Marker("fs"), Paragraph("Formula Sheet", ParagraphStyle("fsh", parent=h_part, spaceBefore=0, spaceAfter=4))]
    s.append(fsec("I. Describing data"))
    s.append(ftable([
        ["Mean and SD", m(r"\bar{x}=\dfrac{\sum x_i}{n}\qquad s=\sqrt{\dfrac{\sum (x_i-\bar{x})^2}{n-1}}")],
        ["z-score; outliers", m(r"z=\dfrac{\mathrm{value}-\mathrm{mean}}{\mathrm{SD}}\qquad \mathrm{outlier:\ below\ }"
                                r"Q_1-1.5\,\mathrm{IQR}\ \mathrm{or\ above\ }Q_3+1.5\,\mathrm{IQR}")],
        ["Correlation", m(r"r=\dfrac{1}{n-1}\sum\left(\dfrac{x_i-\bar{x}}{s_x}\right)\left(\dfrac{y_i-\bar{y}}{s_y}\right)")],
        ["Least-squares line", m(r"\hat{y}=a+bx\qquad b=r\dfrac{s_y}{s_x}\qquad a=\bar{y}-b\bar{x}")],
        ["Residuals", m(r"\mathrm{residual}=y-\hat{y}\qquad s=\sqrt{\dfrac{\sum (y_i-\hat{y}_i)^2}{n-2}}")],
    ], [120, TEXT_W - 125]))
    s.append(fsec("II. Probability and random variables"))
    s.append(ftable([
        ["Rules", m(r"P(A\cup B)=P(A)+P(B)-P(A\cap B)\qquad P(A\,|\,B)=\dfrac{P(A\cap B)}{P(B)}")],
        ["Discrete random variable", m(r"\mu_X=\sum x_i\,p_i\qquad \sigma_X=\sqrt{\sum (x_i-\mu_X)^2\,p_i}")],
        ["Combining", m(r"\mu_{a+bX}=a+b\mu_X\quad \sigma_{a+bX}=|b|\sigma_X\quad \mu_{X\pm Y}=\mu_X\pm\mu_Y"
                        r"\quad \sigma_{X\pm Y}=\sqrt{\sigma_X^2+\sigma_Y^2}\ (X,Y\ \mathrm{indep.})")],
        ["Binomial", m(r"P(X=k)=\binom{n}{k}p^k(1-p)^{n-k}\qquad \mu_X=np\qquad \sigma_X=\sqrt{np(1-p)}")],
        ["Geometric (trial of first success)", m(r"P(X=k)=(1-p)^{k-1}p\qquad \mu_X=\dfrac{1}{p}\qquad "
                                                 r"\sigma_X=\dfrac{\sqrt{1-p}}{p}")],
    ], [120, TEXT_W - 125]))
    s.append(fsec("III. Sampling distributions and inference"))
    s.append(ftable([
        ["Test statistic; interval", m(r"\dfrac{\mathrm{statistic}-\mathrm{parameter}}"
                                       r"{\mathrm{standard\ error\ of\ statistic}}\qquad "
                                       r"\mathrm{statistic}\pm(\mathrm{critical\ value})(\mathrm{standard\ error})")],
        ["Chi-square statistic", m(r"\chi^2=\sum\dfrac{(\mathrm{observed}-\mathrm{expected})^2}{\mathrm{expected}}")],
    ], [120, TEXT_W - 125]))
    hdr = ParagraphStyle("fh", parent=cellh, fontSize=9.5)
    rows = [[Paragraph("Statistic", hdr), Paragraph("Standard deviation of the statistic", hdr),
             Paragraph("Standard error (estimate from data)", hdr)],
            [m(r"\hat{p}"), m(r"\sqrt{\dfrac{p(1-p)}{n}}"), m(r"\sqrt{\dfrac{\hat{p}(1-\hat{p})}{n}}")],
            [m(r"\hat{p}_1-\hat{p}_2"), m(r"\sqrt{\dfrac{p_1(1-p_1)}{n_1}+\dfrac{p_2(1-p_2)}{n_2}}"),
             m(r"\sqrt{\dfrac{\hat{p}_1(1-\hat{p}_1)}{n_1}+\dfrac{\hat{p}_2(1-\hat{p}_2)}{n_2}}")],
            [m(r"\bar{x}"), m(r"\dfrac{\sigma}{\sqrt{n}}"), m(r"\dfrac{s}{\sqrt{n}}")],
            [m(r"\bar{x}_1-\bar{x}_2"), m(r"\sqrt{\dfrac{\sigma_1^2}{n_1}+\dfrac{\sigma_2^2}{n_2}}"),
             m(r"\sqrt{\dfrac{s_1^2}{n_1}+\dfrac{s_2^2}{n_2}}")],
            [m(r"b"), m(r"\dfrac{\sigma}{\sigma_x\sqrt{n}}"),
             m(r"SE_b=\dfrac{s}{s_x\sqrt{n-1}}")]]
    t = Table(rows, colWidths=[70, 170, TEXT_W - 245], hAlign="CENTER")
    t.setStyle(TableStyle([("GRID", (0, 0), (-1, -1), 0.5, GRID), ("VALIGN", (0, 0), (-1, -1), "MIDDLE"),
                           ("ALIGN", (0, 0), (-1, -1), "CENTER"), ("BACKGROUND", (0, 0), (-1, 0), NAVY),
                                                      ("TOPPADDING", (0, 0), (-1, -1), 1.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 2.5)]))
    for r in rows[1:]:
        for c in r:
            if isinstance(c, Image):
                c.hAlign = "CENTER"
    s += [Spacer(1, 2), t, Spacer(1, 3),
          P("Two-sample z-test for $H_0$: $p_1=p_2$: use the pooled standard error "
            "$\\sqrt{\\hat{p}_c(1-\\hat{p}_c)\\left(\\dfrac{1}{n_1}+\\dfrac{1}{n_2}\\right)}$ with "
            "$\\hat{p}_c=\\dfrac{X_1+X_2}{n_1+n_2}$ (combined successes over combined sample sizes).", NS),
          P("df: one-sample and paired $t$: $n-1$. Two-sample $t$: smaller of $n_1-1$ and $n_2-1$ (table) or calculator. "
            "Slope: $n-2$. Goodness of fit: categories \u2212 1. Two-way table: (rows \u2212 1)(columns \u2212 1), "
            "expected count = (row total)(column total)/(table total).", NS)]
    return s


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


def table_a():
    s = [PageBreak(), Marker("zt"), Paragraph("Table A: Standard Normal Probabilities", h_part),
         P("Each entry is the <b>area under the standard normal curve to the left of z</b>. Find the row for z to "
           "one decimal place and the column for the second decimal place. Example: z = \u22121.25 is in row "
           "\u22121.2, column .05: area 0.1056.", small),
         ztable(True), PageBreak(),
         Paragraph("Table A (continued): positive z", h_sec),
         P("For z above 3.49 the area is about 1.0000. Example: z = 1.25 is in row 1.2, column .05: area 0.8944.",
           small), ztable(False)]
    return s


TAILS = [.25, .20, .15, .10, .05, .025, .02, .01, .005, .0025, .001, .0005]
TLAB = (".25", ".20", ".15", ".10", ".05", ".025", ".02", ".01", ".005", ".0025", ".001", ".0005")
CONF = ["50%", "60%", "70%", "80%", "90%", "95%", "96%", "98%", "99%", "99.5%", "99.8%", "99.9%"]
DFS = list(range(1, 31)) + [40, 50, 60, 80, 100, 1000, None]
CDFS = list(range(1, 31)) + [40, 50, 60, 80, 100]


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


def _styles():
    hs = ParagraphStyle("th", fontName="Sans-Bold", fontSize=7.8, leading=9.5, alignment=TA_CENTER,
                        textColor=colors.white)
    cs = ParagraphStyle("tc", fontName="Serif", fontSize=8.2, leading=9.6, alignment=TA_CENTER)
    csb = ParagraphStyle("tcb", parent=cs, fontName="Serif-Bold")
    return hs, cs, csb


def table_b():
    hs, cs, csb = _styles()
    s = [PageBreak(), Marker("tt"), Paragraph("Table B: t Distribution Critical Values", h_part),
         P("Each entry is the value $t^*$ with the given <b>upper-tail probability</b> $p$ to its right. The bottom "
           "row shows the confidence level C that uses this $t^*$. If df is not in the table, use the next smaller "
           "df. The \u221e row gives $z^*$.", small)]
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


def table_c():
    hs, cs, csb = _styles()
    s = [PageBreak(), Marker("ct"), Paragraph("Table C: Chi-Square Distribution Critical Values", h_part),
         P("Each entry is the value $\\chi^{2*}$ with the given <b>upper-tail probability</b> $p$ to its right. A "
           "chi-square P-value is always an upper-tail area.", small)]
    rows = [[Paragraph("df", hs)] + [Paragraph(lab, hs) for lab in TLAB]]
    for df in CDFS:
        vals = [_st.chi2.isf(p, df) for p in TAILS]
        rows.append([Paragraph(str(df), csb)] + [Paragraph(f"{v:.2f}", cs) for v in vals])
    t, cmds = _grid_table(rows, len(rows) - 1)
    t.setStyle(TableStyle(cmds))
    s += [Spacer(1, 2), t]
    return s
