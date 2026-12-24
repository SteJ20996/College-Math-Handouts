"""Self-check 2: re-solve handout 3 answers from the PDF text (tables) with plain Python."""
import re, math
T = open('/tmp/h3.txt').read().replace('\u2212', '-')
L = T.splitlines()
BAD = []
def row(label):
    for ln in L:
        if ln.strip().startswith(label):
            nums = re.findall(r'-?\d+\.?\d*', ln[ln.find(label)+len(label):])
            if nums: return [float(v) for v in nums]
    raise SystemExit('missing ' + label)
def ok(name, got, want, tol):
    flag = abs(got - want) <= tol
    print(f"{'OK ' if flag else 'BAD'} {name}: got {got:.5g} want {want}")
    if not flag: BAD.append(name)
def mean(v): return sum(v)/len(v)
def sd(v):
    m = mean(v); return math.sqrt(sum((a-m)**2 for a in v)/(len(v)-1))
def corr(x, y):
    mx, my, sx, sy = mean(x), mean(y), sd(x), sd(y)
    return sum((a-mx)*(b-my) for a, b in zip(x, y))/((len(x)-1)*sx*sy)
def lsrl(x, y):
    r = corr(x, y); b = r*sd(y)/sd(x); a = mean(y)-b*mean(x); return a, b, r
def s_res(x, y, a, b):
    return math.sqrt(sum((yy-(a+b*xx))**2 for xx, yy in zip(x, y))/(len(x)-2))

# --- Part 1 two-way tables
ms = row('Middle school'); hs = row('High school')
ok('Tab1 middle total', ms[-1], 200, 0); ok('Tab1 high total', hs[-1], 300, 0)
ok('Ex1.1 walk', (ms[0]+hs[0])/500, 0.21, 0); ok('Ex1.1 bus', (ms[1]+hs[1])/500, 0.39, 0)
ok('Ex1.1 car', (ms[2]+hs[2])/500, 0.40, 0); ok('Ex1.1c', hs[2]/500, 0.30, 0)
ok('Ex1.2 MS car', ms[2]/200, 0.25, 0); ok('Ex1.2 HS car', hs[2]/300, 0.50, 0)
ok('Ex1.2d', hs[2]/(ms[2]+hs[2]), 0.75, 0)
u = row('Under 40'); o = row('40 and over')
ok('1.1a print', (u[1]+o[1])/240, 0.325, 1e-9); ok('1.1b', u[0]/240, 0.40, 1e-9)
ok('1.2a under40 online', u[0]/u[2], 0.80, 0); ok('1.2a 40+ online', o[0]/o[2], 0.55, 0)
ok('1.2c', o[1]/(u[1]+o[1]), 0.692, 5e-4)
ok('1.5 music sport', 0.45*800*0.6, 216, 0); ok('1.5 other sport', 0.55*800*0.4, 176, 1e-9)
ok('1.5b', 216/392, 0.551, 5e-4)
ok('M1a', 138/200, 0.69, 0); ok('M1 yes', 72/90, 0.80, 0); ok('M1 no', 66/110, 0.60, 0)
ok('M1 table sums', 72+18+66+44, 200, 0)

# --- Part 2/3/4 data
arm = row('Arm span (cm)'); ht = row('Height (cm)')
a, b, r = lsrl(arm, ht)
ok('arm r', r, 0.981, 5e-4); ok('arm a', a, 6.8935, 5e-4); ok('arm b', b, 0.96359, 5e-5)
ok('arm S', s_res(arm, ht, a, b), 2.06624, 5e-5); ok('arm R2', r*r*100, 96.2, 0.05)
ok('arm adj', 100*(1-(1-r*r)*(len(arm)-1)/(len(arm)-2)), 95.9, 0.05)
ok('6.1c residual', 169-(6.894+0.96359*170), -1.70, 0.005)
hx = row('Hours studied, x'); sc = row('Test score, y')
ok('Ex3.1 xbar', mean(hx), 4, 0); ok('Ex3.1 ybar', mean(sc), 74, 0)
ok('Ex3.1 sx', sd(hx), 2.550, 5e-4); ok('Ex3.1 sy', sd(sc), 10.954, 5e-4)
zx = [round((v-4)/2.550, 3) for v in hx]; zy = [round((v-74)/10.954, 3) for v in sc]
for want, g in zip([-1.176, -0.784, 0, 0.784, 1.176], zx): ok('Ex3.1 zx', g, want, 0)
for want, g in zip([-1.278, -0.548, -0.183, 0.913, 1.095], zy): ok('Ex3.1 zy', g, want, 0)
prods = [round(p*q, 3) for p, q in zip(zx, zy)]
for want, g in zip([1.503, 0.430, 0, 0.716, 1.288], prods): ok('Ex3.1 product', g, want, 0.0011)
ok('Ex3.1 sum', sum(prods), 3.937, 0.002); ok('Ex3.1 r hand', sum(prods)/4, 0.984, 5e-4)
a, b, r = lsrl(hx, sc)
ok('Ex3.1 r calc', r, 0.9847, 5e-5); ok('Ex4.3 a', a, 57.0769, 5e-5); ok('Ex4.3 b', b, 4.2308, 5e-5)
ok('Ex4.3 b formula', 0.984*10.954/2.550, 4.227, 5e-4); ok('Ex4.3 a formula', 74-4.227*4, 57.09, 0.005)
res = [y-(57.08+4.231*x) for x, y in zip(hx, sc)]
for want, g in zip([-1.31, 2.46, -2.00, 1.53, -0.70], res): ok('5.5 residual', g, want, 0.006)
ok('5.5 s', math.sqrt(sum(e*e for e in res)/3), 2.21, 0.005)
tx = row('Temperature (°F)'); hd = row('Hot drinks sold')
a, b, r = lsrl(tx, hd)
ok('4.4 a', a, 150.1429, 5e-5); ok('4.4 b', b, -1.3786, 5e-5); ok('4.4 r', r, -0.987, 5e-4)
ok('4.4c rounded', 150.14-1.379*62, 64.6, 0.05); ok('4.4c calc', a+b*62, 64.7, 0.05)
x32 = [1, 2, 3, 4, 5]; y32 = [3, 5, 4, 8, 10]
ok('3.2 r', corr(x32, y32), 0.9220, 5e-5)
x35 = [1, 2, 3, 4, 5, 6]; y35 = [2, 3, 5, 4, 6, 7]
ok('3.5a', corr(x35, y35), 0.943, 5e-4); ok('3.5b', corr(x35+[12], y35+[2]), -0.040, 5e-4)
# formula exercises
ok('Ex4.1c', 25.52-1.387*4, 19.972, 1e-9); ok('Ex4.1d', 25.52-1.387*20, -2.22, 1e-9)
ok('Ex4.2 b', 0.6*12/10, 0.72, 1e-12); ok('Ex4.2 a', 75-0.72*72, 23.16, 1e-9)
ok('Ex4.2 yhat', 23.16+0.72*90, 87.96, 1e-9); ok('Ex4.2 z', (87.96-75)/12, 1.08, 1e-9)
ok('4.1c', 48+0.135*1800, 291, 1e-9); ok('4.2 b', -0.8*6/4, -1.2, 1e-12); ok('4.2 pred', 74-1.2*25, 44, 1e-9)
ok('4.3a', 76+6.2*8, 125.6, 1e-9); ok('4.3b', 76+6.2*30, 262, 1e-9)
ok('4.5 a', 30-2*10, 10, 0); ok('4.5 sy', 2*3/0.5, 12, 0)
ok('Ex5.1a', 19.0-(25.52-1.387*4), -0.972, 1e-9); ok('Ex5.1b', 19.6-(25.52-1.387*5), 1.015, 1e-9)
ok('5.1', 330-(48+0.135*2000), 12, 1e-9); ok('5.4a', -math.sqrt(0.49), -0.7, 1e-12)
ok('Ex6.1 r', math.sqrt(0.976), 0.988, 5e-4); ok('Ex6.1d', 172.42+10.569*25, 436.65, 0.005)
ok('6.2b', -math.sqrt(0.761), -0.872, 5e-4); ok('6.2d', 8.4431-0.34845*4, 7.05, 0.005)
ok('6.2 slope min', 0.34845*60, 21, 0.5); ok('6.2 s min', 0.463541*60, 28, 0.5)
ok('6.4 sy', 1.8*5/0.6, 15, 1e-9); ok('6.4 a', 50-1.8*20, 14, 1e-9)
# output table internal consistency (T = Coef / SE)
for nm, c, se, t in [('fat const', 172.42, 13.21, 13.05), ('fat slope', 10.569, 0.520, 20.33),
                     ('arm const', 6.894, 10.193, 0.68), ('arm slope', 0.96359, 0.06030, 15.98),
                     ('screen const', 8.4431, 0.2781, 30.36), ('screen slope', -0.34845, 0.04604, -7.57),
                     ('M7 const', 3.42, 2.105, 1.62), ('M7 slope', 2.18, 0.1610, 13.54)]:
    ok('T ' + nm, c/se, t, 0.012*abs(t) + 0.006)
# R-Sq vs slope T: R2 = T^2/(T^2+df)
for nm, t, df, r2 in [('fat', 20.33, 10, 97.6), ('arm', 15.98, 10, 96.2), ('screen', -7.57, 18, 76.1), ('M7', 13.54, 18, 91.2)]:
    ok('R2 from T ' + nm, 100*t*t/(t*t+df), r2, 0.15)
ok('M7 adj', 100*(1-(1-0.912)*19/18), 90.7, 0.05); ok('screen adj', 100*(1-(1-0.761)*19/18), 74.8, 0.05)
ok('fat adj', 100*(1-(1-0.976)*11/10), 97.4, 0.05)
# Part 7
sh = row('Shots taken, x'); pt = row('Points scored, y')
a, b, r = lsrl(sh, pt)
ok('7.3 a', a, 0.3316, 5e-5); ok('7.3 b', b, 1.1888, 5e-5); ok('7.3 r', r, 0.988, 5e-4)
a, b, r = lsrl(sh+[30], pt+[12])
ok('7.3b a', a, 8.586, 5e-4); ok('7.3b b', b, 0.262, 5e-4); ok('7.3b r', r, 0.477, 5e-4)
# Part 8
tt = row('Time t (hours)'); bac = row('Bacteria (thousands)'); lg = row('log(bacteria)')
for v, w in zip(bac, lg): ok('bac log', math.log10(v), w, 5e-4)
a, b, r = lsrl(tt, [math.log10(v) for v in bac])
ok('8.1 A', a, 0.323, 5e-4); ok('8.1 B', b, 0.200, 5e-4); ok('8.1 r', r, 0.998, 5e-4)
ok('8.1 linear r', corr(tt, bac), 0.900, 5e-4)
ok('Ex8.1c rounded', 10**(0.323+0.200*4.5), 16.7, 0.05); ok('Ex8.1c unrounded', 10**(a+b*4.5), 16.8, 0.05)
ok('Ex8.1 a0', 10**0.323, 2.10, 0.005); ok('Ex8.1 growth', 10**0.200, 1.585, 5e-4)
fl = row('Length (cm)'); fw = row('Weight (g)')
a, b, r = lsrl([math.log10(v) for v in fl], [math.log10(v) for v in fw])
ok('8.2 A', a, -1.959, 5e-4); ok('8.2 B', b, 3.026, 5e-4); ok('8.2 r', r, 0.999, 5e-4)
ok('Ex8.2 log28', math.log10(28), 1.4472, 5e-5); ok('Ex8.2 log pred', -1.959+3.026*1.4472, 2.420, 5e-4)
ok('Ex8.2 pred', 10**2.420, 263, 0.5); ok('Ex8.2 coef', 10**-1.959, 0.011, 5e-4)
ok('CP8.1', 10**(0.48+0.55), 10.7, 0.05); ok('CP8.2a', 10**1.3, 20.0, 0.05); ok('CP8.2b', 10**(-1.2+2.5*0.602), 2.02, 0.005)
mo = row('Month'); us = row('Users (thousands)')
ly = [math.log10(v) for v in us]
for g, w in zip(ly, [0.477, 0.663, 0.771, 0.964, 1.097, 1.288, 1.417, 1.605]): ok('8.4 log', g, w, 5e-4)
a, b, r = lsrl(mo, ly)
ok('8.4 a', a, 0.3199, 5e-5); ok('8.4 b', b, 0.1589, 5e-5); ok('8.4 r', r, 0.999, 5e-4)
ok('8.4b rounded', 10**(0.320+0.159*9), 56.4, 0.05); ok('8.4b unrounded', 10**(a+b*9), 56.3, 0.05)
ok('8.5 a', 10**0.301, 2.00, 0.005); ok('8.5 b', 10**0.204, 1.60, 0.005)
# Mixed
ok('M4 b', 0.92*70/8, 8.05, 1e-9); ok('M4 a', 290-8.05*30, 48.5, 1e-9); ok('M4 pred', 48.5+8.05*40, 370.5, 1e-9)
ok('M5c', 82.4-0.65*6, 78.5, 1e-9); ok('M6', -math.sqrt(0.81), -0.9, 1e-12)
ok('M7b', 3.42+2.18*30, 68.82, 1e-9); ok('M7c', math.sqrt(0.912), 0.955, 5e-4)
ok('M10a', 10**2.4, 251, 0.5); ok('M10b', 10**0.08, 1.202, 5e-4)
di = row('Distance (miles)'); tm = row('Time (minutes)')
a, b, r = lsrl(di, tm)
ok('M11 a', a, 2.9123, 5e-5); ok('M11 b', b, 2.9465, 5e-5); ok('M11 r', r, 0.987, 5e-4); ok('M11 r2', r*r, 0.975, 5e-4)
ok('M11c rounded', 22-(2.912+2.947*5.6), 2.58, 0.005); ok('M11c calc', 22-(a+b*5.6), 2.59, 0.005)
ok('M12 a', 177-0.5*175, 89.5, 0); ok('M12 189', 89.5+0.5*189, 184, 0); ok('M12 161', 89.5+0.5*161, 170, 0)
print('BAD:', BAD)
