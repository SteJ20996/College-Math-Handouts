"""Midterm 1: builds every row-reduction display of the answer key in gen/*.tex and checks every stated answer with sympy."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from la import *
from sympy import Matrix, Rational as Rt, symbols, simplify, eye, zeros, factor, sqrt, solve, pi, cos, sin, expand

def red(name, M, groups, aug=True):
    tex, R = steps_tex(Matrix(M), groups, aug=aug)
    write(name, tex)
    return R

h, k, t = symbols('h k t')
b1, b2, b3 = symbols('b1 b2 b3')

# ---------- Q1 ----------
Ab1 = Matrix([[1,1,1,0,-1],[2,1,3,1,4],[0,1,-1,1,2]])
R1 = red("q1", Ab1, [[("add",2,1,-2)], [("scale",2,-1)], [("add",3,2,-1)], [("scale",3,Rt(1,2))], [("add",2,3,1)], [("add",1,2,-1)]])
assert R1 == Ab1.rref()[0], R1
x = Matrix([1,-2,0,4]) + t*Matrix([-2,1,1,0])
assert simplify(Ab1[:, :4]*x - Ab1[:, 4]) == zeros(3,1)
assert Ab1.rref()[1] == (0,1,3)

# ---------- Q2 ----------
Ab2 = Matrix([[1,2,-1,2],[2,5,1,7],[1,3,h,k]])
R2 = red("q2", Ab2, [[("add",2,1,-2),("add",3,1,-1)], [("add",3,2,-1)]])
assert R2 == Matrix([[1,2,-1,2],[0,1,3,3],[0,0,h-2,k-5]]), R2
A2 = Ab2.subs({h:2,k:5})
x2 = Matrix([-4,3,0]) + t*Matrix([7,-3,1])
assert simplify(A2[:, :3]*x2 - A2[:, 3]) == zeros(3,1)
assert A2.rank() == 2 and Ab2.subs({h:2,k:1}).rank() == 3 and Ab2[:, :3].subs(h,2).rank() == 2
assert Matrix(Ab2[:, :3]).det() == h - 2

# ---------- Q3 ----------
v1, v2, v3 = Matrix([1,2,-1]), Matrix([0,1,3]), Matrix([2,5,1])
assert v3 == 2*v1 + v2
M3 = Matrix.hstack(v1, v2, v3, Matrix([b1,b2,b3]))
R3 = red("q3", M3, [[("add",2,1,-2),("add",3,1,1)], [("add",3,2,-3)]])
assert expand(R3[2,3]) == expand(7*b1 - 3*b2 + b3), R3
bq = Matrix([3,5,-6])
assert (7*bq[0] - 3*bq[1] + bq[2]) == 0
assert 3*v1 - 1*v2 == bq and v1 - 2*v2 + v3 == bq
bn = Matrix([1,1,1]); assert 7-3+1 != 0
# show reduction for the specific b too (used in key)
R3b = red("q3b", Matrix.hstack(v1,v2,v3,bq), [[("add",2,1,-2),("add",3,1,1)], [("add",3,2,-3)]])
assert R3b[2,:] == zeros(1,4)

# ---------- Q4 ----------
u1, u2, u3 = Matrix([1,0,2,-1]), Matrix([2,1,3,0]), Matrix([0,1,h,2])
M4 = Matrix.hstack(u1,u2,u3)
R4 = red("q4", M4, [[("add",3,1,-2),("add",4,1,1)], [("add",3,2,1),("add",4,2,-2)]], aug=False)
assert R4 == Matrix([[1,2,0],[0,1,1],[0,0,h+1],[0,0,0]]), R4
for hv in [-1, 0, 3]:
    r = M4.subs(h,hv).rank()
    assert (r < 3) == (hv == -1)
U3 = u3.subs(h,-1)
assert 2*u1 - u2 + U3 == zeros(4,1) and u1 == (u2 - U3)/2

# ---------- Q5 ----------
A5 = Matrix([[1,-1,2],[0,3,1]]); B5 = Matrix([[2,1],[1,0],[-1,4]]); C5 = Matrix([[3,-1],[2,1]])
AB = A5*B5; BA = B5*A5
assert AB == Matrix([[-1,9],[2,4]]), AB
print("Q5 BA", BA.tolist(), "CA", (C5*A5).tolist())
P = Matrix([[2,-4],[-1,2]]); Qm = Matrix([[6,2],[3,1]])
assert P*Qm == zeros(2,2) and Qm*P == Matrix([[10,-20],[5,-10]])

# ---------- Q6 ----------
Tu, Tv = Matrix([4,0,2]), Matrix([2,-2,0])
Te1, Te2 = (Tu+Tv)/2, (Tu-Tv)/2
A6 = Matrix.hstack(Te1, Te2)
assert A6 == Matrix([[3,1],[-1,1],[1,1]])
assert A6*Matrix([1,1]) == Tu and A6*Matrix([1,-1]) == Tv
assert A6*Matrix([5,-2]) == Matrix([13,-7,3])
assert A6.rank() == 2
R6 = red("q6", A6, [[("swap",1,3)], [("add",2,1,1),("add",3,1,-3)], [("add",3,2,1)]], aug=False)
assert R6 == Matrix([[1,1],[0,2],[0,0]]), R6
y1,y2,y3=symbols('y1 y2 y3')
Ry = run(Matrix.hstack(A6, Matrix([y1,y2,y3])), [[('swap',1,3)], [('add',2,1,1),('add',3,1,-3)], [('add',3,2,1)]])[-1]
assert expand(Ry[2,2]-(y1+y2-2*y3))==0, Ry
assert all((Matrix([[1,1,-2]])*A6)[j]==0 for j in range(2))  # range: b1 + b2 = 2 b3
assert Matrix([[1,1,-2]])*Matrix([1,0,0]) != zeros(1,1)
# a vector not in the range: rows of A6 are dependent: find c with c^T A6 = 0
cn = A6.T.nullspace()[0]; print("Q6 left null", cn.T)

# ---------- Q7 ----------
S = Matrix([[1,2],[0,1]]); F = Matrix([[0,1],[1,0]])
assert F*S == Matrix([[0,1],[1,2]]) and S*F == Matrix([[2,1],[1,0]])
assert (F*S).det() == -1
corners = [F*S*Matrix(c) for c in ([0,0],[1,0],[0,1],[1,1])]
assert corners == [Matrix([0,0]),Matrix([0,1]),Matrix([1,2]),Matrix([1,3])]
R60 = Matrix([[cos(pi/3), -sin(pi/3)],[sin(pi/3), cos(pi/3)]])
assert R60 == Matrix([[Rt(1,2), -sqrt(3)/2],[sqrt(3)/2, Rt(1,2)]])
assert simplify(R60**3) == -eye(2) and simplify(R60**6) == eye(2)
assert simplify(R60**2) == Matrix([[-Rt(1,2), -sqrt(3)/2],[sqrt(3)/2, -Rt(1,2)]])
assert R60*Matrix([2,0]) == Matrix([1, sqrt(3)])

# ---------- Q8 ----------
A8 = Matrix([[1,2,1],[0,1,3],[1,3,5]])
M8 = Matrix.hstack(A8, eye(3))
R8 = red("q8", M8, [[("add",3,1,-1)], [("add",3,2,-1)], [("add",1,3,-1),("add",2,3,-3)], [("add",1,2,-2)]], aug=3)
assert R8[:, :3] == eye(3)
A8i = R8[:, 3:]
assert A8i == Matrix([[-4,-7,5],[3,4,-3],[-1,-1,1]]) and A8*A8i == eye(3)
b8 = Matrix([2,1,4]); assert A8i*b8 == Matrix([5,-2,1])
# part (c): A^T inverse
assert (A8.T).inv() == A8i.T

# ---------- Q9 ----------
A9 = Matrix([[1,2,-1],[-1,-3,4],[2,7,-9]])
L9 = Matrix([[1,0,0],[-1,1,0],[2,-3,1]]); U9 = Matrix([[1,2,-1],[0,-1,3],[0,0,2]])
assert L9*U9 == A9
R9 = red("q9", A9, [[("add",2,1,1),("add",3,1,-2)], [("add",3,2,3)]], aug=False)
assert R9 == U9
b9 = Matrix([-3,10,-23]); y9 = L9.solve(b9); x9 = U9.solve(y9)
assert y9 == Matrix([-3,7,4]) and x9 == Matrix([1,-1,2])

# ---------- Q10 ----------
M10 = Matrix([[2,1,0,3],[4,3,1,5],[-2,1,4,0],[0,2,1,3]])
assert M10.det() == 30
R10 = red("q10", M10, [[("add",2,1,-2),("add",3,1,1)], [("add",3,2,-2),("add",4,2,-2)], [("swap",3,4)], [("add",4,3,2)]], aug=False)
assert R10 == Matrix([[2,1,0,3],[0,1,1,-1],[0,0,-1,5],[0,0,0,15]]), R10
assert -(2*1*(-1)*15) == 30
dA, dB = -2, 5
assert 3**3*dA == -54
assert Rt(dB, dA) == Rt(-5,2)          # det(A^{-1} B^T)
assert dB*dA*Rt(1,dB) == -2           # det(B A B^{-1})
assert (-1)*dA == 2                   # swap, then row replacement
Kx = Matrix([[k,1,0],[1,k,1],[0,1,k]])
assert factor(Kx.det()) == k*(k**2-2)
assert set(solve(Kx.det(), k)) == {0, sqrt(2), -sqrt(2)}

# ---------- Q11 ----------
P1, P2, P3 = Matrix([1,2]), Matrix([4,3]), Matrix([2,6])
D = Matrix.hstack(P2-P1, P3-P1).det(); assert D == 11
A11 = Matrix([[2,-1],[1,3]]); assert A11.det() == 7
assert 7*4*pi == 28*pi
V = Matrix([[1,0,2],[0,3,1],[2,1,0]]).det(); assert V == -13

print("FRAC-free check done; all assertions passed")
