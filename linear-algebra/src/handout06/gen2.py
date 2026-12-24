# Sections 3-12: displays and checks (exec'd from gen.py)
from sympy import sqrt, Rational as Rt, I as iu, conjugate, nsimplify
def ev(A, l, v):
    A = Matrix(A); v = Matrix(v); assert v != zeros(A.rows,1) and simplify(A*v - l*v) == zeros(A.rows,1), (A,l,v)
def charp(A): return expand((Matrix(A) - lam*eye(Matrix(A).rows)).det())
# ---- Section 3
A = Matrix([[4,-2],[1,1]]); assert charp(A) == expand((lam-2)*(lam-3))
A = Matrix([[1,6],[5,2]]); assert charp(A) == expand((lam-7)*(lam+4)); ev(A,7,[1,1]); ev(A,-4,[6,-5])
assert A*Matrix([6,-5]) == Matrix([-24,20])
A = Matrix([[2,0,0],[1,4,-2],[3,1,1]]); assert charp(A) == expand(-(lam-2)**2*(lam-3))
B = Matrix([[5,3,-3],[3,5,-3],[3,3,-1]]); assert expand((5-lam)*(-1-lam)+9) == expand(lam**2-4*lam+4)
assert B.trace() == 9 and B.det() == 20
# checkpoint 3 facts checked in answers
# ---- Section 4
A = Matrix([[4,-2],[1,1]]); P = Matrix([[1,1],[0,1]]); assert P.inv()*A*P == Matrix([[3,0],[1,2]])
assert A*Matrix([1,0]) == 3*Matrix([1,0]) + Matrix([1,1])
A = Matrix([[1,2],[3,2]]); assert set(A.eigenvals()) == {4,-1}
# ---- Section 5
A = Matrix([[4,-2],[1,1]]); P = Matrix([[1,2],[1,1]]); D = diag(2,3)
assert A*P == P*D == Matrix([[2,6],[2,3]]) and P.inv() == Matrix([[-1,2],[1,-1]]) and P*D*P.inv() == A
P2 = Matrix([[-1,1,1],[1,0,1],[0,1,1]]); D2 = diag(2,2,5); assert B*P2 == P2*D2 and P2.det() == 1
A = Matrix([[5,-8,1],[0,0,7],[0,0,-2]]); assert A.is_diagonalizable()
# ---- Section 6
S = Matrix([[2,1],[0,2]]); assert (S-2*eye(2)).rank() == 1
A = Matrix([[2,0,0],[1,4,-2],[3,1,1]])
red("ex6_1", wz(A-2*eye(3)), backward=True, groups=[[("swap",1,2),("swap",2,3),("add",2,1,-3)],[("scale",2,Rt(-1,5)),("add",1,2,-2)]])
assert (A-2*eye(3)).rank() == 2 and not A.is_diagonalizable(); ev(A,2,[0,1,1])
A1 = Matrix([[2,0,1],[0,3,0],[0,0,2]]); A2 = Matrix([[2,0,1],[0,2,0],[0,0,3]])
assert (A1-2*eye(3)).rank() == 2 and not A1.is_diagonalizable()
assert (A2-2*eye(3)).rank() == 1 and A2.is_diagonalizable()
P = Matrix([[1,0,1],[0,1,0],[0,0,1]]); assert A2*P == P*diag(2,2,3)
# ---- Section 7
A = Matrix([[4,-2],[1,1]]); k = symbols('k', integer=True, positive=True)
for kk in range(1,8):
    assert A**kk == Matrix([[-2**kk+2*3**kk, 2**(kk+1)-2*3**kk],[-2**kk+3**kk, 2**(kk+1)-3**kk]])
assert A**5 == Matrix([[454,-422],[211,-179]])
for kk in range(0,8): assert A**kk*Matrix([1,0]) == Matrix([2*3**kk-2**kk, 3**kk-2**kk])
# ---- Section 8
A = Matrix([[4,-2],[1,1]]); P = Matrix([[1,2],[1,1]]); assert P.inv()*A*P == diag(2,3)
# ---- Section 9
C = Matrix([[1,-1],[1,1]]); assert set(C.eigenvals()) == {1+iu, 1-iu}; ev(C, 1-iu, [1, iu])
assert Matrix([[iu,-1],[1,iu]]).row(0)*(-iu) == Matrix([[1, iu]])
A = Matrix([[3,-5],[1,-1]]); ev(A, 1-iu, [2-iu, 1]); P = Matrix([[2,-1],[1,0]])
assert A*P == P*C == Matrix([[1,-3],[1,-1]])
Cr = Matrix([[Rt(4,5),Rt(-3,5)],[Rt(3,5),Rt(4,5)]]); assert P*Cr*P.inv() == Matrix([[2,-3],[Rt(3,5),Rt(-2,5)]])
for kk in range(4):
    import math
    pt = P*Matrix([math.cos(kk*math.atan2(3,4)), math.sin(kk*math.atan2(3,4))])
    q = (Matrix([[2,-3],[0.6,-0.4]])**kk)*Matrix([2,1]); assert abs(pt[0]-q[0])<1e-9 and abs(pt[1]-q[1])<1e-9
# general claim about a+bi convention
a,b = symbols('a b', real=True)
# ---- Section 10
A = Matrix([[Rt(1,2),Rt(3,10)],[Rt(-1,5),Rt(6,5)]]); ev(A,Rt(11,10),[1,2]); ev(A,Rt(3,5),[3,1])
assert 2*Matrix([1,2]) + Matrix([3,1]) == Matrix([5,5])
for kk in range(6): assert A**kk*Matrix([5,5]) == 2*Rt(11,10)**kk*Matrix([1,2]) + Rt(3,5)**kk*Matrix([3,1])
A = Matrix([[Rt(5,4),Rt(-3,4)],[Rt(-3,4),Rt(5,4)]]); ev(A,Rt(1,2),[1,1]); ev(A,2,[1,-1])
# ---- Section 11
M = Matrix([[Rt(95,100),Rt(3,100)],[Rt(5,100),Rt(97,100)]])
assert M*Matrix([600000,400000]) == Matrix([582000,418000]) and M**2*Matrix([600000,400000]) == Matrix([565440,434560])
assert M*Matrix([Rt(3,8),Rt(5,8)]) == Matrix([Rt(3,8),Rt(5,8)]); ev(M,Rt(92,100),[1,-1])
for kk in range(6): assert M**kk*Matrix([600000,400000]) == Matrix([375000,625000]) + 225000*Rt(92,100)**kk*Matrix([1,-1])
M = Matrix([[Rt(8,10),Rt(2,10),Rt(1,10)],[Rt(2,10),Rt(6,10),0],[0,Rt(2,10),Rt(9,10)]])
assert all(sum(M.col(j)) == 1 for j in range(3))
red("ex11_2", wz(10*(M-eye(3))), backward=False, groups=[[("add",2,1,1)],[("add",3,2,1)],[("add",1,2,1)],[("scale",1,Rt(-1,2))]])
assert OUT["ex11_2"] == Matrix([[1,0,-1,0],[0,-2,1,0],[0,0,0,0]])
q = Matrix([Rt(2,5),Rt(1,5),Rt(2,5)]); assert M*q == q and all(e > 0 for e in M**2)
print("gen2 checks passed")
