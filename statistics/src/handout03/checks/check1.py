import os, sys, math
import numpy as np
os.environ["HANDOUT_BUILD"]="/tmp/h3build"
sys.path.insert(0,os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
import matplotlib; matplotlib.use("Agg")
from data3 import *
import figures as F
bad=[]
def ok(name, got, want, tol):
    flag = abs(got-want) <= tol
    if not flag: bad.append(name)
    print(("OK  " if flag else "BAD ")+f"{name}: got {got:.5g} want {want}")
L=lambda x,y: linreg(np.array(x,float),np.array(y,float))
# CP1
ok("1.1a",78/240,0.325,5e-4); ok("1.1b",96/240,0.40,1e-9)
ok("1.2c",54/78,0.692,5e-4)
ok("1.5b",216/392,0.551,5e-4)
ok("M1a",138/200,0.69,1e-9); ok("M1b1",72/90,0.8,1e-9); ok("M1b2",66/110,0.6,1e-9)
# CP2 figure data
rng=np.random.default_rng(5); w=np.round(rng.uniform(2.2,4.8,18),2); m=50-6.4*w+rng.normal(0,2,18)
W=np.r_[w,3.1]; M=np.r_[m,50]; print("2.3 r all", np.corrcoef(W,M)[0,1], "r without", np.corrcoef(w,m)[0,1], "pred at 3.1", 50-6.4*3.1)
rng=np.random.default_rng(8); k=np.arange(1,13); tm=3+9*np.exp(-0.35*(k-1))+rng.normal(0,0.35,12); print("2.4 tail", np.round(tm,2))
rng=np.random.default_rng(21); hk=rng.uniform(118,135,12); wk=25+0.45*(hk-125)+rng.normal(0,2.2,12); ha=rng.uniform(155,188,14); wa=72+0.8*(ha-170)+rng.normal(0,6,14)
print("2.5 kids h",hk.min().round(1),hk.max().round(1),"w",wk.min().round(1),wk.max().round(1),"r",np.corrcoef(hk,wk)[0,1].round(3))
print("2.5 adults h",ha.min().round(1),ha.max().round(1),"w",wa.min().round(1),wa.max().round(1),"r",np.corrcoef(ha,wa)[0,1].round(3),"all r",np.corrcoef(np.r_[hk,ha],np.r_[wk,wa])[0,1].round(3))
d=L(TEMP,HOTSOLD); print("2.2/4.4 r",d["r"]); ok("4.4a",d["a"],150.1429,5e-5); ok("4.4b",d["b"],-1.3786,5e-5); ok("4.4c",150.14-1.379*62,64.6,0.05)
# CP3
for lab,r,sd in [("A",0.75,41),("B",-0.4,42),("C",-0.95,43),("D",0.1,44)]:
    x,y=F.with_r(35,r,sd); print("3.1",lab,round(np.corrcoef(x,y)[0,1],3))
d=L(CP32_X if 'CP32_X' in dir() else [1,2,3,4,5],[3,5,4,8,10]); ok("3.2 r",d["r"],0.9220,5e-5)
ok("3.2 sx",math.sqrt(2.5),1.581,5e-4); ok("3.2 sy",math.sqrt(8.5),2.915,5e-4); ok("3.2 r hand",17/(4*1.581*2.915),0.922,5e-4)
x=[1,2,3,4,5,6]; y=[2,3,5,4,6,7]; ok("3.5a",np.corrcoef(x,y)[0,1],0.943,5e-4); ok("3.5b",np.corrcoef(x+[12],y+[2])[0,1],-0.040,5e-4)
# examples
d=L(STUDY_X,STUDY_Y); ok("Ex3.1 r",d["r"],0.9847,5e-5); ok("Ex4.3 b",d["b"],4.2308,5e-5); ok("Ex4.3 a",d["a"],57.0769,5e-5); ok("CP5.5 s",d["s"],2.21,5e-3)
xs=np.array(STUDY_X); ys=np.array(STUDY_Y); print("Ex3.1 xbar sx ybar sy", xs.mean(), xs.std(ddof=1).round(4), ys.mean(), ys.std(ddof=1).round(4))
zx=(xs-xs.mean())/2.550; zy=(ys-74)/10.954; print("Ex3.1 products", np.round(np.round(zx,3)*np.round(zy,3),3), "sum", round(sum(np.round(np.round(zx,3)*np.round(zy,3),3)),3), "r", sum(np.round(np.round(zx,3)*np.round(zy,3),3))/4)
ok("Ex4.3 hand b",0.985*10.954/2.550,4.231,5e-4); ok("Ex4.3 hand a",74-4.231*4,57.076,1e-3)
yh=57.08+4.231*xs; print("CP5.5 yhat",np.round(yh,2),"res",np.round(ys-np.round(yh,2),2),"SS",np.round((ys-np.round(yh,2))**2,3), (ys-np.round(yh,2)).__pow__(2).sum())
d=L(AGE,PRICE); ok("car a",d["a"],25.5185,5e-4); ok("car b",d["b"],-1.3868,5e-4); ok("car r",d["r"],-0.978,5e-4); ok("car r2",d["r2"],0.957,5e-4); ok("car s",d["s"],0.954,5e-4)
ok("Ex4.1c",25.52-1.387*4,19.972,1e-6); ok("Ex4.1d",25.52-1.387*20,-2.22,1e-6); ok("Ex5.1b",19.6-(25.52-1.387*5),1.015,1e-6)
ok("Ex4.2a b",0.6*12/10,0.72,1e-9); ok("Ex4.2a a",75-0.72*72,23.16,1e-9); ok("Ex4.2b",23.16+0.72*90,87.96,1e-9); ok("Ex4.2c z",(87.96-75)/12,1.08,1e-9)
d=L(ARM,HT); ok("arm a",d["a"],6.894,5e-4); ok("arm b",d["b"],0.96359,5e-6); ok("arm s",d["s"],2.06624,5e-6); ok("arm R2",d["r2"],0.962,5e-4); ok("6.1c",169-(6.894+0.96359*170),-1.70,5e-3)
d=L(FAT,CAL); ok("fat a",d["a"],172.42,5e-3); ok("fat b",d["b"],10.569,5e-4); ok("fat s",d["s"],17.0152,5e-4); ok("fat R2",d["r2"],0.976,5e-4); ok("Ex6.1d",172.42+10.569*25,436.65,0.01); ok("Ex6.1c",math.sqrt(0.976),0.988,5e-4)
d=L(SCREEN,SLEEP); ok("scr a",d["a"],8.4431,5e-4); ok("scr b",d["b"],-0.34845,5e-5); ok("scr s",d["s"],0.463541,5e-7); ok("scr R2",d["r2"],0.761,5e-4); ok("6.2b",-math.sqrt(0.761),-0.872,5e-4); ok("6.2d",8.4431-0.34845*4,7.05,5e-3)
print("screen range",min(SCREEN),max(SCREEN))
b=L(INF_X,INF_Y); print("inf base",round(b["a"],2),round(b["b"],3),round(b["r"],3))
for k,(px,py) in INF_PTS.items():
    d=L(list(INF_X)+[px],list(INF_Y)+[py]); print("inf",k,round(d["a"],2),round(d["b"],3),round(d["r"],3),"resid",round(py-(b["a"]+b["b"]*px),2))
b=L(CP71_X,CP71_Y); print("cp71 base",round(b["a"],2),round(b["b"],3),round(b["r"],3),"pred7",round(b["a"]+7*b["b"],1))
for k,(px,py) in CP71_PTS.items():
    d=L(list(CP71_X)+[px],list(CP71_Y)+[py]); print("cp71",k,round(d["a"],2),round(d["b"],3),round(d["r"],3))
d=L(BB_X,BB_Y); ok("7.3a a",d["a"],0.3316,5e-5); ok("7.3a b",d["b"],1.1888,5e-5); ok("7.3a r",d["r"],0.988,5e-4)
d=L(BB_X+[30],BB_Y+[12]); ok("7.3b a",d["a"],8.586,5e-4); ok("7.3b b",d["b"],0.262,5e-4); ok("7.3b r",d["r"],0.477,5e-4)
# Part 8
lb=np.log10(BAC); d=L(BAC_T,lb); print("bac logs",np.round(lb,3)); ok("bac a",d["a"],0.3234,5e-4); ok("bac b",d["b"],0.2002,5e-4); ok("bac r",d["r"],0.998,5e-4); ok("bac lin r",L(BAC_T,BAC)["r"],0.900,5e-4)
ok("8.1c",10**(0.323+0.200*4.5),16.7,0.05); print("8.1c unrounded",10**(d["a"]+d["b"]*4.5)); ok("8.1 1.585",10**0.2,1.585,5e-4); ok("8.1 2.10",10**0.323,2.10,5e-3)
d=L(np.log10(FISH_L),np.log10(FISH_W)); ok("fish a",d["a"],-1.959,5e-4); ok("fish b",d["b"],3.026,5e-4); ok("fish r",d["r"],0.999,5e-4)
ok("fish log28",math.log10(28),1.4472,5e-5); ok("fish pred",10**(-1.959+3.026*1.4472),263,0.5); print("fish unrounded",10**(d["a"]+d["b"]*math.log10(28))); ok("fish coef",10**-1.960,0.011,5e-4)
lu=np.log10(APP_U); print("app logs",np.round(lu,3)); d=L(APP_M,lu); ok("app a",d["a"],0.3199,5e-5); ok("app b",d["b"],0.1589,5e-5); ok("app r",d["r"],0.999,5e-4)
ok("8.4b log",0.320+0.159*9,1.751,1e-9); ok("8.4b",10**1.751,56.4,0.05); print("8.4 unrounded",10**(d["a"]+9*d["b"]))
ok("8.1(CP)",10**1.03,10.7,0.05); ok("8.2a",10**1.3,20.0,0.05); ok("8.2b log4",math.log10(4),0.602,5e-4); ok("8.2b",10**(-1.2+2.5*0.602),2.02,5e-3)
ok("8.5a",10**0.301,2.00,5e-3); ok("8.5b",10**0.204,1.60,5e-3)
# CP4/5/6 summary
ok("4.1c",48+0.135*1800,291,1e-9); ok("4.2",74-1.2*25,44,1e-9); ok("4.3a",76+6.2*8,125.6,1e-9); ok("4.3b",76+6.2*30,262,1e-9)
ok("5.1",330-(48+0.135*2000),12,1e-9); ok("5.4a",-math.sqrt(.49),-.7,1e-9); ok("6.4b",1.8*5/.6,15,1e-9)
ok("M4 b",0.92*70/8,8.05,1e-9); ok("M4 a",290-8.05*30,48.5,1e-9); ok("M4 res",350-(48.5+8.05*40),-20.5,1e-9)
ok("M5c",82.4-0.65*6,78.5,1e-9); ok("M7b",3.42+2.18*30,68.82,1e-9); ok("M7c",math.sqrt(.912),.955,5e-4)
ok("M10a",10**2.4,251,0.5); ok("M10b",10**0.08,1.202,5e-4)
d=L(DIST,CTIME); ok("M11 a",d["a"],2.9123,5e-5); ok("M11 b",d["b"],2.9465,5e-5); ok("M11 r",d["r"],0.987,5e-4); ok("M11 r2",d["r2"],0.975,5e-4); ok("M11c",22-(2.912+2.947*5.6),2.58,5e-3)
ok("M12",89.5+0.5*189,184,1e-9); ok("M12b",89.5+0.5*161,170,1e-9)
v=np.arange(20,75,5); dist=np.array([42,50,79,101,130,158,194,226,264,309,354]); dd=L(v,dist); print("M8 r",round(dd["r"],3),"resid signs",np.sign(np.round(dd["res"],1)))
# sunflower M7 output
print("BAD:",bad)
