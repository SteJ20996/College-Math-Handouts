"""Handout 3: generates every row-reduction display in gen/*.tex and checks the stated results with sympy."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from la import *
from sympy import Matrix, Rational as Rt, symbols, simplify, zeros, eye

FRAC = []

def red(name, M, aug=True, backward=True, groups=None, notes=None):
    M = Matrix(M)
    if groups is None:
        ncoef = M.cols - 1 if aug else M.cols
        groups = auto_groups(M, ncoef=ncoef, backward=backward)
    tex, R = steps_tex(M, groups, aug=aug, notes=notes)
    if backward:
        assert R == M.rref()[0], f"{name}: not RREF\n{R}\n{M.rref()[0]}"
    else:  # must be an echelon form with the same pivot columns as the RREF
        piv = M.rref()[1]
        lead = []
        for i in range(R.rows):
            nz = [j for j in range(R.cols) if R[i, j] != 0]
            if nz:
                lead.append(nz[0])
        assert lead == sorted(lead) and len(set(lead)) == len(lead), name
        assert tuple(lead) == tuple(piv), f"{name}: pivots {lead} vs {piv}"
    if any(not e.is_integer for Mk in run(M, groups) for e in Mk):
        FRAC.append(name)
    write(name, tex)
    return R

def col(*a):
    return Matrix(a)

def aug(*cols):
    return Matrix.hstack(*cols)

def in_span(b, *vs):
    A = Matrix.hstack(*vs)
    return A.rank() == Matrix.hstack(A, b).rank()

def null(A):
    return Matrix(A).nullspace()

# ================= Section 1 =================
x, y, a, b, c, h = symbols("x y a b c h")

# ---------------- Section 2 ----------------
A = Matrix([[1, -2], [2, 1], [-1, 3]])
R = red("ex2_1b", aug(A, col(3, 1, -4)))
assert R[:2, 2] == col(1, -1)
assert A.rank() < aug(A, col(1, 2, 3)).rank()

A = Matrix([[1, 2], [0, 1], [2, 3]])
R = red("c2_3a", aug(A, col(5, 2, 8))); assert R[:2, 2] == col(1, 2)
R = red("c2_3b", aug(A, col(1, 1, 2)), backward=False); assert A.rank() < aug(A, col(1, 1, 2)).rank()

A = Matrix([[1, -2, 1], [2, -3, 4]])
R = red("c2_4", aug(A, col(1, 4))); assert R == Matrix([[1, 0, 5, 5], [0, 1, 2, 2]])
t = symbols('t'); assert A * col(5 - 5*t, 2 - 2*t, t) == col(1, 4)

# ---------------- Section 4 ----------------
A = Matrix([[1, 2, 0], [0, -1, 3]])
R = red("c4_3", aug(A, col(0, 0)))
assert A * col(-6, 3, 1) == col(0, 0)

# ---------------- Section 7 ----------------
A = Matrix([[1, 2], [3, -1], [0, 1]])
R = red("ex7_2", A, aug=False); assert A.rank() == 2
A = Matrix([[1, 2, 3], [2, 4, 6], [1, 1, 1]])
R = red("ex7_3", A, aug=False); assert R == Matrix([[1, 0, -1], [0, 1, 2], [0, 0, 0]]); assert A * col(1, -2, 1) == col(0, 0, 0)
A = Matrix([[1, -2, 3], [2, -3, 4], [-1, 3, -5]])
R = red("c7_3", A, aug=False); assert R == Matrix([[1, 0, -1], [0, 1, -2], [0, 0, 0]]); assert A * col(1, 2, 1) == col(0, 0, 0)
A = Matrix([[1, -1], [2, 1], [1, 3]])
R = red("c7_4", A, aug=False, backward=False); assert A.rank() == 2
assert Matrix([[1, 2], [3, h]]).det() == h - 6

# ---------------- Mixed review ----------------
A = Matrix([[1, -1, 2], [0, 1, -1], [2, -1, 4]])
R = red("m9", aug(A, col(1, 1, 4))); assert R[:, 3] == col(1, 2, 1); assert A.rank() == 3
print("FRAC:", FRAC)
