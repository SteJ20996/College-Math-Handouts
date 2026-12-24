"""Handout 6: generates every row-reduction display in gen/*.tex and checks the stated results with sympy."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from la import *
from sympy import Matrix, Rational as Rt, zeros, eye, symbols, factor, expand, I as iu, simplify, diag

FRAC = []
OUT = {}
lam = symbols('lambda')

def red(name, M, aug=True, backward=True, groups=None, notes=None):
    M = Matrix(M)
    if groups is None:
        ncoef = (M.cols - 1 if aug is True else (aug if aug not in (False, None) else M.cols))
        groups = auto_groups(M, ncoef=ncoef, backward=backward)
    tex, R = steps_tex(M, groups, aug=aug, notes=notes)
    if backward:
        assert R == M.rref()[0], f"{name}: not RREF\n{R}\n{M.rref()[0]}"
    if any(not e.is_integer for Mk in run(M, groups) for e in Mk):
        FRAC.append(name)
    write(name, tex)
    OUT[name] = R
    return R

def wz(A):  # [A | 0]
    A = Matrix(A); return Matrix.hstack(A, zeros(A.rows, 1))

def eig(A, l, basis):
    """row-reduce [A - l I | 0] is done separately; here check that basis spans Nul(A - lI)."""
    A = Matrix(A); n = A.rows
    N = A - l*eye(n)
    for v in basis:
        v = Matrix(v); assert v != zeros(n, 1) and A*v == l*v, (A, l, v)
    assert len(basis) == n - N.rank(), (A, l, basis)
    assert Matrix.hstack(*[Matrix(v) for v in basis]).rank() == len(basis)

def cp(A):
    A = Matrix(A); return factor((A - lam*eye(A.rows)).det())

def eshow(name, A, l, basis, backward=True, groups=None):
    A = Matrix(A)
    R = red(name, wz(A - l*eye(A.rows)), backward=backward, groups=groups)
    eig(A, l, basis)
    return R

# ---------------- Section 1 ----------------
A = Matrix([[4,-2],[1,1]])
assert A*Matrix([1,1]) == 2*Matrix([1,1]) and A*Matrix([2,1]) == 3*Matrix([2,1])
A = Matrix([[2,3],[4,1]])
assert A*Matrix([1,1]) == 5*Matrix([1,1]) and A*Matrix([3,-4]) == -2*Matrix([3,-4]) and A*Matrix([1,2]) == Matrix([8,6])
A = Matrix([[3,2],[4,5]])
eshow("ex1_2a", A, 7, [[1,2]], backward=False, groups=[[("add",2,1,1)]])
R = red("ex1_2b", wz(A - 4*eye(2)), backward=False)
assert (A - 4*eye(2)).rank() == 2
assert set(A.eigenvals()) == {1, 7}

# ---------------- Section 2 ----------------
A = Matrix([[4,-2],[1,1]])
eshow("ex2_1a", A, 2, [[1,1]], groups=[[("swap",1,2),("add",2,1,-2)]]); eshow("ex2_1b", A, 3, [[2,1]])
B = Matrix([[5,3,-3],[3,5,-3],[3,3,-1]])
assert cp(B) == factor(-(lam-5)*(lam-2)**2)
eshow("ex2_2a", B, 2, [[-1,1,0],[1,0,1]], groups=[[("add",2,1,-1),("add",3,1,-1),("scale",1,Rt(1,3))]])
eshow("ex2_2b", B, 5, [[1,1,1]], groups=[[("swap",1,2)],[("scale",1,Rt(1,3)),("scale",2,Rt(1,3))],[("add",3,1,-3),("add",3,2,-3)]])

exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen2.py")).read()) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen2.py")) else None
exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_answers.py")).read()) if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_answers.py")) else None

print("fractions in:", FRAC)
print("all checks passed")
