"""Handout 5: generates every row-reduction display in gen/*.tex and checks the stated results with sympy."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from la import *
from sympy import Matrix, Rational as Rt, zeros, eye

FRAC = []
OUT = {}

def echelon_ok(R):
    lead = []
    for i in range(R.rows):
        nz = [j for j in range(R.cols) if R[i, j] != 0]
        if nz:
            lead.append(nz[0])
        else:
            assert all(all(R[k, j] == 0 for j in range(R.cols)) for k in range(i, R.rows)), "zero row above nonzero"
    return lead == sorted(lead) and len(set(lead)) == len(lead)

def red(name, M, aug=True, backward=True, groups=None, notes=None):
    M = Matrix(M)
    if groups is None:
        ncoef = (M.cols - 1 if aug is True else (aug if aug not in (False, None) else M.cols))
        groups = auto_groups(M, ncoef=ncoef, backward=backward)
    tex, R = steps_tex(M, groups, aug=aug, notes=notes)
    if backward:
        assert R == M.rref()[0], f"{name}: not RREF\n{R}\n{M.rref()[0]}"
    else:
        assert echelon_ok(R), name
    if any(not e.is_integer for Mk in run(M, groups) for e in Mk):
        FRAC.append(name)
    write(name, tex)
    OUT[name] = R
    return R

def nullbasis(A):
    return [list(v) for v in Matrix(A).nullspace()]

def wz(A):  # [A | 0]
    A = Matrix(A); return Matrix.hstack(A, zeros(A.rows, 1))

# ---------------- Section 3 ----------------
A33 = Matrix([[1,-2,0,3,-1],[2,-4,1,4,0],[-1,2,1,-5,3]])
R = red("ex3_3", wz(A33))
assert R[:, :5] == Matrix([[1,-2,0,3,-1],[0,0,1,-2,2],[0,0,0,0,0]])
for v in ([2,1,0,0,0], [-3,0,2,1,0], [1,0,-2,0,1]):
    assert A33 * Matrix(v) == zeros(3, 1)

# ---------------- Section 4 ----------------
a1, a2, b1, b2 = [1,2,0], [-1,1,3], [1,5,3], [1,-1,2]
M41 = Matrix([a1, a2, b1, b2]).T
R = red("ex4_1", M41, aug=2, backward=False, groups=[[("add",2,1,-2)],[("add",3,2,-1)]])
assert R == Matrix([[1,-1,1,1],[0,3,3,-3],[0,0,0,5]])
assert 2*Matrix(a1) + Matrix(a2) == Matrix(b1)
A43 = Matrix([[1,3,-1,2],[2,6,1,1],[-1,-3,4,-5]])
R = red("ex4_3", wz(A43))
assert R[:, :4] == Matrix([[1,3,0,1],[0,0,1,-1],[0,0,0,0]])
assert A43 * Matrix([-3,1,0,0]) == zeros(3, 1)

# ---------------- Section 6 ----------------
M61 = Matrix([[1,0,2],[2,1,0],[0,3,1]]).T
assert M61.det() == 13
red("ex6_1", M61, aug=False, backward=False)

# ---------------- Section 7 ----------------
A71 = Matrix([[1,2,0,-1,3],[2,4,1,1,4],[-1,-2,2,7,-7],[3,6,1,0,8]])
R = red("ex7_1", A71, aug=False)
assert R == Matrix([[1,2,0,-1,0],[0,0,1,3,0],[0,0,0,0,1],[0,0,0,0,0]])
for v in ([-2,1,0,0,0],[1,0,-3,1,0]):
    assert A71 * Matrix(v) == zeros(4, 1)
V = [Matrix(v) for v in ([1,-1,2],[2,-2,4],[0,1,1],[3,-1,8])]
R = red("ex7_2", Matrix.hstack(*V), aug=False)
assert R == Matrix([[1,2,0,3],[0,0,1,2],[0,0,0,0]])
assert V[3] == 3*V[0] + 2*V[2]

# ---------------- Section 8 ----------------
R = red("ex8_3", Matrix([[1,0,2],[2,1,7],[0,1,3]]))
assert R == Matrix([[1,0,2],[0,1,3],[0,0,0]])
R = red("ex8_4", Matrix([[1,0,2],[1,1,5],[0,2,6]]), aug=False)
assert R == Matrix([[1,0,2],[0,1,3],[0,0,0]])

# ---------------- Section 10, 11 ----------------
A101 = Matrix([[1,-1,2,0],[2,-2,5,1],[-1,1,-1,1]])
R = red("ex10_1", A101, aug=False)
assert R == Matrix([[1,-1,0,-2],[0,0,1,1],[0,0,0,0]])
A111 = Matrix([[1,2,3],[0,1,4],[2,5,3]])
assert A111.det() == -7
red("ex11_1", A111, aug=False, backward=False)

# ---------------- Section 12 ----------------
Pc = Matrix([[1,-1],[1,1]]); Pb = Matrix([[1,0],[3,2]])
R = red("ex12_2", Matrix.hstack(Pc, Pb), aug=2)
P = R[:, 2:]
assert P == Matrix([[2,1],[1,1]]) == Pc.inv()*Pb
assert P*Matrix([2,-1]) == Matrix([3,1]) and P.inv() == Matrix([[1,-1],[-1,2]])
assert Pb*Matrix([2,-1]) == Matrix([2,4]) == Pc*Matrix([3,1])
Pc = Matrix([[1,1,1],[0,1,1],[0,0,1]]); Pb = Matrix([[2,0,1],[1,1,0],[1,2,1]])
R = red("ex12_3", Matrix.hstack(Pc, Pb), aug=3)
P = R[:, 3:]
assert P == Matrix([[1,-1,1],[0,-1,-1],[1,2,1]])
assert P*Matrix([1,1,-1]) == Matrix([-1,0,2]) and Pb*Matrix([1,1,-1]) == Matrix([1,2,2]) == Pc*Matrix([-1,0,2])

# ---------------- Section 13 ----------------
A131 = Matrix([[3,0,-1,0],[8,0,0,-2],[0,2,-2,-1]])
R = red("ex13_1", A131, aug=False, backward=False,
        groups=[[("swap",2,3)],[("add",3,1,-3)],[("swap",1,3)],[("add",3,1,3)],[("scale",3,Rt(1,2))]])
assert R == Matrix([[-1,0,3,-2],[0,2,-2,-1],[0,0,4,-3]])
assert A131.rank() == 3 and A131*Matrix([1,5,3,4]) == zeros(3,1)
A132 = Matrix([[1,-1,0,0],[-1,0,1,-1],[0,1,-1,1]])
R = red("ex13_2", A132, aug=False)
assert R == Matrix([[1,0,-1,1],[0,1,-1,1],[0,0,0,0]])
for v in ([1,1,1,0],[-1,-1,0,1],[0,0,1,1]):
    assert A132*Matrix(v) == zeros(3,1)

if os.path.exists(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_answers.py")):
    exec(open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "gen_answers.py")).read())

print("fractions in:", FRAC)
print("all checks passed")
