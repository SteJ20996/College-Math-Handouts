"""Handout 4: generates every row-reduction display in gen/*.tex and checks the stated results with sympy."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from la import *
from sympy import Matrix, Rational as Rt, symbols, simplify, zeros, eye, factor, sqrt

FRAC = []
OUT = {}

def red(name, M, aug=True, backward=True, groups=None, notes=None):
    M = Matrix(M)
    if groups is None:
        ncoef = (M.cols - 1 if aug is True else (aug if aug not in (False, None) else M.cols))
        groups = auto_groups(M, ncoef=ncoef, backward=backward)
    tex, R = steps_tex(M, groups, aug=aug, notes=notes)
    if backward:
        assert R == M.rref()[0], f"{name}: not RREF\n{R}\n{M.rref()[0]}"
    else:
        piv = M.rref()[1]
        lead = []
        for i in range(R.rows):
            nz = [j for j in range(R.cols) if R[i, j] != 0]
            if nz:
                lead.append(nz[0])
        assert lead == sorted(lead) and len(set(lead)) == len(lead), name
    if any(not e.is_integer for Mk in run(M, groups) for e in Mk):
        FRAC.append(name)
    write(name, tex)
    OUT[name] = R
    return R

def inv_red(name, A, groups=None):
    """Row reduce [A | I]; return right half (the inverse) and check it."""
    A = Matrix(A); n = A.rows
    M = Matrix.hstack(A, eye(n))
    if groups is None:
        groups = auto_groups(M, ncoef=n, backward=True)
    tex, R = steps_tex(M, groups, aug=n)
    assert R[:, :n] == eye(n), name
    Ainv = R[:, n:]
    assert A * Ainv == eye(n) and Ainv == A.inv(), name
    if any(not e.is_integer for Mk in run(M, groups) for e in Mk):
        FRAC.append(name)
    write(name, tex)
    print(name, "inverse", Ainv.tolist())
    return Ainv

def sing_red(name, A):
    A = Matrix(A); n = A.rows
    M = Matrix.hstack(A, eye(n))
    groups = auto_groups(M, ncoef=n, backward=False)
    # stop as soon as a zero row appears on the left
    mats = run(M, groups)
    for k, Mk in enumerate(mats):
        if any(all(Mk[i, j] == 0 for j in range(n)) for i in range(n)):
            groups = groups[:k]
            break
    tex, R = steps_tex(M, groups, aug=n)
    assert any(all(R[i, j] == 0 for j in range(n)) for i in range(n)), name
    assert A.det() == 0
    write(name, tex)
    return R

def det_red(name, A, groups, notes=None):
    """Row reduce with replacements and swaps only; check det = (-1)^swaps * product of diagonal."""
    A = Matrix(A)
    tex, U = steps_tex(A, groups, aug=False, notes=notes)
    swaps = sum(1 for g in groups for op in g if op[0] == "swap")
    assert all(op[0] in ("swap", "add") for g in groups for op in g), name
    assert all(U[i, j] == 0 for i in range(U.rows) for j in range(i)), f"{name}: not triangular\n{U}"
    d = (-1) ** swaps
    for i in range(U.rows):
        d *= U[i, i]
    assert d == A.det(), (name, d, A.det())
    if any(not e.is_integer for Mk in run(A, groups) for e in Mk):
        FRAC.append(name)
    write(name, tex)
    print(name, "det", d, "U", U.tolist())
    return U

def lu_red(name, A):
    A = Matrix(A); n = A.rows
    groups = []
    M = A.copy(); L = eye(n)
    for c in range(n - 1):
        g = []
        for i in range(c + 1, n):
            m = M[i, c] / M[c, c]
            if m != 0:
                op = ("add", i + 1, c + 1, -m); g.append(op); M = apply(M, op); L[i, c] = m
        if g:
            groups.append(g)
    tex, U = steps_tex(A, groups, aug=False)
    assert L * U == A and all(U[i, j] == 0 for i in range(n) for j in range(i)), name
    write(name, tex)
    print(name, "L", L.tolist(), "U", U.tolist())
    return L, U

def col(*a):
    return Matrix(a)

h, s, k, x = symbols("h s k x")

# ---------------- Section 1 ----------------
A = Matrix([[2, 5], [1, 3]]); assert A * Matrix([[3, -5], [-1, 2]]) == eye(2) == Matrix([[3, -5], [-1, 2]]) * A
assert Matrix([[0, -1], [1, 0]]) * Matrix([[0, 1], [-1, 0]]) == eye(2)
assert Matrix([[1, 3], [1, 4]]) * Matrix([[4, -3], [-1, 1]]) == eye(2)
A = Matrix([[1, 2, 0], [0, 1, 0], [0, 0, 3]]); C = Matrix([[1, -2, 0], [0, 1, 0], [0, 0, Rt(1, 3)]])
assert A * C == eye(3) == C * A and C * col(5, 1, 6) == col(3, 1, 2)
assert Matrix([[1, 2], [2, 4]]) * col(2, -1) == col(0, 0)

# ---------------- Section 2 ----------------
A = Matrix([[3, 4], [1, 2]]); assert A.inv() == Matrix([[1, -2], [Rt(-1, 2), Rt(3, 2)]]); assert A.inv() * col(6, 4) == col(-2, 3)
assert Matrix([[2, h], [3, 6]]).det() == 12 - 3 * h
assert Matrix([[5, 2], [2, 1]]).inv() == Matrix([[1, -2], [-2, 5]])
assert Matrix([[2, -1], [4, 3]]).inv() == Rt(1, 10) * Matrix([[3, 1], [-4, 2]])
assert Matrix([[1, 3], [2, 6]]).det() == 0
assert Matrix([[1, -2], [-2, 5]]) * col(1, 3) == col(-5, 13)
assert Matrix([[h, 2], [8, h]]).det() == h**2 - 16
A = Matrix([[4, 3], [1, 1]]); Ai = A.inv(); assert Ai == Matrix([[1, -3], [-1, 4]])
assert Ai * col(1, 0) == col(1, -1) and Ai * col(0, 1) == col(-3, 4) and Ai * col(2, 5) == col(-13, 18)

# ---------------- Section 3 ----------------
A = Matrix([[1, 1], [0, 1]]); B = Matrix([[0, -1], [1, 0]])
assert A * B == Matrix([[1, -1], [1, 0]]) and (A * B).inv() == Matrix([[0, 1], [-1, 1]]) == B.inv() * A.inv()
assert A.inv() * B.inv() == Matrix([[1, 1], [-1, 0]])
A = Matrix([[2, 1], [1, 1]]); B = Matrix([[3, 1], [2, 0]]); assert A.inv() * B == Matrix([[1, 1], [1, -1]])
assert Matrix([[2, 1], [1, 1]]).inv() == Matrix([[1, -1], [-1, 2]])
A = Matrix([[1, 2], [0, 1]]); B = Matrix([[3, 0], [0, 1]])
assert (A * B).inv() == Matrix([[Rt(1, 3), Rt(-2, 3)], [0, 1]]) == B.inv() * A.inv()
Ai = Matrix([[3, -1], [2, 1]]); assert (Ai.inv().T).inv() == Ai.T and (2 * Ai.inv()).inv() == Matrix([[Rt(3, 2), Rt(-1, 2)], [1, Rt(1, 2)]])
A = Matrix([[2, 1], [1, 1]]); B = Matrix([[1, 0], [4, 3]]); X = B * A.inv(); assert X == Matrix([[1, -1], [1, 2]]) and X * A == B
assert Matrix([[0, 1], [1, 0]])**2 == eye(2)

# ---------------- Section 4 ----------------
E = Matrix([[1, 0, 0], [-2, 1, 0], [0, 0, 1]]); A = Matrix([[1, 2, 1], [2, 5, 4], [3, 1, 0]])
assert E * A == apply(A, ("add", 2, 1, -2)) == Matrix([[1, 2, 1], [0, 1, 2], [3, 1, 0]])
A = Matrix([[2, 1], [6, 4]])
R = red("ex4_3", A, aug=False, groups=[[("add", 2, 1, -3)], [("add", 1, 2, -1)], [("scale", 1, Rt(1, 2))]])
E1 = Matrix([[1, 0], [-3, 1]]); E2 = Matrix([[1, -1], [0, 1]]); E3 = Matrix([[Rt(1, 2), 0], [0, 1]])
assert E2 * E1 == Matrix([[4, -1], [-3, 1]]) and E3 * E2 * E1 == A.inv() == Matrix([[2, Rt(-1, 2)], [-3, 1]])
assert E1.inv() * E2.inv() * E3.inv() == A and E1.inv() * E2.inv() == Matrix([[1, 1], [3, 4]])
E = Matrix([[1, 0, 0], [0, 1, 0], [-3, 0, 1]]); assert E * Matrix([[1, 2], [0, 1], [3, 4]]) == Matrix([[1, 2], [0, 1], [0, -2]])
A = Matrix([[1, 3], [2, 7]]); E1 = Matrix([[1, 0], [-2, 1]]); E2 = Matrix([[1, -3], [0, 1]])
R = red("c4_4", A, aug=False, groups=[[("add", 2, 1, -2)], [("add", 1, 2, -3)]])
assert E2 * E1 == A.inv() == Matrix([[7, -3], [-2, 1]]) and E1.inv() * E2.inv() == A
assert Matrix([[2, 0], [0, 1]]) * Matrix([[0, 1], [1, 0]]) == Matrix([[0, 2], [1, 0]]) == Matrix([[0, 1], [1, 0]]) * Matrix([[1, 0], [0, 2]])

# ---------------- Section 5 ----------------
inv_red("ex5_1", [[1, 2, 0], [2, 5, -1], [4, 10, -1]])
assert Matrix([[5, 2, -2], [-2, -1, 1], [0, -2, 1]]) * col(3, 7, 15) == col(-1, 2, 1)
assert Matrix([[1, 2, 0], [2, 5, -1], [4, 10, -1]]) * col(-1, 2, 1) == col(3, 7, 15)
sing_red("ex5_2", [[1, 2, 3], [2, 5, 7], [1, 3, 4]])
inv_red("c5_1", [[1, 3], [2, 5]])
inv_red("c5_2", [[1, 0, 2], [0, 1, 0], [1, 0, 3]])
inv_red("c5_3", [[2, 1, 0], [1, 1, 1], [0, 1, 3]])
sing_red("c5_4", [[1, 2, -1], [2, 5, 0], [3, 7, -1]])
inv_red("c5_5a", [[1, 1, 1], [0, 1, 1], [0, 0, 1]])
assert Matrix([[1, 1, 1, 1], [0, 1, 1, 1], [0, 0, 1, 1], [0, 0, 0, 1]]).inv() == Matrix([[1, -1, 0, 0], [0, 1, -1, 0], [0, 0, 1, -1], [0, 0, 0, 1]])

# ---------------- Section 6 ----------------
R = red("ex6_1", [[1, 0, -2], [3, 1, -2], [-5, -1, 9]], aug=False, backward=False, groups=[[("add", 2, 1, -3), ("add", 3, 1, 5)], [("add", 3, 2, 1)]]); assert R == Matrix([[1, 0, -2], [0, 1, 4], [0, 0, 3]])
A = Matrix([[2, 4, 6], [1, 3, 5], [0, 1, 2]]); assert A.det() == 0 and A * col(1, -2, 1) == col(0, 0, 0)
red("ex6_2", A, aug=False, backward=False, groups=[[("swap", 1, 2)], [("add", 2, 1, -2)], [("swap", 2, 3)], [("add", 3, 2, 2)]])
assert Matrix([[3, -6], [-1, 2]]).det() == 0
A = Matrix([[1, 2, -1], [0, 3, 1], [2, 1, -3]]); assert A.det() == 0
red("c6_2", A, aug=False, backward=False, groups=[[("add", 3, 1, -2)], [("add", 3, 2, 1)]])
assert A * col(5, -1, 3) == col(0, 0, 0)

# ---------------- Section 7 ----------------
L, U = lu_red("ex7_1", [[2, 1, 1], [4, 3, 3], [8, 7, 9]])
assert L == Matrix([[1, 0, 0], [2, 1, 0], [4, 3, 1]]) and U == Matrix([[2, 1, 1], [0, 1, 1], [0, 0, 2]])
y = L.solve(col(1, 5, 19)); assert y == col(1, 3, 6) and U.solve(y) == col(-1, 0, 3)
Lc = Matrix([[1, 0, 0], [3, 1, 0], [-2, 4, 1]]); assert Lc.solve(col(2, 7, -3)) == col(2, 1, -3)
L, U = lu_red("c7_2", [[1, 2], [3, 8]]); assert L == Matrix([[1, 0], [3, 1]]) and U == Matrix([[1, 2], [0, 2]])
L, U = lu_red("c7_3", [[3, -1, 2], [-6, 4, -5], [9, 1, 9]])
assert L == Matrix([[1, 0, 0], [-2, 1, 0], [3, 2, 1]]) and U == Matrix([[3, -1, 2], [0, 2, -1], [0, 0, 5]])
y = L.solve(col(7, -16, 17)); assert y == col(7, -2, 0) and U.solve(y) == col(2, -1, 0)

# ---------------- Section 8 ----------------
assert Matrix([[3, 1], [1, 4]]).det() == 11 and Matrix([[4, -1], [1, 3]]).det() == 13
assert Matrix([[3, 1], [-1, 2]]).det() == 7
assert [Matrix(M).det() for M in ([[4, 1], [2, 3]], [[2, 5], [1, -3]], [[6, 4], [3, 2]])] == [10, -11, 0]
assert Matrix([[5, 1], [2, 3]]).det() == 13 and Matrix([[3, 1], [1, 3]]).det() == 8
assert [Matrix(M).det() for M in ([[1, 3], [0, 1]], [[2, 0], [0, -3]], [[1, -2], [2, 1]])] == [1, -6, 5]
assert Matrix([[2, 1], [-1, 3]]).det() == 7 and factor(Matrix([[k, 2], [3, k - 1]]).det()) == (k - 3) * (k + 2)

# ---------------- Section 9 ----------------
assert Matrix([[1, 5, 0], [2, 4, -1], [0, -2, 0]]).det() == -2
A = Matrix([[2, 0, 0, 3], [1, -1, 0, 2], [4, 5, 3, 1], [0, 0, 0, -2]]); assert A.det() == 12
assert Matrix([[2, 7, -1, 4], [0, -1, 5, 3], [0, 0, 3, 8], [0, 0, 0, 2]]).det() == -12
assert Matrix([[3, 0, 4], [2, 3, 2], [0, 5, -1]]).det() == 1
assert Matrix([[4, 0, 0], [7, -2, 0], [1, 9, 3]]).det() == -24
assert Matrix([[1, 2, 3], [0, 4, 5], [1, 0, 6]]).det() == 22
assert Matrix([[1, 0, 2, 0], [3, 2, 1, 4], [0, 0, 5, 0], [-1, 0, 1, 1]]).det() == 10
assert factor(Matrix([[x, 1, 0], [1, x, 1], [0, 1, x]]).det()) == x * (x**2 - 2)

# ---------------- Section 10 ----------------
det_red("ex10_1", [[1, -4, 2], [-2, 8, -9], [-1, 7, 0]],
        [[("add", 2, 1, 2), ("add", 3, 1, 1)], [("swap", 2, 3)]],
        notes={0: "det unchanged", 1: "det changes sign"})
U4 = Matrix([[1, 2, -1, 3], [0, 1, 2, -2], [0, 0, 2, 1], [0, 0, 0, -3]])
L4 = Matrix([[1, 0, 0, 0], [2, 1, 0, 0], [-1, 1, 1, 0], [3, 0, 2, 1]])
A4 = L4 * U4; print("ex10_2 A", A4.tolist())
det_red("ex10_2", A4, [[("add", 2, 1, -2), ("add", 3, 1, 1), ("add", 4, 1, -3)], [("add", 3, 2, -1)], [("add", 4, 3, -2)]],
        notes={0: "det unchanged", 1: "det unchanged", 2: "det unchanged"})
det_red("ex10_3", [[1, 2, 3], [4, 5, 6], [7, 8, 9]], [[("add", 2, 1, -4), ("add", 3, 1, -7)], [("add", 3, 2, -2)]],
        notes={0: "det unchanged", 1: "det unchanged"})
det_red("c10_2", [[1, 3, 0], [-2, -4, 1], [5, 13, 2]], [[("add", 2, 1, 2), ("add", 3, 1, -5)], [("add", 3, 2, 1)]])
det_red("c10_3", [[0, 2, 1], [1, -1, 3], [2, 1, 4]],
        [[("swap", 1, 2)], [("add", 3, 1, -2)], [("add", 3, 2, -1)], [("swap", 2, 3)], [("add", 3, 2, -2)]])
U4 = Matrix([[1, -1, 2, 0], [0, 2, 1, 1], [0, 0, 1, 3], [0, 0, 0, 2]])
L4 = Matrix([[1, 0, 0, 0], [-2, 1, 0, 0], [0, 1, 1, 0], [1, -1, 2, 1]])
A4 = L4 * U4; print("c10_4 A", A4.tolist())
det_red("c10_4", A4, [[("add", 2, 1, 2), ("add", 4, 1, -1)], [("add", 3, 2, -1), ("add", 4, 2, 1)], [("add", 4, 3, -2)]])
assert Matrix([[1, 2, h], [2, 5, 1], [0, 1, 3]]).det() == 2 + 2 * h

# ---------------- Section 11 ----------------
A = Matrix([[2, 1], [1, 3]]); B = Matrix([[1, -1], [2, 0]]); assert A * B == Matrix([[4, -2], [7, -1]]) and (A * B).det() == 10
A = Matrix([[1, 2], [3, 4]]); B = Matrix([[0, 1], [5, 2]]); assert A * B == Matrix([[10, 5], [20, 11]]) and (A * B).det() == 10 == A.det() * B.det()

# ---------------- Section 12 ----------------
A = Matrix([[3, -2], [-5, 4]]); b = col(6, 8); assert A.solve(b) == col(20, 27)
A = Matrix([[2, 1, 1], [1, -1, 1], [1, 2, -1]]); b = A * col(1, 2, -1); assert A.det() == 3 and b == col(3, -2, 6)
for i, v in enumerate([3, 6, -3]):
    Ai = A.copy(); Ai[:, i] = b; assert Ai.det() == v
A = Matrix([[3 * s, -2], [-6, s]]); b = col(4, 1)
sol = A.LUsolve(b); assert simplify(sol[0] - (4 * s + 2) / (3 * (s**2 - 4))) == 0 and simplify(sol[1] - (s + 8) / (s**2 - 4)) == 0
A = Matrix([[1, 2, 0], [2, 5, -1], [4, 10, -1]]); print("adj ex5_1", A.adjugate().tolist(), "cof", A.cofactor_matrix().tolist())
A = Matrix([[2, 1], [-3, 1]]); assert A.solve(col(7, -8)) == col(3, 1)
A = Matrix([[1, 1, 0], [0, 1, 1], [1, 0, 1]]); b = col(3, 5, 4); assert A.det() == 2 and A.solve(b) == col(1, 2, 3)
for i in range(3):
    Ai = A.copy(); Ai[:, i] = b; print("c12_2 det A", i + 1, Ai.det())
A = Matrix([[1, 0, 1], [0, 2, 0], [1, 0, 2]]); print("c12_3 cof", A.cofactor_matrix().tolist(), "adj", A.adjugate().tolist(), "inv", A.inv().tolist())
A = Matrix([[s, 1], [4, s]]); sol = A.LUsolve(col(1, 2)); assert simplify(sol[0] - 1 / (s + 2)) == 0 and simplify(sol[1] - 2 / (s + 2)) == 0

# ---------------- Section 13 ----------------
assert Matrix([[4, 1], [1, 5]]).det() == 19
assert Matrix([[1, 2, 0], [0, 1, 3], [2, 0, 1]]).det() == 13
T3 = Matrix([[1, 5, 2], [1, 2, 6], [1, 1, 1]]).T  # rows x, y, 1
assert abs(Matrix([[1, 5, 2], [1, 2, 6], [1, 1, 1]]).det()) == 19
A = Matrix([[2, 1], [5, 3]]); Ai = A.inv(); assert Ai == Matrix([[3, -1], [-5, 2]])
assert A * col(13, 1) == col(27, 68) and A * col(20, 8) == col(48, 124)
assert A * col(3, 15) == col(21, 60) and A * col(4, 5) == col(13, 35)
assert Matrix([[4, 3], [-2, 3]]).det() == 18 and Matrix([[1, 0, 3], [1, 2, 0], [0, 1, 1]]).det() == 5
assert Matrix([[2, 1], [4, 3]]).inv() == Matrix([[Rt(3, 2), Rt(-1, 2)], [-2, 1]])

# ---------------- Mixed review ----------------
assert Matrix([[4, 7], [1, 2]]).inv() == Matrix([[2, -7], [-1, 4]])
inv_red("m5", [[1, 1, 0], [1, 2, 1], [0, 1, 2]])
assert Matrix([[2, 0, 1], [3, 0, -1], [4, 5, 2]]).det() == 25
det_red("m7", [[0, 1, 2], [1, 3, -1], [2, 5, 1]], [[("swap", 1, 2)], [("add", 3, 1, -2)], [("add", 3, 2, 1)]])
assert Matrix([[3, -2, 1], [-2, 2, -1], [1, -1, 1]]) * col(1, 3, 5) == col(2, -1, 3) and Matrix([[1, 1, 0], [1, 2, 1], [0, 1, 2]]) * col(2, -1, 3) == col(1, 3, 5)
L, U = lu_red("m12", [[2, 3, 1], [4, 7, 5], [-2, 1, 9]])
y = L.solve(col(5, 17, 15)); print("m12 y", y.T, "x", U.solve(y).T)
assert factor(Matrix([[1, k, 0], [0, 1, k], [k, 0, 1]]).det()) == factor(k**3 + 1)
a_, b_, c_ = symbols("a b c")
assert factor(Matrix([[1, a_, a_**2], [1, b_, b_**2], [1, c_, c_**2]]).det() - (b_ - a_) * (c_ - a_) * (c_ - b_)) == 0
A = Matrix([[1, 0, 2], [2, 1, 0], [0, 3, 1]]); b = col(5, 4, 8); A2 = A.copy(); A2[:, 1] = b
assert A.det() == 13 and A2.det() == 26 and A.solve(b) == col(1, 2, 2)
assert Matrix([[1, 3], [2, -1]]).det() == -7
print("FRAC:", FRAC)
