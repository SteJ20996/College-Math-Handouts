import re
from lib import *
W,H=letter; LM=RM=0.85*inch; TM=0.8*inch; BM=0.8*inch
TW=W-LM-RM
SS={}
def sty(name,**k):
    base=dict(fontName="Serif",fontSize=FS,leading=15,autoLeading="max",spaceAfter=5,allowWidows=0,allowOrphans=0)
    base.update(k); SS[name]=ParagraphStyle(name,**base); return SS[name]
sty("body",alignment=TA_LEFT)
sty("bodyi",leftIndent=14)
sty("small",fontSize=9.5,leading=12.5)
sty("h1",fontName="Sans-B",fontSize=17,leading=21,textColor=NAVY,spaceBefore=4,spaceAfter=8)
sty("h2",fontName="Sans-B",fontSize=13,leading=17,textColor=BLUE,spaceBefore=10,spaceAfter=5)
sty("h3",fontName="Sans-B",fontSize=11.5,leading=15,textColor=NAVY,spaceBefore=6,spaceAfter=3)
sty("title",fontName="Sans-B",fontSize=25,leading=31,textColor=NAVY,alignment=TA_CENTER,spaceAfter=6)
sty("subtitle",fontName="Sans",fontSize=13,leading=18,textColor=BLUE,alignment=TA_CENTER,spaceAfter=4)
sty("cell",fontSize=10,leading=13,spaceAfter=0,alignment=TA_CENTER)
sty("cellL",fontSize=10,leading=13,spaceAfter=0)
sty("cellH",fontName="Sans-B",fontSize=9.5,leading=12,spaceAfter=0,alignment=TA_CENTER,textColor=colors.white)
sty("item",leftIndent=22,firstLineIndent=-22,spaceAfter=4)
sty("sub",leftIndent=40,firstLineIndent=-18,spaceAfter=3)
sty("cap",fontName="Sans",fontSize=9,leading=11,textColor=GRAY,alignment=TA_CENTER,spaceAfter=8)
sty("toc",fontName="Sans",fontSize=11,leading=17)

pdfmetrics.registerFont(TTFont("DJ","/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf"))
_ASC=[0.0]; _DSC=[0.0]
def mt(s,size=FS,white=False):
    """convert {{tex}} to inline images; keep reportlab markup"""
    _ASC[0]=0.0; _DSC[0]=0.0
    out=[]; i=0
    while True:
        j=s.find("{{",i)
        if j<0: out.append(s[i:]); break
        out.append(s[i:j]); k=j+2; depth=2
        while depth>0:
            c=s[k]
            if c=="{": depth+=1
            elif c=="}": depth-=1
            k+=1
        _p,_w,_h,_d=mimg(s[j+2:k-2],size,white); _ASC[0]=max(_ASC[0],_h-_d); _DSC[0]=max(_DSC[0],_d)
        out.append(M(s[j+2:k-2],size,white)); i=k
    return "".join(out).replace("✓",'<font name="DJ" color="#2F7D4F">✓</font>')
def P(s,st="body",size=None,**kw):
    stl=SS[st]
    txt=mt(s, size or stl.fontSize, white=(st=="cellH"))
    extra=_ASC[0]-stl.fontSize*0.85
    if extra>0.5:
        lead=max(stl.leading,_ASC[0]+_DSC[0]+2.5)
        stl=ParagraphStyle(stl.name+"_x",parent=stl,spaceBefore=stl.spaceBefore+extra,leading=lead,autoLeading="off")
    return Paragraph(txt, stl)
def D(tex,size=12.5,space=4):
    """display formula centered"""
    p,w,h,d=mimg(tex,size)
    im=Image(p,width=w,height=h); im.hAlign="CENTER"
    return [Spacer(1,space),im,Spacer(1,space+2)]
def Fig(path,width,cap=None):
    from PIL import Image as PI
    iw,ih=PI.open(path).size; h=width*ih/iw
    im=Image(path,width=width,height=h); im.hAlign="CENTER"
    out=[Spacer(1,3),im]
    if cap: out.append(P(cap,"cap"))
    else: out.append(Spacer(1,6))
    return [KeepTogether(out)]

def Tbl(rows,colw=None,header=True,align="CENTER",left_cols=(),hcolor=NAVY,zebra=True,fs=None):
    data=[]
    for i,r in enumerate(rows):
        rr=[]
        for j,c in enumerate(r):
            if isinstance(c,str):
                if header and i==0: st="cellH"
                elif j in left_cols: st="cellL"
                else: st="cell"
                rr.append(P(c,st))
            else: rr.append(c)
        data.append(rr)
    t=Table(data,colWidths=colw,hAlign=align,repeatRows=1 if header else 0)
    padx=[]
    for i,r in enumerate(data):
        ex=0
        for c in r:
            if isinstance(c,Paragraph) and c.style.name.endswith("_x"):
                ex=max(ex,c.style.spaceBefore-SS[c.style.name[:-2]].spaceBefore)
        if ex>0: padx.append(("TOPPADDING",(0,i),(-1,i),3.5+ex))
    ts=[("GRID",(0,0),(-1,-1),0.6,colors.HexColor("#9AA9B8")),("VALIGN",(0,0),(-1,-1),"MIDDLE"),
        ("TOPPADDING",(0,0),(-1,-1),3.5),("BOTTOMPADDING",(0,0),(-1,-1),3.5),("LEFTPADDING",(0,0),(-1,-1),5),("RIGHTPADDING",(0,0),(-1,-1),5)]
    ts+=padx
    if header: ts.append(("BACKGROUND",(0,0),(-1,0),hcolor))
    if zebra:
        for i in range(1 if header else 0,len(rows)):
            if (i%2==0): ts.append(("BACKGROUND",(0,i),(-1,i),LGRAY))
    t.setStyle(TableStyle(ts))
    if len(rows)<=12: return [Spacer(1,3),KeepTogether([t]),Spacer(1,8)]
    return [Spacer(1,3),t,Spacer(1,8)]

def Stem(rows,key,title=None,widths=(34,200)):
    """rows: list of (stem, leaves string). Monospace stem-and-leaf."""
    st=ParagraphStyle("stm",fontName="Mono",fontSize=10.5,leading=13.5,spaceAfter=0)
    data=[[Paragraph(f"<b>{s}</b>",ParagraphStyle("sr",parent=st,alignment=2)),Paragraph(l.replace(" ","&nbsp;"),st)] for s,l in rows]
    t=Table(data,colWidths=list(widths),hAlign="CENTER")
    t.setStyle(TableStyle([("LINEAFTER",(0,0),(0,-1),1.1,NAVY),("TOPPADDING",(0,0),(-1,-1),1),("BOTTOMPADDING",(0,0),(-1,-1),1.5),
                           ("LEFTPADDING",(1,0),(1,-1),7),("RIGHTPADDING",(0,0),(0,-1),6)]))
    out=[Spacer(1,3)]
    if title: out.append(P(f"<b>{title}</b>","cap"))
    out+= [t,P(f"Key: {key}","cap")]
    return [KeepTogether(out)]

def Stem2(rows,key,ltitle,rtitle):
    """back-to-back: rows (left leaves, stem, right leaves)"""
    st=ParagraphStyle("stm2",fontName="Mono",fontSize=10.5,leading=13.5,spaceAfter=0)
    sr=ParagraphStyle("sr2",parent=st,alignment=2); sc=ParagraphStyle("sc2",parent=st,alignment=1)
    hd=ParagraphStyle("hd2",fontName="Sans-B",fontSize=9.5,leading=12)
    data=[[Paragraph(ltitle,ParagraphStyle("h",parent=hd,alignment=2)),Paragraph("",hd),Paragraph(rtitle,hd)]]
    for l,s,r in rows:
        data.append([Paragraph(l.replace(" ","&nbsp;"),sr),Paragraph(f"<b>{s}</b>",sc),Paragraph(r.replace(" ","&nbsp;"),st)])
    t=Table(data,colWidths=[130,30,130],hAlign="CENTER")
    t.setStyle(TableStyle([("LINEBEFORE",(1,1),(1,-1),1.1,NAVY),("LINEAFTER",(1,1),(1,-1),1.1,NAVY),
        ("TOPPADDING",(0,0),(-1,-1),1),("BOTTOMPADDING",(0,0),(-1,-1),1.5)]))
    return [KeepTogether([Spacer(1,3),t,P(f"Key: {key}","cap")])]

class Bar(Flowable):
    """colored label bar"""
    def __init__(self,text,fg,bg,w=None,size=11):
        super().__init__(); self.text=text; self.fg=fg; self.bg=bg; self.w=w or TW; self.size=size
    def wrap(self,aw,ah): return (self.w,self.size+9)
    def draw(self):
        c=self.canv; c.setFillColor(self.bg); c.roundRect(0,0,self.w,self.size+9,3,fill=1,stroke=0)
        c.setFillColor(self.fg); c.rect(0,0,4,self.size+9,fill=1,stroke=0)
        c.setFont("Sans-B",self.size); c.drawString(10,4.5,self.text)

def Example(num,title):
    return [CondPageBreak(1.6*inch),Spacer(1,4),Bar(f"Worked Example {num}   {title}",NAVY,LIGHT),Spacer(1,5)]
def Practice(num,title="Practice"):
    return [CondPageBreak(1.6*inch),Spacer(1,6),Bar(f"Checkpoint {num}   Your turn: practice problems",GREEN,LGREEN),Spacer(1,5)]
def Box(title,lines,fg=ORANGE,bg=LORANGE):
    """key idea box: non-splitting single cell table"""
    inner=[P(f"<b>{title}</b>","body")]+[P(l,"body") if isinstance(l,str) else l for l in lines]
    t=Table([[inner]],colWidths=[TW-6],hAlign="CENTER")
    t.setStyle(TableStyle([("BACKGROUND",(0,0),(-1,-1),bg),("LINEBEFORE",(0,0),(0,-1),3,fg),
        ("LEFTPADDING",(0,0),(-1,-1),10),("RIGHTPADDING",(0,0),(-1,-1),10),("TOPPADDING",(0,0),(-1,-1),6),("BOTTOMPADDING",(0,0),(-1,-1),4)]))
    return [Spacer(1,4),t,Spacer(1,8)]
def Step(lbl,text): return P(f"<b>{lbl}</b>&nbsp; {text}","item")
def Q(num,text): return P(f"<b>{num}</b>&nbsp;&nbsp;{text}","item")
def S(lbl,text): return P(f"({lbl})&nbsp; {text}","sub")
class _Rule(Flowable):
    def wrap(self,aW,aH):
        self.skip = aH >= (H-TM-BM)-2
        return (aW,0 if self.skip else 10)
    def draw(self):
        if self.skip: return
        c=self.canv; c.setStrokeColor(colors.HexColor("#9AA9B8")); c.setLineWidth(0.6); c.line(0,6,TW,6)
def endrule(): return [_Rule()]

class Doc(BaseDocTemplate):
    def __init__(self,fn,**kw):
        super().__init__(fn,pagesize=letter,leftMargin=LM,rightMargin=RM,topMargin=TM,bottomMargin=BM,
                         title="Statistics Handout 1: Exploring One-Variable Data",author="",**kw)
        fr=Frame(LM,BM,TW,H-TM-BM,id="f",leftPadding=0,rightPadding=0,topPadding=0,bottomPadding=0)
        self.addPageTemplates([PageTemplate(id="p",frames=[fr],onPage=self.deco)])
    def deco(self,c,doc):
        c.saveState()
        if doc.page>1:
            c.setFont("Sans",8.5); c.setFillColor(GRAY)
            c.drawString(LM,H-0.5*inch,"Statistics Handout 1  |  Exploring One-Variable Data")
            c.setStrokeColor(colors.HexColor("#C5D0DB")); c.setLineWidth(0.5); c.line(LM,H-0.55*inch,W-RM,H-0.55*inch)
        c.setFont("Sans",9); c.setFillColor(GRAY); c.drawCentredString(W/2,0.45*inch,f"Page {doc.page}")
        c.restoreState()
    def afterFlowable(self,f):
        if isinstance(f,Paragraph) and f.style.name in ("h1",):
            self.notify("TOCEntry",(0,f.getPlainText(),self.page))
