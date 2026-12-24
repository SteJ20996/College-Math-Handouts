"""Layout library for the statistics handouts (ReportLab + matplotlib mathtext).
Matches the look of Statistics Handout 1. Reusable for later handouts.
"""
import os, re, hashlib
import numpy as np
import matplotlib
matplotlib.use("Agg")
matplotlib.rcParams['mathtext.fontset'] = 'stix'
from matplotlib.mathtext import MathTextParser
from matplotlib.font_manager import FontProperties
from PIL import Image as PILImage

from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
                                TableStyle, Image, KeepTogether, PageBreak, Flowable, CondPageBreak)

HERE = os.path.dirname(os.path.abspath(__file__))
BUILD = os.environ.get("HANDOUT_BUILD", "/tmp/stats_handout_build")
MATHDIR = os.path.join(BUILD, "math")
FIGDIR = os.path.join(BUILD, "fig")
os.makedirs(MATHDIR, exist_ok=True)
os.makedirs(FIGDIR, exist_ok=True)

LIB = "/usr/share/fonts/truetype/liberation/"
DJ = "/usr/share/fonts/truetype/dejavu/"
pdfmetrics.registerFont(TTFont("Serif", LIB + "LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Bold", LIB + "LiberationSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif-Italic", LIB + "LiberationSerif-Italic.ttf"))
pdfmetrics.registerFont(TTFont("Serif-BoldItalic", LIB + "LiberationSerif-BoldItalic.ttf"))
pdfmetrics.registerFont(TTFont("Sans", LIB + "LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Sans-Bold", LIB + "LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Mono", LIB + "LiberationMono-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Mono-Bold", LIB + "LiberationMono-Bold.ttf"))
pdfmetrics.registerFont(TTFont("DejaVu", DJ + "DejaVuSans.ttf"))
from reportlab.pdfbase.pdfmetrics import registerFontFamily
registerFontFamily("Serif", normal="Serif", bold="Serif-Bold", italic="Serif-Italic", boldItalic="Serif-BoldItalic")
registerFontFamily("Sans", normal="Sans", bold="Sans-Bold", italic="Sans", boldItalic="Sans-Bold")
registerFontFamily("Mono", normal="Mono", bold="Mono-Bold", italic="Mono", boldItalic="Mono-Bold")

NAVY = colors.HexColor("#1F3A5F")
BLUE = colors.HexColor("#2E6DA4")
LIGHTBLUE = colors.HexColor("#E8F0F8")
PEACH = colors.HexColor("#FBEFE7")
ORANGE = colors.HexColor("#B4572B")
LIGHTGREEN = colors.HexColor("#E9F5EE")
GREEN = colors.HexColor("#2F7D4F")
GRAYROW = colors.HexColor("#F2F2F2")
GRID = colors.HexColor("#9AA9B8")
RULE = colors.HexColor("#C5D0DB")
GRAYTXT = colors.HexColor("#555555")

PAGE_W, PAGE_H = letter
MARGIN = 61
TEXT_W = PAGE_W - 2 * MARGIN

BODY_SIZE = 11
body = ParagraphStyle("body", fontName="Serif", fontSize=BODY_SIZE, leading=15, spaceAfter=5,
                      autoLeading="max")
bodyc = ParagraphStyle("bodyc", parent=body, alignment=TA_CENTER)
small = ParagraphStyle("small", parent=body, fontSize=10, leading=13.5)
h_part = ParagraphStyle("hpart", keepWithNext=1, fontName="Sans-Bold", fontSize=17, leading=21, textColor=NAVY,
                        spaceBefore=14, spaceAfter=8)
h_sec = ParagraphStyle("hsec", keepWithNext=1, fontName="Sans-Bold", fontSize=12.5, leading=16, textColor=BLUE,
                       spaceBefore=8, spaceAfter=5)
caption = ParagraphStyle("cap", fontName="Sans", fontSize=8.5, leading=11, textColor=GRAYTXT,
                         alignment=TA_CENTER, spaceBefore=2, spaceAfter=8)
boxtitle = ParagraphStyle("boxtitle", parent=body, fontName="Serif-Bold", spaceAfter=4)
cell = ParagraphStyle("cell", fontName="Serif", fontSize=9.5, leading=12, alignment=TA_CENTER, autoLeading="max")
cell_l = ParagraphStyle("celll", parent=cell, alignment=TA_LEFT)
cellh = ParagraphStyle("cellh", fontName="Sans-Bold", fontSize=9, leading=11.5, alignment=TA_CENTER,
                       textColor=colors.white)
prob = ParagraphStyle("prob", parent=body, leftIndent=25, firstLineIndent=-25, spaceAfter=4)
part = ParagraphStyle("part", parent=body, leftIndent=48, firstLineIndent=-23, spaceAfter=3)
step = ParagraphStyle("step", parent=body, spaceAfter=4)
bullet = ParagraphStyle("bullet", parent=body, leftIndent=26, firstLineIndent=-10, spaceAfter=3)

# ---------------------------------------------------------------- math
_parser = MathTextParser("agg")
MATH_DPI = 600


def math_img(tex, size=BODY_SIZE, color=(0, 0, 0)):
    """Render mathtext to PNG; return (path, width_pt, height_pt, depth_pt)."""
    key = hashlib.md5(f"{tex}|{size}|{color}|pad2".encode()).hexdigest()[:16]
    path = os.path.join(MATHDIR, key + ".png")
    with matplotlib.rc_context({"mathtext.fontset": "stix"}):
        r = _parser.parse("$" + tex + "$", dpi=MATH_DPI, prop=FontProperties(size=size))
    img = np.asarray(r.image)
    depth_px = r.depth
    s0 = 72.0 / MATH_DPI
    if (img.shape[0] - depth_px) * s0 > size * 0.9 + 0.5:
        # tall math (fractions): add a thin clear band above and below, so stacked lines never touch
        pad = int(round(1.6 / s0))
        img = np.pad(img, ((pad, pad), (0, 0)))
        depth_px = depth_px + pad
    if not os.path.exists(path):
        h, w = img.shape
        rgba = np.zeros((h, w, 4), dtype=np.uint8)
        rgba[..., 0], rgba[..., 1], rgba[..., 2] = [int(c * 255) for c in color]
        rgba[..., 3] = img
        PILImage.fromarray(rgba, "RGBA").save(path)
    h, w = img.shape
    s = 72.0 / MATH_DPI
    return path, w * s, h * s, depth_px * s


_ASC = [0.0]
_DESC = [0.0]
_NT = [0]


def flat(items):
    """Expand nested KeepTogether objects (nesting breaks ReportLab's height checks)."""
    out = []
    for it in items:
        if isinstance(it, KeepTogether):
            out.extend(flat(it._content))
        else:
            out.append(it)
    return out


class MathPara(Paragraph):
    """Paragraph that counts inline images at the start of a line in that line's height.
    (ReportLab misses an image that is the first word of a wrapped line.)"""

    def breakLines(self, width):
        bl = Paragraph.breakLines(self, width)
        if getattr(bl, "kind", 0) == 1:
            for l in bl.lines:
                for w in getattr(l, "words", []):
                    c = getattr(w, "cbDefn", None)
                    if c is not None and getattr(c, "kind", "") == "img":
                        v = float(getattr(c, "valign", 0) or 0)
                        l.ascent = max(l.ascent, c.height + v)
                        l.descent = min(l.descent, v)
        return bl


def RP(text, style, size=None):
    """Paragraph with rich text; adds space above when tall math (fractions) would poke into the line above."""
    t = rich(text, size or style.fontSize)
    extra = _ASC[0] - style.fontSize * 0.9
    if extra > 0.5:
        # each line gets the leading it needs: lines with fractions open up, plain lines stay normal
        style = ParagraphStyle(style.name + "_x", parent=style, spaceBefore=style.spaceBefore + 1 + extra,
                               leading=style.leading + 3, autoLeading="max")
    return MathPara(t, style)


def rich(text, size=BODY_SIZE, color=(0, 0, 0)):
    """Turn $...$ into inline images. Use \\$ for a literal dollar sign."""
    _ASC[0] = 0.0
    _DESC[0] = 0.0
    _NT[0] = 0
    text = _REF.sub(lambda m_: str(REFS.get(m_.group(1), "?")), text)
    text = text.replace(r"\$", "\x00")
    parts = text.split("$")
    out = []
    for i, p in enumerate(parts):
        if i % 2 == 0:
            out.append(p.replace("\x00", "$").replace("\u2713", '<font name="DejaVu">\u2713</font>'))
        else:
            path, w, h, d = math_img(p.replace("\x00", r"\$"), size, color)
            _ASC[0] = max(_ASC[0], h - d)
            _DESC[0] = max(_DESC[0], d)
            if h - d > size * 0.9 + 0.5:
                _NT[0] += 1
            out.append(f'<img src="{path}" width="{w:.2f}" height="{h:.2f}" valign="{-d:.2f}"/>')
    return "".join(out)


def P(text, style=body):
    return RP(text, style)


def disp(tex, size=12, space=4):
    """Displayed (centered) math."""
    path, w, h, d = math_img(tex, size)
    im = Image(path, width=w, height=h)
    im.hAlign = "CENTER"
    return KeepTogether([Spacer(1, space), im, Spacer(1, space + 2)])


# ---------------------------------------------------------------- counters
class Counter:
    def __init__(self):
        self.fig = 0
        self.tab = 0


CNT = Counter()
REFS = {}
_REF = re.compile(r"\[\[(\w+)\]\]")


def figure(path, caption_text, width=None, keep=None, key=None):
    im = PILImage.open(path)
    w_px, h_px = im.size
    if width is None:
        width = TEXT_W * 0.8
    height = width * h_px / w_px
    img = Image(path, width=width, height=height)
    img.hAlign = "CENTER"
    CNT.fig += 1
    if key:
        REFS[key] = CNT.fig
    cap = Paragraph(rich(f"Figure {CNT.fig}. {caption_text}", 8.5), caption)
    items = [Spacer(1, 3), img, cap]
    if keep:
        items = list(keep) + items
    return KeepTogether(flat(items))


def table(rows, col_widths=None, caption_text=None, header=True, align_left_cols=(), font_size=9.5,
          zebra=True, numbered=True, key=None):
    st = ParagraphStyle("c", parent=cell, fontSize=font_size, leading=font_size * 1.28, autoLeading="max")
    stl = ParagraphStyle("cl", parent=st, alignment=TA_LEFT)
    data = []
    row_extra = {}
    for r_i, row in enumerate(rows):
        nr = []
        for c_i, c in enumerate(row):
            if isinstance(c, Flowable):
                nr.append(c)
            elif header and r_i == 0:
                nr.append(Paragraph(rich(str(c), 9, (1, 1, 1)), cellh))
            elif re.fullmatch(r"\$[^$]+\$", str(c).strip()) and not (header and r_i == 0):
                path, w, h, d = math_img(str(c).strip()[1:-1], font_size)
                im = Image(path, width=w, height=h)
                nr.append(im)
                row_extra[r_i] = max(row_extra.get(r_i, 0), 1.5)
            else:
                nr.append(Paragraph(rich(str(c), font_size), stl if c_i in align_left_cols else st))
                ex = _ASC[0] - font_size * 0.9
                if ex > 0.5:
                    row_extra[r_i] = max(row_extra.get(r_i, 0), ex + 1.5)
        data.append(nr)
    t = Table(data, colWidths=col_widths, hAlign="CENTER")
    cmds = [("GRID", (0, 0), (-1, -1), 0.5, GRID),
            ("VALIGN", (0, 0), (-1, -1), "MIDDLE"), ("ALIGN", (0, 0), (-1, -1), "CENTER"),
            ("TOPPADDING", (0, 0), (-1, -1), 3.5), ("BOTTOMPADDING", (0, 0), (-1, -1), 4.5),
            ("LEFTPADDING", (0, 0), (-1, -1), 5), ("RIGHTPADDING", (0, 0), (-1, -1), 5)]
    for r_i, ex in row_extra.items():
        cmds.append(("TOPPADDING", (0, r_i), (-1, r_i), 3.5 + ex))
        cmds.append(("BOTTOMPADDING", (0, r_i), (-1, r_i), 4.5 + min(ex, 2)))
    if header:
        cmds.append(("BACKGROUND", (0, 0), (-1, 0), NAVY))
    start = 1 if header else 0
    if zebra:
        for i in range(start, len(rows)):
            if (i - start) % 2 == 1:
                cmds.append(("BACKGROUND", (0, i), (-1, i), GRAYROW))
    t.setStyle(TableStyle(cmds))
    items = [Spacer(1, 4), t]
    if caption_text:
        if numbered:
            CNT.tab += 1
            if key:
                REFS[key] = CNT.tab
            caption_text = f"Table {CNT.tab}. {caption_text}"
        items.append(Paragraph(rich(caption_text, 8.5), caption))
    else:
        items.append(Spacer(1, 8))
    return KeepTogether(items)


# ---------------------------------------------------------------- boxes
def box(title, paras, kind="note"):
    bg, bar = {"note": (PEACH, ORANGE), "key": (LIGHTBLUE, NAVY), "green": (LIGHTGREEN, GREEN)}[kind]
    inner = []
    if title:
        inner.append(Paragraph(rich(title), boxtitle))
    for p in paras:
        if isinstance(p, KeepTogether):
            inner.extend(p._content)
        elif isinstance(p, Flowable):
            inner.append(p)
        elif p.startswith("* "):
            inner.append(RP("\u2022 " + p[2:], ParagraphStyle("bb", parent=body, leftIndent=12,
                                                                            firstLineIndent=-8, spaceAfter=3)))
        else:
            inner.append(RP(p, ParagraphStyle("bp", parent=body, spaceAfter=4)))
    # one row per paragraph so a long box can continue on the next page; the title stays with the
    # first paragraph and the last two paragraphs stay together
    groups = [[x] for x in inner]
    if title and len(groups) > 1:
        groups = [groups[0] + groups[1]] + groups[2:]
    if len(groups) > 2:
        groups = groups[:-2] + [groups[-2] + groups[-1]]
    t = Table([[g] for g in groups], colWidths=[TEXT_W - 6])
    n = len(groups)
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg),
                           ("LINEBEFORE", (0, 0), (0, -1), 3.2, bar),
                           ("LEFTPADDING", (0, 0), (-1, -1), 11), ("RIGHTPADDING", (0, 0), (-1, -1), 10),
                           ("TOPPADDING", (0, 0), (-1, -1), 0), ("BOTTOMPADDING", (0, 0), (-1, -1), 0),
                           ("TOPPADDING", (0, 0), (-1, 0), 7), ("BOTTOMPADDING", (0, n - 1), (-1, n - 1), 5)]))
    t.hAlign = "CENTER"
    return SplitBox([Spacer(1, 4), t, Spacer(1, 8)], n)


class SplitBox(KeepTogether):
    """A box kept whole unless it does not fit and at least 120 points are left: then it continues
    on the next page (split between paragraphs)."""

    def __init__(self, flowables, nrows):
        super().__init__(flowables)
        self._nrows = nrows

    def split(self, aW, aH):
        self.wrap(aW, aH)
        S = self._content[:]
        if self._H <= aH:
            return S
        cf = getattr(self, "_frame", None)
        atTop = getattr(cf, "_atTop", False) if cf else False
        import os
        if os.environ.get("SKDEBUG"):
            print("SplitBox", round(self._H), round(aH), self._nrows, atTop)
        if self._nrows >= 3 and aH >= 120 and not atTop and getattr(self, "_allow_split", True):
            return S
        return KeepTogether.split(self, aW, aH)


def band(text, kind="example"):
    if kind == "example":
        bg, bar, fg = LIGHTBLUE, NAVY, NAVY
    else:
        bg, bar, fg = LIGHTGREEN, GREEN, GREEN
    st = ParagraphStyle("band", fontName="Sans-Bold", fontSize=10.5 if kind == "example" else 11.5,
                        leading=14, textColor=fg)
    t = Table([[Paragraph(text, st)]], colWidths=[TEXT_W])
    t.setStyle(TableStyle([("BACKGROUND", (0, 0), (-1, -1), bg),
                           ("LINEBEFORE", (0, 0), (0, -1), 4, bar),
                           ("LEFTPADDING", (0, 0), (-1, -1), 9),
                           ("TOPPADDING", (0, 0), (-1, -1), 4), ("BOTTOMPADDING", (0, 0), (-1, -1), 5)]))
    return t


class Rule(Flowable):
    def __init__(self, width=TEXT_W, color=GRID, thick=0.7, space=6):
        super().__init__()
        self.width, self.color, self.thick, self.space = width, color, thick, space

    def wrap(self, aw, ah):
        # a rule that would land at the top of a new page is dropped
        fr = getattr(self, "_frame", None)
        self._skip = bool(fr is not None and getattr(fr, "_atTop", False))
        return self.width, (0 if self._skip else self.space * 2)

    def draw(self):
        if getattr(self, "_skip", False):
            return
        self.canv.setStrokeColor(self.color)
        self.canv.setLineWidth(self.thick)
        self.canv.line(0, self.space, self.width, self.space)


class SmartKeep(KeepTogether):
    """Keep the whole block on one page when moving it leaves at most max_blank points empty;
    otherwise split, but keep the first head_n items together."""

    def __init__(self, flowables, head, rest, max_blank=250):
        super().__init__(flowables)
        self._head = head
        self._rest = rest
        self._max_blank = max_blank

    def split(self, aW, aH):
        self.wrap(aW, aH)
        S = self._content[:]
        if self._H <= aH:
            return S
        import os
        if os.environ.get("SKDEBUG"):
            import re as _re
            _t = " ".join(getattr(x, "text", "") for x in flat(self._content[:3]) if hasattr(x, "text"))
            for x in flat(self._content[:3]):
                if hasattr(x, "_cellvalues"):
                    _t += str(x._cellvalues)
            _m = _re.search(r"(Worked Example|Checkpoint)[^<,']{0,12}", _t)
            print("SmartKeep split", round(self._H), round(aH), _m.group(0) if _m else _t[:50])
        cf = getattr(self, "_frame", None)
        frameH = cf._height if cf else 680
        atTop = getattr(cf, "_atTop", False) if cf else False
        if self._H <= frameH - 4 and aH <= self._max_blank and not atTop:
            return [self.FrameBreak()] + S
        return [self.NullActionFlowable(), KeepTogether(flat(self._head))] + list(self._rest)


def example(label, title, problem, body_items, max_blank=250, head_n=1):
    """problem: list of strings/flowables; body_items: list of strings/flowables."""
    head = [Spacer(1, 6), band(f"Worked Example {label}&nbsp;&nbsp;&nbsp;{title}")]
    pr = [x if isinstance(x, Flowable) else P(x, step) for x in problem]
    body = [b if isinstance(b, Flowable) else P(b, step) for b in body_items]
    allit = flat(head + [Spacer(1, 4)] + pr + body)
    hd = head + [Spacer(1, 4)] + pr + body[:head_n]
    return [SmartKeep(allit, hd, body[head_n:], max_blank=max_blank), Rule()]


def labeled(lbl, text):
    """A step line: bold label then text, hanging indent."""
    st = ParagraphStyle("lab", parent=body, leftIndent=0, spaceAfter=4)
    return RP(f"<b>{lbl}</b>&nbsp; {text}", st)


def checkpoint(n, problems, subtitle="Your turn: practice problems"):
    """problems: list of (num, text, [parts], extra_flowables_after)"""
    first = problem_flow(*problems[0])
    out = [CondPageBreak(110),
           KeepTogether(flat([Spacer(1, 6), band(f"Checkpoint {n}&nbsp;&nbsp;&nbsp;{subtitle}", "check"),
                              Spacer(1, 5), first[0]]))] + first[1:]
    for pr in problems[1:]:
        out += problem_flow(*pr)
    out.append(Spacer(1, 6))
    return out


def problem_flow(num, text, parts=(), extra=(), before_parts=(), keep_max=5, head=3):
    items = [RP(f"<b>{num}</b>&nbsp;&nbsp;{text}", prob)]
    for f in before_parts:
        items.append(f)
    for i, ptxt in enumerate(parts):
        letter_ = "abcdefghij"[i]
        items.append(RP(f"({letter_})&nbsp;&nbsp;{ptxt}", part))
    items += list(extra)
    if len(items) <= keep_max:
        return [KeepTogether(flat(items))]
    return [KeepTogether(flat(items[:head]))] + items[head:]


def side(left, right, lw):
    """Two columns: text flowables on the left, a figure on the right."""
    left = flat(left)
    if left and isinstance(left[0], Paragraph) and left[0].style.spaceBefore > 0:
        left = [Spacer(1, left[0].style.spaceBefore)] + left
    t = Table([[left, flat(right)]], colWidths=[lw, TEXT_W - lw], hAlign="LEFT")
    t.setStyle(TableStyle([("VALIGN", (0, 0), (-1, -1), "TOP"), ("LEFTPADDING", (0, 0), (-1, -1), 0),
                           ("RIGHTPADDING", (0, 0), (-1, -1), 4), ("TOPPADDING", (0, 0), (-1, -1), 0),
                           ("BOTTOMPADDING", (0, 0), (-1, -1), 0)]))
    return t


def answer(num, text, extra=()):
    items = [RP(f"<b>{num}</b>&nbsp;&nbsp;{text}", prob)]
    for e in extra:
        if isinstance(e, Flowable):
            items.append(e)
        else:
            items.append(RP(e, ParagraphStyle("ans2", parent=body, leftIndent=25, spaceAfter=4)))
    return items


def bullets(lines, style=bullet):
    return [RP("\u2022&nbsp;&nbsp;" + l, style) for l in lines]


# ---------------------------------------------------------------- TOC
class TOCLine(Flowable):
    def __init__(self, text, page):
        super().__init__()
        self.text, self.page = text, page

    def wrap(self, aw, ah):
        self.w = aw
        return aw, 17

    def draw(self):
        c = self.canv
        c.setFont("Sans", 10)
        c.setFillColor(colors.HexColor("#222222"))
        x0 = 8
        c.drawString(x0, 4, self.text)
        tw = pdfmetrics.stringWidth(self.text, "Sans", 10)
        pg = str(self.page)
        pw = pdfmetrics.stringWidth(pg, "Sans", 10)
        c.drawRightString(self.w - 6, 4, pg)
        x = x0 + tw + 8
        end = self.w - 6 - pw - 6
        while x < end:
            c.drawString(x, 4, ".")
            x += 6.5


class Marker(Flowable):
    """Zero-size flowable that records its page number."""
    registry = {}

    def __init__(self, key):
        super().__init__()
        self.key = key

    def wrap(self, aw, ah):
        return 0, 0

    def draw(self):
        Marker.registry[self.key] = self.canv.getPageNumber()


# ---------------------------------------------------------------- document
def build(path, story_fn, header_text, title_meta):
    def on_page(c, doc):
        c.saveState()
        n = c.getPageNumber()
        if n > 1:
            c.setFont("Sans", 9)
            c.setFillColor(GRAYTXT)
            c.drawString(MARGIN, PAGE_H - 36, header_text)
            c.setStrokeColor(RULE)
            c.setLineWidth(0.6)
            c.line(MARGIN, PAGE_H - 40, PAGE_W - MARGIN, PAGE_H - 40)
        c.setFont("Sans", 8.5)
        c.setFillColor(GRAYTXT)
        c.drawCentredString(PAGE_W / 2, 30, f"Page {n}")
        c.restoreState()

    for pass_no in range(2):
        CNT.fig = 0
        CNT.tab = 0
        doc = BaseDocTemplate(path, pagesize=letter, leftMargin=MARGIN, rightMargin=MARGIN,
                              topMargin=58, bottomMargin=54, title=title_meta, author="")
        frame = Frame(MARGIN, 54, TEXT_W, PAGE_H - 58 - 54, id="f", leftPadding=0, rightPadding=0,
                      topPadding=0, bottomPadding=0)
        doc.addPageTemplates([PageTemplate(id="p", frames=[frame], onPage=on_page)])
        story = story_fn(dict(Marker.registry))
        doc.build(story)
    return doc
