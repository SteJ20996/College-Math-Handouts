"""Shared helpers for Statistics Midterm 2."""
import os
from lib import *
from reportlab.platypus import Indenter
from scipy import stats as _st
from scipy.stats import norm
import data as D

F = lambda n: os.path.join(FIGDIR, n + ".png")


def C(s):
    return f'<font name="Mono" size="9.5">{s}</font>'


def fr(a, b):
    return f"$\\dfrac{{{a}}}{{{b}}}$"


def sq(a, b):
    return f"$\\sqrt{{\\dfrac{{{a}}}{{{b}}}}}$"


def sec(t):
    return Paragraph(rich(t, 12.5), h_sec)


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


def mc(num, text, opts, cols=1, before=(), photo=None):
    """One multiple-choice question, kept on one page. photo = (figure_flowable, width) placed at the right."""
    head = RP(f"<b>{num}.</b>&nbsp;&nbsp;{text}", prob)
    items = [head] + list(before) + mcq(opts, cols)
    if photo is not None:
        fl, w = photo
        items = [side([head] + list(before), [fl], TEXT_W - w)] + mcq(opts, cols)
    return [KeepTogether(flat([Spacer(1, 4)] + items + [Spacer(1, 5)]))]


def photo_fig(name, cap, w):
    """A sourced photo with a short credit line under it (not numbered)."""
    im = PILImage.open(F(name))
    h = w * im.size[1] / im.size[0]
    img = Image(F(name), width=w - 8, height=(w - 8) * im.size[1] / im.size[0])
    img.hAlign = "RIGHT"
    cst = ParagraphStyle("phc", parent=caption, fontSize=7.5, leading=9.5, alignment=TA_CENTER, spaceAfter=0,
                         leftIndent=8)
    return [img, Paragraph(cap, cst)]


def small_table(rows, widths, header=True, font_size=9.5, left=(), zebra=True):
    kt = table(rows, col_widths=widths, caption_text=None, header=header, align_left_cols=left,
               font_size=font_size, zebra=zebra, numbered=False)
    return kt


def qhead(n, pts, mins, title):
    return band(f"Question {n}&nbsp;&nbsp;&nbsp;{title}&nbsp;&nbsp;&nbsp;({pts} points, about {mins} minutes)")


def fpart(letter, text):
    return RP(f"({letter})&nbsp;&nbsp;{text}", part)
