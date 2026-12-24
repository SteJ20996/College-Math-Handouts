from sympy import *
ok=lambda c,m: print(('OK  ' if c else 'FAIL'),m)
# Q2
A=Matrix([[1,2,0,1,2],[2,4,1,0,3],[-1,-2,1,-3,0],[3,6,-1,5,4]])
R,piv=A.rref(); ok(R==Matrix([[1,2,0,1,0],[0,0,1,-2,0],[0,0,0,0,1],[0,0,0,0,0]]),'Q2 rref'); ok(piv==(0,2,4),'Q2 pivots 1,3,5')
ok(A.rank()==3 and len(A.nullspace())==2,'Q2 rank3 nul2')
n1=Matrix([-2,1,0,0,0]); n2=Matrix([-1,0,2,1,0]); ok(A*n1==zeros(4,1) and A*n2==zeros(4,1),'Q2 null basis')
r1=Matrix([1,2,0,1,0]); ok(r1.dot(n1)==0 and r1.dot(n2)==0,'Q2 row1 perp null')
# Q3
B=Matrix([[1,1],[2,3]]); C=Matrix([[1,2],[1,1]]); P=C.inv()*B; ok(P==Matrix([[3,5],[-1,-2]]),'Q3 PCB')
xb=Matrix([3,-1]); x=B*xb; xc=P*xb; ok(x==Matrix([2,3]) and xc==Matrix([4,-1]) and C*xc==x,'Q3 coords')
ok(P.inv()==Matrix([[2,5],[-1,-3]]),'Q3 PBC')
# Q4
A=Matrix([[3,0,-2],[-2,1,2],[0,0,1]]); l=symbols('lambda')
ok(factor((A-l*eye(3)).det())==factor(-(l-1)**2*(l-3)),'Q4 charpoly -(l-1)^2(l-3) = (1-l)^2(3-l)')
e1=[Matrix([0,1,0]),Matrix([1,0,1])]; e3=Matrix([1,-1,0])
ok(all(A*v==v for v in e1) and A*e3==3*e3,'Q4 eigvecs'); ok(len((A-eye(3)).nullspace())==2,'Q4 geo mult 2')
P=Matrix.hstack(e1[0],e1[1],e3); D=diag(1,1,3); ok(A==P*D*P.inv(),'Q4 PDP^-1')
c=P.inv()*Matrix([3,1,1]); ok(c==Matrix([3,1,2]),'Q4 coeffs 3,1,2')
k=symbols('k',integer=True,positive=True)
f=Matrix([1+2*3**k,3-2*3**k,1])
ok(all(A**kk*Matrix([3,1,1])==f.subs(k,kk) for kk in range(1,7)),'Q4 Ak x0 formula')
# Q5
M=Matrix([[7,1,2],[2,8,2],[1,1,6]])/10; ok(all(sum(M[:,j])==1 for j in range(3)),'Q5 stochastic')
x1=M*Matrix([100,100,100]); x2=M*x1; print(x1.T,x2.T); ok(x1==Matrix([100,120,80]) and x2==Matrix([98,132,70]),'Q5 Tue/Wed')
q=Matrix([3,5,2])/10; ok(M*q==q,'Q5 steady 0.3 0.5 0.2'); ok(all(x>0 for x in M),'Q5 regular')
print('Q5 (M-I) rref',(M-eye(3)).rref())
# Q6
A=Matrix([[3,-5],[2,1]]); print('Q6 eig',A.eigenvals())
lam=2-3*I; v=Matrix([1-3*I,2]); ok(simplify(A*v-lam*v)==zeros(2,1),'Q6 eigvec (1-3i,2)')
P=Matrix([[1,-3],[2,0]]); Cm=Matrix([[2,-3],[3,2]]); ok(A*P==P*Cm,'Q6 AP=PC'); ok(A==P*Cm*P.inv(),'Q6 A=PCP^-1')
print('Q6 AP',A*P)
# Q7
X=Matrix([[1,x] for x in range(5)]); y=Matrix([1,3,4,4,8]); XtX=X.T*X; Xty=X.T*y; print('Q7',XtX,Xty)
b=XtX.solve(Xty); ok(b==Matrix([1,Rational(3,2)]),'Q7 beta 1, 3/2'); e=y-X*b; print('Q7 eps',e.T, e.dot(e))
ok(X.T*e==zeros(2,1),'Q7 eps perp'); ok(e.dot(e)==Rational(7,2),'Q7 SSE 7/2 -> error sqrt(14)/2'); ok(b[0]+6*b[1]==10,'Q7 pred 10')
# Q8
A=Matrix([[1,3,1],[1,3,-1],[1,1,3],[1,1,1]]); bb=Matrix([1,-5,1,3])
xs=[A[:,j] for j in range(3)]
v1=xs[0]; v2=xs[1]-xs[1].dot(v1)/v1.dot(v1)*v1; v3=xs[2]-xs[2].dot(v1)/v1.dot(v1)*v1-xs[2].dot(v2)/v2.dot(v2)*v2
print('Q8 v',v1.T,v2.T,v3.T, 'coeffs', xs[1].dot(v1)/v1.dot(v1), xs[2].dot(v1)/v1.dot(v1), xs[2].dot(v2)/v2.dot(v2))
Q,R=A.QRdecomposition(); print('Q8 Q',Q,'R',R); ok(Q*R==A,'Q8 QR')
qtb=Q.T*bb; xh=R.solve(qtb); print('Q8 Qtb',qtb.T,'xhat',xh.T); ok(xh==(A.T*A).solve(A.T*bb),'Q8 xhat normal eq agree')
bh=A*xh; print('Q8 bhat',bh.T,'dist',sqrt((bb-bh).dot(bb-bh)))
# Q9
x1,x2,x3=symbols('x1 x2 x3'); X3=Matrix([x1,x2,x3]); A=Matrix([[3,2,0],[2,4,2],[0,2,5]])
ok(expand((X3.T*A*X3)[0])==expand(3*x1**2+4*x2**2+5*x3**2+4*x1*x2+4*x2*x3),'Q9 A')
ok(A.eigenvals()=={7:1,4:1,1:1},'Q9 eig 7,4,1')
P=Matrix([[1,2,2],[2,1,-2],[2,-2,1]])/3; ok(P.T*P==eye(3) and A==P*diag(7,4,1)*P.T,'Q9 P D')
print('Q9 u2 Q value', (P[:,1].T*A*P[:,1])[0], 'u3', (P[:,2].T*A*P[:,2])[0])
# Q10
A=Matrix([[4,5,2],[0,3,6]]); AAt=A*A.T; print('Q10 AAt',AAt, AAt.eigenvals())
s1=6*sqrt(2); s2=3*sqrt(2); u1=Matrix([1,1])/sqrt(2); u2=Matrix([1,-1])/sqrt(2)
v1=simplify(A.T*u1/s1); v2=simplify(A.T*u2/s2); print('Q10 v1 v2',v1.T,v2.T)
v3=Matrix([2,-2,1])/3; ok(A*v3==zeros(2,1),'Q10 v3 in Nul')
U=Matrix.hstack(u1,u2); V=Matrix.hstack(v1,v2,v3); S=Matrix([[s1,0,0],[0,s2,0]])
ok(simplify(U*S*V.T-A)==zeros(2,3) and simplify(V.T*V)==eye(3),'Q10 SVD')
Ap=simplify(V[:,:2]*diag(1/s1,1/s2)*U.T); print('Q10 A+',Ap*36); ok(simplify(Ap-A.pinv())==zeros(3,2),'Q10 pinv')
xp=Ap*Matrix([9,-9]); print('Q10 x+',xp.T); ok(A*xp==Matrix([9,-9]),'Q10 A x+ = b')
print('Q10 |x+|',sqrt(xp.dot(xp)))
