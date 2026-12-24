from sympy import *
ok=lambda c,m: print(("OK  " if c else "FAIL")+m)
A=Matrix([[-1,3,0],[0,2,0],[3,-3,2]]); l=symbols('lambda')
ok(expand((A-l*eye(3)).det()-(-l**3+3*l**2-4))==0,"Q7a")
P=Matrix([[1,0,-1],[1,0,0],[0,1,1]]); ok(P*diag(2,2,-1)*P.inv()==A and P.det()==-1,"Q7c")
ok((A-2*eye(3)).rref()[0]==Matrix([[1,-1,0],[0,0,0],[0,0,0]]) and (A+eye(3)).rref()[0]==Matrix([[1,0,1],[0,1,0],[0,0,0]]),"Q7b rref")
ok(A*Matrix([1,1,0])==Matrix([2,2,0]) and A*Matrix([0,0,1])==Matrix([0,0,2]) and A*Matrix([-1,0,1])==Matrix([1,0,-1]),"Q7 checks")
ok(A.det()==-4 and A.inv().eigenvals()=={Rational(1,2):2,-1:1} and (A**2-2*eye(3)).eigenvals()=={2:2,-1:1},"Q7d")
