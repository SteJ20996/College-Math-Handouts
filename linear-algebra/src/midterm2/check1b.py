from sympy import *
x1,x2,x3=symbols('x1 x2 x3'); X=Matrix([x1,x2,x3]); A=Matrix([[3,0,2],[0,3,2],[2,2,1]])
print(expand((X.T*A*X)[0])==expand(3*x1**2+3*x2**2+x3**2+4*x1*x3+4*x2*x3), A.eigenvals())
P=Matrix.hstack(Matrix([1,1,1])/sqrt(3),Matrix([1,-1,0])/sqrt(2),Matrix([1,1,-2])/sqrt(6))
print(simplify(P.T*P)==eye(3), simplify(P*diag(5,3,-1)*P.T-A)==zeros(3,3))
for l in [5,3,-1]: print(l,(A-l*eye(3)).rref()[0].tolist())
print([ (P[:,i].T*A*P[:,i])[0].simplify() for i in range(3)], (Matrix([1,1,1]).T*A*Matrix([1,1,1]))[0],(Matrix([1,1,-2]).T*A*Matrix([1,1,-2]))[0])
