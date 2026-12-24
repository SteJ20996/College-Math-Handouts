from sympy import *
ok=lambda c,m: print(("OK  " if c else "FAIL")+m)
# Q1
ok(Matrix([[1,1],[0,1]]).inv()*Matrix([[1,0],[1,1]]).inv()==Matrix([[2,-1],[-1,1]]),"Q1b A^-1B^-1")
ok((Matrix([[1,1],[0,1]])*Matrix([[1,0],[1,1]])).inv()==Matrix([[1,-1],[-1,2]]),"Q1b (AB)^-1")
# Q2
h,k,t,s=symbols('h k t s')
Aug=Matrix([[1,2,-1,1],[2,5,1,4],[1,3,h,k]])
E=Aug.copy(); E[1,:]=E[1,:]-2*E[0,:]; E[2,:]=E[2,:]-E[0,:]; E[2,:]=E[2,:]-E[1,:]
ok(E==Matrix([[1,2,-1,1],[0,1,3,2],[0,0,h-2,k-3]]),"Q2 echelon")
A2=Matrix([[1,2,-1],[2,5,1],[1,3,2]]); x=Matrix([-3,2,0])+s*Matrix([7,-3,1])
ok(simplify(A2*x-Matrix([1,4,3]))==zeros(3,1),"Q2c param"); ok(A2.rank()==2,"Q2 h=2 rank2")
# Q3
R=Matrix([[0,-1],[1,0]]);F=Matrix([[1,0],[0,-1]]);A3=F*R
ok(A3==Matrix([[0,-1],[-1,0]]) and A3*Matrix([1,-1])==Matrix([1,-1]) and A3.det()==-1,"Q3")
# Q4
A4=Matrix([[1,2,0],[2,5,t],[0,1,4]]); ok(expand(A4.det())==4-t,"Q4a det")
A4=A4.subs(t,3); L=Matrix([[1,0,0],[2,1,0],[0,1,1]]);U=Matrix([[1,2,0],[0,1,3],[0,0,1]])
ok(L*U==A4,"Q4b LU"); b=Matrix([-1,0,3]); ok(L.solve(b)==Matrix([-1,2,1]) and A4.solve(b)==Matrix([1,-1,1]),"Q4c")
ok((3*A4.inv()*A4.T).det()==27,"Q4d")
# Q5
A5=Matrix([[1,2,0,1,0],[2,4,1,1,0],[-1,-2,1,-2,1],[0,0,2,-2,1]])
RR=Matrix([[1,2,0,1,0],[0,0,1,-1,0],[0,0,0,0,1],[0,0,0,0,0]])
ok(A5.rref()[0]==RR and A5.rref()[1]==(0,2,4),"Q5 rref/pivots")
ok(A5*Matrix([-2,1,0,0,0])==zeros(4,1) and A5*Matrix([-1,0,1,1,0])==zeros(4,1),"Q5 nul")
# Q6
PB=Matrix([[1,1,0],[1,0,1],[0,-1,2]]); ok(PB.det()==-1,"Q6a"); ok(PB.solve(Matrix([1,5,7]))==Matrix([2,-1,3]),"Q6b"); ok(PB*Matrix([1,1,-1])==Matrix([2,0,-3]),"Q6c")
# Q7
A7=Matrix([[3,0,0],[2,3,-2],[2,0,1]]); lam=symbols('lambda')
ok(expand((A7-lam*eye(3)).det()-(-lam**3+7*lam**2-15*lam+9))==0,"Q7a")
P=Matrix([[0,1,0],[1,0,1],[0,1,1]]);D=diag(3,3,1); ok(P*D*P.inv()==A7 and P.det()==-1,"Q7c")
ok(sorted((A7.inv()).eigenvals().items())==[(Rational(1,3),2),(1,1)],"Q7d inv"); ok((A7**2-2*eye(3)).eigenvals()=={7:2,-1:1},"Q7d")
# Q8
M=Matrix([[Rational(85,100),Rational(30,100)],[Rational(15,100),Rational(70,100)]]); q=Matrix([Rational(2,3),Rational(1,3)])
ok(M*q==q,"Q8 q"); ok(M*Matrix([1,-1])==Rational(55,100)*Matrix([1,-1]),"Q8 v2")
kk=symbols('k'); 
for n in range(5): ok((M**n)*Matrix([1,0])==q+Rational(1,3)*Rational(55,100)**n*Matrix([1,-1]),f"Q8 x_{n}")
ok((M**2*Matrix([1,0]))[1]==Rational(2325,10000) and Rational(2325,10000)==Rational(93,400),"Q8d")
# Q9
X=Matrix([[1,0],[1,1],[1,2],[1,3]]);y=Matrix([1,1,2,4])
ok(X.T*X==Matrix([[4,6],[6,14]]) and X.T*y==Matrix([8,17]),"Q9a"); bh=(X.T*X).solve(X.T*y); ok(bh==Matrix([Rational(1,2),1]),"Q9b")
r=y-X*bh; ok(r==Matrix([1,-1,-1,1])/2 and X.T*r==zeros(2,1) and r.norm()==1,"Q9c")
# Q10
x1=Matrix([1,1,1,1]);x2=Matrix([1,3,1,3]);yy=Matrix([1,5,2,8])
v2=x2-(x2.dot(x1)/x1.dot(x1))*x1; ok(v2==Matrix([-1,1,-1,1]),"Q10a")
yh=(yy.dot(x1)/4)*x1+(yy.dot(v2)/4)*v2; ok(yh==Matrix([3,13,3,13])/2,"Q10b proj"); ok((yy-yh).norm()==sqrt(5),"Q10b dist")
Q=Matrix.hstack(x1/2,v2/2); Rm=Matrix([[2,4],[0,2]]); ok(Q*Rm==Matrix.hstack(x1,x2) and Q.T*Q==eye(2),"Q10c QR")
# Q11
A11=Matrix([[3,-2],[-2,6]]); x_1,x_2=symbols('x1 x2'); xv=Matrix([x_1,x_2])
ok(expand((xv.T*A11*xv)[0]-(3*x_1**2-4*x_1*x_2+6*x_2**2))==0,"Q11a")
P11=Matrix([[1,2],[-2,1]])/sqrt(5); ok(simplify(P11*diag(7,2)*P11.T-A11)==zeros(2,2) and simplify(P11.T*P11)==eye(2),"Q11b")
# Q12
A12=Matrix([[2,1],[1,2],[1,-1]]); ok(A12.T*A12==Matrix([[6,3],[3,6]]),"Q12 ATA")
U=Matrix([[1/sqrt(2),1/sqrt(6),1/sqrt(3)],[1/sqrt(2),-1/sqrt(6),-1/sqrt(3)],[0,2/sqrt(6),-1/sqrt(3)]])
S=Matrix([[3,0],[0,sqrt(3)],[0,0]]); V=Matrix([[1,1],[1,-1]])/sqrt(2)
ok(simplify(U*S*V.T-A12)==zeros(3,2) and simplify(U.T*U)==eye(3),"Q12b SVD")
A1=3*U[:,0]*V[:,0].T; ok(simplify(A1-Matrix([[1,1],[1,1],[0,0]])*Rational(3,2))==zeros(3,2),"Q12c")
Ap=A12.pinv(); ok(Ap==Matrix([[1,0,1],[0,1,-1]])/3,"Q12d pinv"); ok(Ap*Matrix([0,3,3])==Matrix([1,0]),"Q12d xhat")
ok(simplify(V*Matrix([[Rational(1,3),0,0],[0,1/sqrt(3),0]])*U.T-Ap)==zeros(2,3),"Q12d VS+UT")
