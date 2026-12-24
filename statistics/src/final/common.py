"""Shared helpers for the final exam."""
import os
from lib import *
from reportlab.platypus import Indenter

F = lambda n: os.path.join(FIGDIR, n + ".png")
HERE = os.path.dirname(os.path.abspath(__file__))


def C(s):
    return f'<font name="Mono" size="9.5">{s}</font>'


def fr(a, b):
    return f"$\\dfrac{{{a}}}{{{b}}}$"


def head(key, title, need=160):
    return [CondPageBreak(need), Marker(key), Paragraph(title, h_part)]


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


def img_w(path, w):
    im = PILImage.open(path)
    return Image(path, width=w, height=w * im.size[1] / im.size[0])


def q_mc(num, stem, opts, cols=1, extra=(), side_fig=None, side_w=None):
    """One multiple-choice question kept on one page."""
    st = [RP(f"<b>{num}.</b>&nbsp;&nbsp;{s}" if i == 0 else s, prob if i == 0 else
             ParagraphStyle("pp", parent=body, leftIndent=25, spaceAfter=4)) for i, s in enumerate(stem)]
    items = list(st) + list(extra) + mcq(opts, cols)
    if side_fig is not None:
        t = side(st, side_fig, side_w)
        items = [t] + list(extra) + mcq(opts, cols)
    return [KeepTogether(flat([Spacer(1, 3.5)] + items + [Spacer(1, 3.5)]))]


PI = ParagraphStyle("pi", parent=body, leftIndent=25, spaceAfter=4)


def para(t):
    return RP(t, PI)


def qpart(letter, text, pts=None):
    p = f" <font name='Sans' size='8.5' color='#555555'>[{pts} point{'s' if pts != 1 else ''}]</font>" if pts else ""
    return KeepTogether([RP(f"({letter})&nbsp;&nbsp;{text}{p}", part)])
