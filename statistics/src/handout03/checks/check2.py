# Second, independent pass: data read from the PDF text, pure-Python statistics, compared with the printed answers.
import re, math, statistics as st
T=open('/tmp/h3.txt').read().splitlines()
def row(label, n=None):
    for ln in T:
        if ln.strip().startswith(label):
            nums=re.findall(r'-?\d+(?:\.\d+)?', ln.strip()[len(label):].replace(',', ''))
            v=[float(x) for x in nums]
            if n is None or len(v)==n: return v
    raise SystemExit("missing "+label)
def fit(x,y):
    mx,my=st.mean(x),st.mean(y); sx,sy=st.stdev(x),st.stdev(y)
    r=sum((a-mx)*(b-my) for a,b in zip(x,y))/((len(x)-1)*sx*sy); b=r*sy/sx; a=my-b*mx
    s=math.sqrt(sum((yy-(a+b*xx))**2 for xx,yy in zip(x,y))/(len(x)-2)); return a,b,r,s
bad=[]
def chk(name,got,printed,tol):
    good=abs(got-printed)<=tol; print(("ok  " if good else "BAD ")+f"{name}: computed {got:.6g}, printed {printed}"); 
    if not good: bad.append(name)
# Part 1 table and CP1.1/1.2
mid=row("Middle school",4); hi=row("High school",4)
chk("Ex1.1 walk", (mid[0]+hi[0])/500, 0.21,0.005); chk("Ex1.1 bus",(mid[1]+hi[1])/500,0.39,0.005); chk("Ex1.1 car",(mid[2]+hi[2])/500,0.40,0.005)
chk("Ex1.2 mid car",mid[2]/mid[3],0.25,1e-9); chk("Ex1.2 hi car",hi[2]/hi[3],0.50,1e-9); chk("Ex1.2d",hi[2]/(mid[2]+hi[2]),0.75,1e-9)
u=row("Under 40",3); o=row("40 and over",3)
chk("1.1a print",(u[1]+o[1])/(u[2]+o[2]),0.325,5e-4); chk("1.1b",o[0]/240,0.40,1e-9) if False else None
chk("1.1b under40&online",u[0]/(u[2]+o[2]),0.40,1e-9)
chk("1.2a u online",u[0]/u[2],0.80,1e-9); chk("1.2a o online",o[0]/o[2],0.55,1e-9); chk("1.2c",o[1]/(u[1]+o[1]),0.692,5e-4)
y=row("Yes",3); n=row("No",3)
chk("M1a",(y[0]+n[0])/200,0.69,1e-9); chk("M1b course",y[0]/y[2],0.80,1e-9); chk("M1b none",n[0]/n[2],0.60,1e-9)
# Arm span
x=row("Arm span (cm)",12); yv=row("Height (cm)",12); a,b,r,s=fit(x,yv)
chk("6.1 a",a,6.894,5e-4); chk("6.1 b",b,0.96359,5e-6); chk("6.1 S",s,2.06624,5e-6); chk("Ex3.2 r",r,0.981,5e-4); chk("6.1 R2",100*r*r,96.2,0.05)
chk("6.1c resid",169-(a+b*170),-1.70,5e-3)
# Hot drinks
x=row("Temperature (°F)",8); yv=row("Hot drinks sold",8); a,b,r,s=fit(x,yv)
chk("4.4 a",a,150.1429,5e-5); chk("4.4 b",b,-1.3786,5e-5); chk("4.4 r",r,-0.987,5e-4); chk("4.4c calc",a+b*62,64.7,0.05); chk("4.4c rounded",150.14-1.379*62,64.6,0.05)
# Study
x=row("Hours studied, x",5); yv=row("Test score, y",5); a,b,r,s=fit(x,yv)
chk("Ex3.1 sx",st.stdev(x),2.550,5e-4); chk("Ex3.1 sy",st.stdev(yv),10.954,5e-4); chk("Ex3.1 r calc",r,0.9847,5e-5)
zs=[round(round((xx-4)/2.550,3)*round((yy-74)/10.954,3),3) for xx,yy in zip(x,yv)]; chk("Ex3.1 sum",sum(zs),3.937,5e-4); chk("Ex3.1 r hand",sum(zs)/4,0.984,5e-4)
chk("Ex4.3 calc a",a,57.0769,5e-5); chk("Ex4.3 calc b",b,4.2308,5e-5); chk("Ex4.3 hand b",0.984*10.954/2.550,4.227,5e-4); chk("Ex4.3 hand a",74-4.227*4,57.09,5e-3)
res=[yy-round(57.08+4.231*xx,2) for xx,yy in zip(x,yv)]; chk("5.5 sum",sum(res),-0.02,1e-6); chk("5.5 s",math.sqrt(sum(e*e for e in res)/3),2.21,5e-3)
# CP3.4 (calculator) and 3.5 (by hand), order after self-check 2
for ln_i,ln in enumerate(T):
    pass
xs=[[float(v) for v in re.findall(r'\d+',ln)] for ln in T if re.match(r'^\s+x\s+1\s',ln)]
ys=[[float(v) for v in re.findall(r'\d+',ln)] for ln in T if re.match(r'^\s+y\s+\d',ln)]
a,b,r,s=fit(xs[1],ys[1]); chk("3.5 r",r,0.9220,5e-5); chk("3.5 sx",st.stdev(xs[1]),1.581,5e-4); chk("3.5 sy",st.stdev(ys[1]),2.915,5e-4)
a,b,r,s=fit(xs[0],ys[0]); chk("3.4a",r,0.943,5e-4); a,b,r,s=fit(xs[0]+[12],ys[0]+[2]); chk("3.4b",r,-0.040,5e-4)
# Basketball
x=row("Shots taken, x",8); yv=row("Points scored, y",8); a,b,r,s=fit(x,yv)
chk("7.3a a",a,0.3316,5e-5); chk("7.3a b",b,1.1888,5e-5); chk("7.3a r",r,0.988,5e-4)
a,b,r,s=fit(x+[30],yv+[12]); chk("7.3b a",a,8.586,5e-4); chk("7.3b b",b,0.262,5e-4); chk("7.3b r",r,0.477,5e-4)
# Bacteria
t=row("Time t (hours)",8); bac=row("Bacteria (thousands)",8); lg=row("log(bacteria)",8)
for v,l in zip(bac,lg): chk(f"log {v}",math.log10(v),l,5e-4)
a,b,r,s=fit(t,[math.log10(v) for v in bac]); chk("Ex8.1 a",a,0.323,5e-4); chk("Ex8.1 b",b,0.200,5e-4); chk("Ex8.1 r",r,0.998,5e-4); chk("Ex8.1 linear r",fit(t,bac)[2],0.900,5e-4)
chk("Ex8.1c",10**(0.323+0.200*4.5),16.7,0.05); chk("Ex8.1c unrounded",10**(a+b*4.5),16.8,0.05); chk("Ex8.1 growth",10**0.2,1.585,5e-4)
# Fish
L=row("Length (cm)",7); Wt=row("Weight (g)",7); a,b,r,s=fit([math.log10(v) for v in L],[math.log10(v) for v in Wt])
chk("Ex8.2 a",a,-1.959,5e-4); chk("Ex8.2 b",b,3.026,5e-4); chk("Ex8.2 r",r,0.999,5e-4); chk("Ex8.2 pred",10**(-1.960+3.026*math.log10(28)),262,0.5); chk("Ex8.2 unrounded",10**(a+b*math.log10(28)),263,0.5)
# App users
m=row("Month",8); us=row("Users (thousands)",8); a,b,r,s=fit(m,[math.log10(v) for v in us])
chk("8.4 a",a,0.3199,5e-5); chk("8.4 b",b,0.1589,5e-5); chk("8.4 r",r,0.999,5e-4); chk("8.4b",10**(0.320+0.159*9),56.4,0.05); chk("8.4b unrounded",10**(a+9*b),56.3,0.05)
for v,l in zip(us,[0.477,0.663,0.771,0.964,1.097,1.288,1.417,1.605]): chk(f"log users {v}",math.log10(v),l,5e-4)
# Commute
d=row("Distance (miles)",10); tm=row("Time (minutes)",10); a,b,r,s=fit(d,tm)
chk("M11 a",a,2.9123,5e-5); chk("M11 b",b,2.9465,5e-5); chk("M11 r",r,0.987,5e-4); chk("M11 r2",r*r,0.975,5e-4)
chk("M11c rounded",22-(2.912+2.947*5.6),2.58,5e-3); chk("M11c calc",22-(a+b*5.6),2.59,5e-3)
print("\nBAD:",bad)
