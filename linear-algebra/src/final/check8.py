from sympy import *
import os,re,subprocess
ok=lambda c,m: print(("OK  " if c else "FAIL")+m)
h=Rational(1,2); M=Matrix([[Rational(3,4),h],[Rational(1,4),h]]); q=Matrix([Rational(2,3),Rational(1,3)])
ok(M*q==q and M*Matrix([1,-1])==Rational(1,4)*Matrix([1,-1]),"Q8 q,v")
ok(all((M**n)*Matrix([1,0])==q+Rational(1,3)*Rational(1,4)**n*Matrix([1,-1]) for n in range(6)),"Q8 formula")
ok((M**2*Matrix([1,0]))==Matrix([Rational(11,16),Rational(5,16)]) and M*Matrix([1,0])==Matrix([Rational(3,4),Rational(1,4)]),"Q8 x1,x2")
t=subprocess.run(['pdftotext','-layout',os.path.join(os.path.dirname(os.path.abspath(__file__)),'exam.pdf'),'-'],capture_output=True,text=True).stdout
pages=t.split('\f'); tot=0; mins=0
for p in pages[1:14]:
    m=re.search(r'Question (\d+).*?(\d+) points',p); qn,qp=int(m.group(1)),int(m.group(2))
    parts=[int(x) for x in re.findall(r'\[(\d+)\]',p)]
    ok(sum(parts)==qp,f" Q{qn} parts {parts} sum to {qp}"); tot+=qp
ok(tot==100,f" total {tot}")
rows=re.findall(r'^\s*(\d+)\s+.*?\s(\d+)\s+(\d+) min',pages[0],re.M)
ok(sum(int(r[1]) for r in rows)==100 and sum(int(r[2]) for r in rows)==110,f" cover table pts {sum(int(r[1]) for r in rows)} min {sum(int(r[2]) for r in rows)}")
