import os, hashlib, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from matplotlib import mathtext
from matplotlib.font_manager import FontProperties
from reportlab.lib.pagesizes import letter
from reportlab.lib.units import inch
from reportlab.lib import colors
from reportlab.lib.styles import ParagraphStyle
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfbase import pdfmetrics
from reportlab.pdfbase.ttfonts import TTFont
from reportlab.platypus import (BaseDocTemplate, PageTemplate, Frame, Paragraph, Spacer, Table,
    TableStyle, Image, KeepTogether, PageBreak, CondPageBreak, Flowable)
from reportlab.platypus.tableofcontents import TableOfContents

FD="/usr/share/fonts/truetype/liberation/"
pdfmetrics.registerFont(TTFont("Serif", FD+"LiberationSerif-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Serif-B", FD+"LiberationSerif-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Serif-I", FD+"LiberationSerif-Italic.ttf"))
pdfmetrics.registerFont(TTFont("Serif-BI", FD+"LiberationSerif-BoldItalic.ttf"))
pdfmetrics.registerFont(TTFont("Sans", FD+"LiberationSans-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Sans-B", FD+"LiberationSans-Bold.ttf"))
pdfmetrics.registerFont(TTFont("Mono", FD+"LiberationMono-Regular.ttf"))
pdfmetrics.registerFont(TTFont("Mono-B", FD+"LiberationMono-Bold.ttf"))
from reportlab.lib.fonts import addMapping
addMapping("Serif",0,0,"Serif"); addMapping("Serif",1,0,"Serif-B"); addMapping("Serif",0,1,"Serif-I"); addMapping("Serif",1,1,"Serif-BI")
addMapping("Sans",0,0,"Sans"); addMapping("Sans",1,0,"Sans-B"); addMapping("Sans",0,1,"Sans"); addMapping("Sans",1,1,"Sans-B")
addMapping("Mono",0,0,"Mono"); addMapping("Mono",1,0,"Mono-B"); addMapping("Mono",0,1,"Mono"); addMapping("Mono",1,1,"Mono-B")

matplotlib.rcParams["mathtext.fontset"]="stix"
matplotlib.rcParams["font.family"]="DejaVu Sans"
NAVY=colors.HexColor("#1F3A5F"); BLUE=colors.HexColor("#2E6DA4"); LIGHT=colors.HexColor("#E8F0F8")
GREEN=colors.HexColor("#2F7D4F"); LGREEN=colors.HexColor("#E9F5EE"); ORANGE=colors.HexColor("#B4572B"); LORANGE=colors.HexColor("#FBEFE7")
GRAY=colors.HexColor("#555555"); LGRAY=colors.HexColor("#F2F2F2")
MDIR="build/math"; FDIR="build/fig"; os.makedirs(MDIR,exist_ok=True); os.makedirs(FDIR,exist_ok=True)
_parser=mathtext.MathTextParser("agg")
FS=11  # body size
DPI=600
def mimg(tex, size=FS, white=False):
    """render $tex$ -> (path, width_pt, height_pt, depth_pt)"""
    key=hashlib.md5((tex+str(size)+("w" if white else "")).encode()).hexdigest()[:16]
    p=f"{MDIR}/{key}.png"
    prop=FontProperties(size=size)
    r=_parser.parse("$"+tex+"$", dpi=DPI, prop=prop)
    w,h,d=r.width,r.height,r.depth
    import numpy as np
    from PIL import Image as PI
    a=np.asarray(r.image)
    if not os.path.exists(p):
        rgba=np.zeros(a.shape+(4,),dtype=np.uint8); rgba[...,3]=a
        if white: rgba[...,:3]=255
        PI.fromarray(rgba,"RGBA").save(p)
    ih,iw=a.shape
    sc=72/DPI
    return p, iw*sc, ih*sc, (d+ (ih-h-d)*0)*sc
def M(tex, size=FS, white=False):
    p,w,h,d=mimg(tex,size,white)
    return f'<img src="{p}" width="{w:.2f}" height="{h:.2f}" valign="{-d:.2f}"/>'
