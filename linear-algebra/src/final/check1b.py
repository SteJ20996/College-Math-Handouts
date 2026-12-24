from sympy import *
ok=lambda c,m: print(("OK  " if c else "FAIL")+m)
A=Matrix([[1,0,1],[0,1,1],[1,1,2]]); ok(A.det()==0,"Q1c")
ok(expand((1+I)*(2-I))==3+I,"Q1d")
# Q2
Aug=Matrix([[1,-1,1,6],[1,1,1,2],[1,2,4,3]]); ok(Aug[:,:3].solve(Aug[:,3])==Matrix([3,-2,1]),"Q2b")
k=symbols('k'); M4=Matrix([[1,-1,1,6],[1,1,1,2],[1,2,4,3],[1,3,9,k]])
r=M4.copy(); r[1,:]-=r[0,:]; r[2,:]-=r[0,:]; r[3,:]-=r[0,:]; r[1,:]/=2; r[2,:]-=3*r[1,:]; r[3,:]-=4*r[1,:]; ok(r[3,:]==Matrix([[0,0,8,k+2]]),"Q2c row"); r[3,:]-=Rational(8,3)*r[2,:]; ok(r[3,:]==Matrix([[0,0,0,k-6]]),"Q2c last")
C=Matrix([[1,-1,1,-1],[1,1,1,1],[1,2,4,8]]); ok(C*Matrix([3,-2,1,0])==Matrix([6,2,3]) and C*Matrix([2,-1,-2,1])==zeros(3,1) and C.rank()==3,"Q2d")
# Q3
u=Matrix([1,2]); P=u*u.T/5; ok(P==Matrix([[1,2],[2,4]])/5 and P**2==P and P.det()==0 and P*Matrix([2,-1])==zeros(2,1),"Q3")
# Q4
A=Matrix([[2,1,0],[1,1,1],[0,1,3]]); b=Matrix([1,0,2]); A2=A.copy(); A2[:,1]=b
ok(A.det()==1 and A2.det()==-7 and A.adjugate()==Matrix([[2,-3,1],[-3,6,-2],[1,-2,1]]) and A.inv()*b==Matrix([4,-7,3]),"Q4")
cof=Matrix(3,3,lambda i,j:(-1)**(i+j)*A.minor_submatrix(i,j).det()); ok(cof==Matrix([[2,-3,1],[-3,6,-2],[1,-2,1]]),"Q4 cofactors")
# Q5
A5=Matrix([[1,0,2,0],[1,1,1,0],[0,1,-1,1],[2,0,4,1],[-1,1,-3,0]])
ok(A5.rref()==(Matrix([[1,0,2,0],[0,1,-1,0],[0,0,0,1],[0,0,0,0],[0,0,0,0]]),(0,1,3)),"Q5 rref")
ok(A5*Matrix([-2,1,1,0])==zeros(5,1) and len(A5.T.nullspace())==2,"Q5 nul, nul AT")
# Q9
X=Matrix([[-2,4],[-1,1],[1,1],[2,4]]); y=Matrix([1,2,0,7]); bh=(X.T*X).solve(X.T*y)
ok(X.T*X==diag(10,34) and X.T*y==Matrix([10,34]) and bh==Matrix([1,1]),"Q9ab"); r=y-X*bh; ok(r==Matrix([-1,2,-2,1]) and r.norm()==sqrt(10) and X.T*r==zeros(2,1),"Q9c")
# Q10
n=Matrix([1,1,-2]); x1=Matrix([-1,1,0]); x2=Matrix([2,0,1]); ok(n.dot(x1)==0 and n.dot(x2)==0,"Q10 basis in W")
v2=x2-(x2.dot(x1)/x1.dot(x1))*x1; ok(v2==Matrix([1,1,1]),"Q10b"); y=Matrix([4,0,5])
yh=(y.dot(x1)/2)*x1+(y.dot(v2)/3)*v2; ok(yh==Matrix([5,1,3]) and (y-yh).norm()==sqrt(6) and y-(y.dot(n)/6)*n==yh,"Q10cd")
# Q11
A=Matrix([[1,4],[4,-5]]); x_1,x_2=symbols('x1 x2'); xv=Matrix([x_1,x_2]); ok(expand((xv.T*A*xv)[0]-(x_1**2+8*x_1*x_2-5*x_2**2))==0,"Q11a")
P=Matrix([[2,1],[1,-2]])/sqrt(5); ok(simplify(P.T*A*P)==diag(3,-7) and simplify(P.T*P)==eye(2),"Q11b")
pt=sqrt(7)*Matrix([2,1])/sqrt(5); ok(simplify((pt.T*A*pt)[0])==21 and simplify(pt.norm())==sqrt(7),"Q11d")
# Q12
A=Matrix([[2,2],[1,1],[2,2]]); b=Matrix([3,0,3]); ok(A.T*A==Matrix([[9,9],[9,9]]) and set((A.T*A).eigenvals())=={0,18} and A.rank()==1,"Q12a")
v1=Matrix([1,1])/sqrt(2); u1=Matrix([2,1,2])/3; ok(simplify(3*sqrt(2)*u1*v1.T-A)==zeros(3,2) and A*Matrix([1,-1])==zeros(3,1),"Q12b")
ok(A.pinv()==Matrix([[2,1,2],[2,1,2]])/18 and A.pinv()*b==Matrix([2,2])/3,"Q12c pinv")
s=symbols('s'); xs=Matrix([Rational(2,3),Rational(2,3)])+s*Matrix([1,-1]); ok(simplify(A.T*A*xs-A.T*b)==zeros(2,1) and expand(xs.dot(xs))==Rational(8,9)+2*s**2,"Q12c family")
