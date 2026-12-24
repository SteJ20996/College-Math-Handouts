import numpy as np, matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
from collections import Counter
from data import *
plt.rcParams.update({"font.family":"DejaVu Sans","font.size":10,"axes.spines.top":False,"axes.spines.right":False,
                     "axes.titlesize":11,"axes.titleweight":"bold","savefig.dpi":250})
C1="#2E6DA4"; C2="#D9822B"; EDGE="#1F3A5F"
OUT="build/fig"
def save(fig,name):
    p=f"{OUT}/{name}.png"; fig.savefig(p,bbox_inches="tight",facecolor="white"); plt.close(fig); return p

def dotplot(ax,data,xmin,xmax,step=1,label="",color=C1,ticks=None,ms=9):
    c=Counter(data)
    for v,k in c.items():
        ax.plot([v]*k,[i+1 for i in range(k)],"o",ms=ms,color=color,mec=EDGE,mew=0.6,clip_on=False)
    ax.set_xlim(xmin-step*0.6,xmax+step*0.6); ax.set_ylim(0.3,max(c.values())+0.8)
    ax.spines["left"].set_visible(False); ax.set_yticks([])
    ax.set_xticks(ticks if ticks is not None else np.arange(xmin,xmax+step/2,step))
    ax.set_xlabel(label)

def boxplot_h(ax,data,y=0,color=C1,h=0.5,label=None,modified=True):
    q1,m,q3=quart(data); lo,hi=fences(data)
    inl=[x for x in data if lo<=x<=hi] if modified else data
    wl,wh=min(inl),max(inl)
    ax.add_patch(plt.Rectangle((q1,y-h/2),q3-q1,h,fc=color,ec=EDGE,lw=1.2,alpha=0.35))
    ax.add_patch(plt.Rectangle((q1,y-h/2),q3-q1,h,fc="none",ec=EDGE,lw=1.2))
    ax.plot([m,m],[y-h/2,y+h/2],color=EDGE,lw=2.2)
    ax.plot([wl,q1],[y,y],color=EDGE,lw=1.2); ax.plot([q3,wh],[y,y],color=EDGE,lw=1.2)
    ax.plot([wl,wl],[y-h/4,y+h/4],color=EDGE,lw=1.2); ax.plot([wh,wh],[y-h/4,y+h/4],color=EDGE,lw=1.2)
    if modified:
        for x in data:
            if x<lo or x>hi: ax.plot(x,y,"*",ms=11,color=C2,mec=EDGE,mew=0.5)

def fig_transport():
    k=list(transport); v=[transport[x] for x in k]
    fig,(a,b)=plt.subplots(1,2,figsize=(8.2,3.3),gridspec_kw={"width_ratios":[1.15,1]})
    bars=a.bar(k,v,color=C1,ec=EDGE,width=0.6)
    for r,x in zip(bars,v): a.text(r.get_x()+r.get_width()/2,x+0.4,str(x),ha="center",fontsize=9)
    a.set_ylabel("Number of students"); a.set_xlabel("How students get to school"); a.set_ylim(0,21)
    a.set_title("Bar chart"); a.set_yticks(range(0,21,4))
    cols=["#2E6DA4","#D9822B","#4E9A6A","#8E6BB0","#B0B0B0"]
    w,t,at=b.pie(v,labels=k,colors=cols,autopct=lambda p:f"{p:.0f}%",startangle=90,counterclock=False,
                 wedgeprops={"ec":"white","lw":1.5},textprops={"fontsize":9})
    for x in at: x.set_color("white"); x.set_fontweight("bold")
    b.set_title("Pie chart"); b.axis("equal")
    return save(fig,"transport")

def fig_carcolor():
    k=list(carcolor); v=[carcolor[x] for x in k]
    fig,a=plt.subplots(figsize=(5.6,2.9))
    a.bar(k,v,color=C1,ec=EDGE,width=0.6); a.set_ylim(0,0.35); a.set_yticks(np.arange(0,0.36,0.05))
    a.set_ylabel("Relative frequency"); a.set_xlabel("Car color"); a.grid(axis="y",ls=":",lw=0.7); a.set_axisbelow(True)
    a.set_title("Colors of 200 cars in a parking lot")
    return save(fig,"carcolor")

def fig_misleading():
    fig,a=plt.subplots(figsize=(3.6,2.9))
    a.bar(["Store A","Store B"],[48,52],color=[C1,C2],ec=EDGE,width=0.55); a.set_ylim(46,53)
    a.set_ylabel("Sales (thousands of dollars)"); a.set_title("Monthly sales")
    return save(fig,"misleading")

def fig_quiz():
    fig,a=plt.subplots(figsize=(5.6,2.2))
    dotplot(a,quiz,0,10,label="Quiz score (out of 10)"); a.set_title("Quiz scores of 20 students")
    return save(fig,"quiz_dot")

def hist_bins(ax,data,edges,color=C1,label="",ylabel="Frequency"):
    ax.hist(data,bins=edges,color=color,ec=EDGE,lw=1)
    ax.set_xticks(edges); ax.set_xlabel(label); ax.set_ylabel(ylabel)
    ax.yaxis.set_major_locator(matplotlib.ticker.MaxNLocator(integer=True))

def fig_texts():
    fig,a=plt.subplots(figsize=(5.8,2.9))
    hist_bins(a,texts,list(range(0,141,20)),label="Number of text messages sent in one day",ylabel="Number of students")
    a.set_title("Text messages sent by 30 students"); a.set_ylim(0,11)
    return save(fig,"texts_hist")

def fig_shapes():
    rng=np.random.default_rng(7)
    fig,ax=plt.subplots(2,3,figsize=(8.2,4.6))
    def h(a,d,title,bins=14,rng_=None):
        a.hist(d,bins=bins,range=rng_,color=C1,ec=EDGE,lw=0.8); a.set_title(title,fontsize=10); a.set_yticks([]); a.set_xticks([])
        a.spines["left"].set_visible(False)
    h(ax[0,0],rng.normal(50,10,3000),"Symmetric, single peak",bins=16,rng_=(15,85))
    h(ax[0,1],rng.gamma(2,8,3000),"Skewed right (long tail right)",bins=16,rng_=(0,80))
    h(ax[0,2],100-rng.gamma(2,8,3000),"Skewed left (long tail left)",bins=16,rng_=(20,100))
    h(ax[1,0],rng.uniform(0,10,3000),"Uniform (roughly flat)",bins=10,rng_=(0,10))
    h(ax[1,1],np.concatenate([rng.normal(30,5,1500),rng.normal(60,5,1500)]),"Bimodal (two peaks)",bins=18,rng_=(10,80))
    d=np.concatenate([rng.normal(30,5,600),[62]*25])
    h(ax[1,2],d,"Gap and an outlier",bins=20,rng_=(10,70))
    ax[1,2].annotate("outlier",xy=(62,30),xytext=(0.80,0.55),textcoords="axes fraction",ha="center",arrowprops=dict(arrowstyle="->",color=C2),color=C2,fontsize=9)
    fig.tight_layout()
    return save(fig,"shapes")

def fig_sleep():
    fig,a=plt.subplots(figsize=(5.8,2.4))
    dotplot(a,sleep,3,10,step=0.5,label="Hours of sleep last night",ticks=np.arange(3,10.1,1),ms=8)
    a.set_title("Hours of sleep for 25 students")
    return save(fig,"sleep_dot")

def fig_meanmed():
    from math import gamma
    fig,ax=plt.subplots(1,3,figsize=(8.2,2.6))
    x=np.linspace(0,100,600)
    def gpdf(t,k,th): return np.where(t>0,t**(k-1)*np.exp(-t/th)/(gamma(k)*th**k),0)
    ys=[np.exp(-(x-50)**2/200), gpdf(x,2.5,10), gpdf(100-x,2.5,10)]
    titles=["Symmetric","Skewed right","Skewed left"]
    from scipy_free import gmed
    mm=[(50,50),(25,gmed(2.5,10)),(75,100-gmed(2.5,10))]  # mean, approx median
    for a,y,t,(mean,medn) in zip(ax,ys,titles,mm):
        y=y/y.max(); a.fill_between(x,y,color=C1,alpha=0.3); a.plot(x,y,color=EDGE)
        a.set_yticks([]); a.set_xticks([]); a.spines["left"].set_visible(False); a.set_ylim(0,1.45); a.set_title(t)
        if t=="Symmetric":
            a.axvline(50,color=C2,lw=1.6); a.text(50,1.18,"mean = median",ha="center",fontsize=9,color=C2,bbox=dict(fc="white",ec="none",pad=1))
        else:
            a.axvline(mean,color=C2,lw=1.6); a.axvline(medn,color=EDGE,lw=1.6,ls="--")
            right_is_mean = mean>medn
            a.text(mean+(1.5 if right_is_mean else -1.5),1.22,"mean",ha="left" if right_is_mean else "right",fontsize=9,color=C2)
            a.text(medn+(-1.5 if right_is_mean else 1.5),1.22,"median",ha="right" if right_is_mean else "left",fontsize=9,color=EDGE)
    fig.tight_layout()
    return save(fig,"meanmed")

def fig_runners():
    fig,a=plt.subplots(figsize=(5.6,2.8))
    for lo,hi,k in runners_bins: a.bar(lo,k,width=hi-lo,align="edge",color=C1,ec=EDGE)
    a.set_xticks(range(20,56,5)); a.set_xlabel("Age (years)"); a.set_ylabel("Number of runners"); a.set_yticks(range(0,13,2))
    a.set_title("Ages of runners in a race"); a.grid(axis="y",ls=":",lw=0.7); a.set_axisbelow(True)
    return save(fig,"runners")

def fig_calls():
    fig,a=plt.subplots(figsize=(6.6,2.3))
    boxplot_h(a,calls,0,h=0.6)
    q1,m,q3=quart(calls)
    for x,s,yy in [(2,"min = 2",-0.75),(q1,"Q1 = 3.5",0.55),(m,"median = 6.5",-0.75),(q3,"Q3 = 10",0.55),(14,"largest non-outlier = 14",-0.75),(29,"outlier = 29",0.55)]:
        a.annotate(s,xy=(x,0.32 if yy>0 else -0.32),xytext=(x,yy),ha="center",fontsize=8.5,arrowprops=dict(arrowstyle="-",color="#888",lw=0.7))
    a.axvline(19.75,color=C2,ls=":",lw=1.2); a.text(19.9,0.85,"upper fence = 19.75",fontsize=8.5,color=C2)
    a.set_ylim(-1,1.05); a.set_yticks([]); a.spines["left"].set_visible(False); a.set_xlim(0,31); a.set_xticks(range(0,31,2))
    a.set_xlabel("Length of phone call (minutes)")
    return save(fig,"calls_box")

def fig_box_ages():
    fig,a=plt.subplots(figsize=(5.8,1.6))
    # draw from summary 18,25,31,42,67 (no outliers marked)
    y=0;h=0.6
    a.add_patch(plt.Rectangle((25,-h/2),17,h,fc=C1,alpha=0.35,ec=EDGE)); a.add_patch(plt.Rectangle((25,-h/2),17,h,fc="none",ec=EDGE,lw=1.2))
    a.plot([31,31],[-h/2,h/2],color=EDGE,lw=2.2); a.plot([18,25],[0,0],color=EDGE); a.plot([42,67],[0,0],color=EDGE)
    for x in (18,67): a.plot([x,x],[-h/4,h/4],color=EDGE)
    a.set_ylim(-0.6,0.6); a.set_yticks([]); a.spines["left"].set_visible(False); a.set_xlim(15,70); a.set_xticks(range(15,71,5))
    a.set_xlabel("Age (years)"); a.set_title("Ages of members of a hiking club")
    return save(fig,"ages_box")

def par_box(datas,names,xlabel,title,xt,name,figsize=(6.4,2.4)):
    fig,a=plt.subplots(figsize=figsize)
    cols=[C1,C2,"#4E9A6A"]
    for i,(d,n) in enumerate(zip(datas,names)):
        boxplot_h(a,d,y=len(datas)-1-i,color=cols[i],h=0.5)
    a.set_yticks(range(len(datas))); a.set_yticklabels(names[::-1]); a.set_ylim(-0.6,len(datas)-0.4)
    a.set_xticks(xt); _pd=0.025*(xt[-1]-xt[0]); a.set_xlim(xt[0]-_pd,xt[-1]+_pd); a.set_xlabel(xlabel); a.set_title(title)
    a.grid(axis="x",ls=":",lw=0.6); a.set_axisbelow(True)
    return save(fig,name)

def fig_matching():
    rng=np.random.default_rng(3)
    A=np.round(rng.gamma(2.2,6,400)+5,1)          # skewed right
    B=np.round(rng.normal(40,6,400),1)            # symmetric
    Cc=np.round(80-rng.gamma(2.2,6,400),1)        # skewed left
    A=A[A<=75]; Cc=Cc[Cc>=5]
    fig,ax=plt.subplots(2,3,figsize=(8.2,4.4),gridspec_kw={"height_ratios":[1.4,1]})
    for a,d,t in zip(ax[0],[A,B,Cc],["Histogram A","Histogram B","Histogram C"]):
        a.hist(d,bins=np.arange(0,81,5),color=C1,ec=EDGE,lw=0.8); a.set_title(t); a.set_yticks([]); a.spines["left"].set_visible(False)
        a.set_xticks(range(0,81,20)); a.set_xlim(0,80)
    order=[Cc,A,B]   # boxplot 1 = C, 2 = A, 3 = B
    for a,d,t in zip(ax[1],order,["Boxplot 1","Boxplot 2","Boxplot 3"]):
        boxplot_h(a,list(d),0,h=0.6,modified=False); a.set_ylim(-0.6,0.6); a.set_yticks([]); a.spines["left"].set_visible(False)
        a.set_xticks(range(0,81,20)); a.set_xlim(0,80); a.set_title(t)
    fig.tight_layout()
    return save(fig,"matching"), (A,B,Cc)

def fig_puzzle():
    fig,(a,b)=plt.subplots(2,1,figsize=(6.2,3.4),gridspec_kw={"height_ratios":[1.7,1]},sharex=True)
    dotplot(a,puzzle,10,34,step=1,ticks=range(10,35,2),ms=7); a.set_title("Times for 22 people to finish a puzzle")
    boxplot_h(b,puzzle,0,h=0.6); b.set_ylim(-0.6,0.6); b.set_yticks([]); b.spines["left"].set_visible(False)
    b.set_xlabel("Time (minutes)"); b.set_xticks(range(10,35,2))
    fig.tight_layout()
    return save(fig,"puzzle")

def fig_books():
    fig,a=plt.subplots(figsize=(5.8,2.3))
    dotplot(a,books,0,15,label="Number of books read over the summer",ms=8); a.set_title("Books read by 20 students")
    return save(fig,"books_dot")

# answer figures
def fig_ans_sib():
    fig,a=plt.subplots(figsize=(4.6,2.1)); dotplot(a,sib,0,4,label="Number of siblings"); return save(fig,"ans_sib")
def fig_ans_apples():
    fig,a=plt.subplots(figsize=(5.4,2.6))
    hist_bins(a,apples,list(range(140,221,10)),label="Weight (grams)",ylabel="Number of apples"); a.set_title("Weights of 25 apples")
    return save(fig,"ans_apples")
def fig_ans_p71():
    fig,a=plt.subplots(figsize=(5.6,1.5)); boxplot_h(a,p71,0,h=0.6)
    a.set_ylim(-0.6,0.6); a.set_yticks([]); a.spines["left"].set_visible(False); a.set_xticks(range(10,42,2)); a.set_xlim(10,42); a.set_xlabel("Value")
    return save(fig,"ans_p71")
def fig_ans_example71_texts():
    fig,a=plt.subplots(figsize=(6.2,1.6)); boxplot_h(a,texts,0,h=0.6)
    a.set_ylim(-0.6,0.6); a.set_yticks([]); a.spines["left"].set_visible(False); a.set_xticks(range(0,141,10)); a.set_xlim(0,135)
    a.set_xlabel("Number of text messages sent in one day")
    return save(fig,"texts_box")
