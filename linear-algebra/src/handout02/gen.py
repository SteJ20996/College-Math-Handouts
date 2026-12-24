"""Handout 2: generates every row-reduction display in gen/*.tex and checks every stated answer with sympy."""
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
from sympy import solve
assert solve([x + y - 7, x - y - 1], [x, y]) == {x: 4, y: 3}
assert solve([2*a - b - 5, a + 3 - 4, c - a - b], [a, b, c]) == {a: 1, b: -3, c: -2}
assert sorted(solve([x**2 - 4, y - x - 1], [x, y])) == [(-2, -1), (2, 3)]
assert solve([a + b - 4, 2*a - b - 5], [a, b]) == {a: 3, b: 1}

# ================= Section 2 =================
u, v = col(1, -2), col(3, 4)
assert u + v == col(4, 2) and 3*u == col(3, -6) and u - v == col(-2, -6) and -2*v == col(-6, -8)
A_, B_, C_ = col(2, 0, -1), col(1, 3, 4), col(0, -1, 2)
assert 2*A_ - B_ + 3*C_ == col(3, -6, 0)
s, t = col(40, 25, 60, 8), col(35, 30, 55, 10)
assert s + t == col(75, 55, 115, 18) and (s + t) / 2 == col(Rt(75, 2), Rt(55, 2), Rt(115, 2), 9)
A_, B_ = col(1, -4, 2), col(2, 1, -5)
assert (2*B_ - A_) / 3 == col(1, 2, -4)
assert -3*col(2, -1, 4) == col(-6, 3, -12)
p, q = col(1, 5), col(7, -1)
assert (p + q) / 2 == col(4, 2) and p + (q - p) / 3 == col(3, 3) and p + 2*(q - p) / 3 == col(5, 1)
assert 2*col(1, -2, 3) - 3*col(4, 0, -1) == col(-10, -4, 9)
assert (col(5, 7) - col(3, -1)) / 2 == col(1, 4)

# ================= Section 3 =================
U, V = col(2, 1), col(-1, 1)
assert 3*U + 2*V == col(4, 5) and U + V == col(1, 2) and 2*U - V == col(5, 1) and -U + V == col(-3, 0)
red("ex3_2", aug(U, V, col(4, 5)), groups=[[("swap", 1, 2)], [("add", 2, 1, -2)], [("scale", 2, Rt(-1, 3))], [("add", 1, 2, -1)]])
a1, a2 = col(1, 2, -1), col(3, 1, 2)
G33 = [[("add", 2, 1, -2), ("add", 3, 1, 1)], [("scale", 2, Rt(-1, 5))], [("add", 3, 2, -5)], [("add", 1, 2, -3)]]
R = red("ex3_3", aug(a1, a2, col(5, 0, 5)), groups=G33)
assert R[:, 2] == col(-1, 2, 0) and -a1 + 2*a2 == col(5, 0, 5)
R = red("ex3_4", aug(a1, a2, col(5, 0, 4)), backward=False, groups=G33[:3])
assert not in_span(col(5, 0, 4), a1, a2) and R[2, 2] == -1
# checkpoint 3
u, v = col(1, 2), col(3, -1)
assert 2*u + v == col(5, 3) and u - 3*v == col(-8, 5)
a1, a2, bb = col(1, 0, 2), col(-2, 3, 1), col(-1, 6, 8)
R = red("c3_3", aug(a1, a2, bb))
assert 3*a1 + 2*a2 == bb
a1, a2, bb = col(1, 2, 1), col(2, 5, 3), col(3, 4, 2)
assert not in_span(bb, a1, a2)
red("c3_4", aug(a1, a2, bb), backward=False)
a1, a2, a3, bb = col(1, 0, 1), col(2, 1, 0), col(0, 1, 2), col(3, 3, 5)
R = red("c3_5", aug(a1, a2, a3, bb))
assert R[:, 3] == col(1, 1, 2) and a1 + a2 + 2*a3 == bb
a1, a2 = col(1, -1, 2), col(2, 1, 0)
M = Matrix([[1, 2, 1], [-1, 1, h], [2, 0, -6]])
assert in_span(col(1, 5, -6), a1, a2) and not in_span(col(1, 4, -6), a1, a2)
assert -3*a1 + 2*a2 == col(1, 5, -6)

# ================= Section 4 =================
assert in_span(col(2, 3, 5), col(1, 0, 1), col(0, 1, 1)) and not in_span(col(2, 3, 4), col(1, 0, 1), col(0, 1, 1))
assert -3*col(1, 2, -1) + 3*col(2, 5, 1) == col(3, 9, 6)
for hv in range(-5, 20):
    assert in_span(col(3, hv, 6), col(1, 2, -1), col(2, 5, 1)) == (hv == 9)
# checkpoint 4
a1, a2 = col(1, 1, 2), col(2, 3, 3)
R = red("c4_2b", aug(a1, a2, col(1, -1, 4)))
assert 5*a1 - 2*a2 == col(1, -1, 4)
red("c4_2c", aug(a1, a2, col(0, 1, 1)), backward=False)
assert not in_span(col(0, 1, 1), a1, a2)
for hv in range(-5, 10):
    assert in_span(col(0, hv, 6), col(1, -1, 3), col(-2, 3, -4)) == (hv == 3)
assert 6*col(1, -1, 3) + 3*col(-2, 3, -4) == col(0, 3, 6)
# 4.4 plane b1+b2+b3 = 0
v1, v2 = col(1, -1, 0), col(0, 1, -1)
assert all(sum(w) == 0 for w in (v1, v2))

# ================= Section 5 =================
A = Matrix([[1, 2, -1], [0, -3, 4]]); assert A*col(3, 1, 2) == col(3, 5)
A = Matrix([[2, -1], [0, 3], [-4, 1]]); assert A*col(5, 2) == col(8, 6, -18)
A = Matrix([[1, 2, 0], [2, 3, 1], [1, 1, 2]]); bb = col(0, 2, 3)
R = red("ex5_3", aug(A, bb))
assert R[:, 3] == col(2, -1, 1) and A*col(2, -1, 1) == bb
A = Matrix([[0, -1], [1, 0]])
assert A*col(1, 0) == col(0, 1) and A*col(2, 1) == col(-1, 2) and A*col(0, 1) == col(-1, 0)
# checkpoint 5
assert Matrix([[2, -1], [3, 4]])*col(5, 2) == col(8, 23)
assert Matrix([[1, 0, 3], [-2, 1, 1]])*col(2, -1, 4) == col(14, -1)
assert Matrix([[1, 2], [0, 1], [3, -1]])*col(4, -2) == col(0, -2, 14)
A = Matrix([[1, 1, 2], [1, 2, 3], [2, 1, 4]]); bb = col(1, 0, 4)
R = red("c5_3", aug(A, bb))
assert R[:, 3] == col(1, -2, 1)
A = Matrix([[1, -2, 3], [4, 0, -1]])
assert A*col(2, 1, -1) == col(-3, 9)

# ================= Section 6 =================
A = Matrix([[1, 2, 0], [0, 1, 1], [1, 3, 1]]); assert A.rank() == 2
for w in (col(1, 0, 1), col(2, 1, 3), col(0, 1, 1)):
    assert w[2] == w[0] + w[1]
A = Matrix([[1, 2, -1], [2, 3, 0], [0, 1, 3]])
red("ex6_2", A, aug=False, backward=False, groups=[[("add", 2, 1, -2)], [("add", 3, 2, 1)]])
assert A.rank() == 3
A = Matrix([[1, 0, 2], [-1, 1, 1], [2, 3, 0]]); assert A.rank() == 3
red("c6_2", A, aug=False, backward=False)
A = Matrix([[1, -1, 2], [2, 1, 1], [1, 2, -1]]); assert A.rank() == 2
assert A.row(2) == A.row(1) - A.row(0)
for hv in range(-5, 6):
    assert (Matrix([[1, 2, 1], [0, 1, hv], [2, 3, 1]]).rank() == 3) == (hv != 1)
assert Matrix([[1, 2, 1], [0, 1, h], [2, 3, 1]]).det().expand() == h - 1

# ================= Section 7 =================
A = Matrix([[1, 2, -1], [2, 5, 1], [1, 3, 2]])
R = red("ex7_1", aug(A, zeros(3, 1)))
assert null(A) == [col(7, -3, 1)]
assert A*col(1, -3, 2) != zeros(3, 1)
A72 = Matrix([[1, -3, 2]])
for w in (col(3, 1, 0), col(-2, 0, 1)):
    assert A72*w == Matrix([[0]])
A = Matrix([[1, 2, 0, -1], [2, 4, 1, 1], [-1, -2, 1, 4]])
R = red("ex7_3", aug(A, zeros(3, 1)))
for w in (col(-2, 1, 0, 0), col(1, 0, -3, 1)):
    assert A*w == zeros(3, 1)
assert A.rank() == 2
# checkpoint 7
A = Matrix([[1, -1, 2], [2, -1, 5], [-1, 3, 0]])
R = red("c7_2", aug(A, zeros(3, 1)))
assert A.rank() == 2 and A*col(-3, -1, 1) == zeros(3, 1)
for w in (col(-2, 1, 0), col(4, 0, 1)):
    assert Matrix([[1, 2, -4]])*w == Matrix([[0]])
A = Matrix([[1, 3, 1, 1], [2, 6, 3, 1]])
R = red("c7_4", aug(A, zeros(2, 1)))
assert A.rank() == 2
for w in (col(-3, 1, 0, 0), col(-2, 0, 1, 1)):
    assert A*w == zeros(2, 1)
A = Matrix([[1, -1, 0], [0, 1, -1]])
assert null(A) == [col(1, 1, 1)]

# ================= Section 8 =================
A = Matrix([[1, 2, -1], [2, 5, 1], [1, 3, 2]]); bb = col(1, 3, 2)
R = red("ex8_1", aug(A, bb))
assert R == Matrix([[1, 0, -7, -1], [0, 1, 3, 1], [0, 0, 0, 0]])
assert A*col(-1, 1, 0) == bb
assert Matrix([[1, -3, 2]])*col(6, 0, 0) == Matrix([[6]])
assert Matrix([[1, 2]])*col(4, 0) == Matrix([[4]]) and Matrix([[1, 2]])*col(-2, 1) == Matrix([[0]])
# checkpoint 8
assert col(1, 2, 0) + col(3, -1, 1) == col(4, 1, 1) and col(1, 2, 0) - col(3, -1, 1) == col(-2, 3, -1)
assert Matrix([[2, -1]])*col(2, 0) == Matrix([[4]]) and Matrix([[2, -1]])*col(1, 2) == Matrix([[0]])
assert Matrix([[1, 2, -4]])*col(5, 0, 0) == Matrix([[5]])
A = Matrix([[1, -1, 2], [2, -1, 5], [-1, 3, 0]]); bb = col(1, 3, 1)
R = red("c8_4", aug(A, bb))
assert A*col(2, 1, 0) == bb and R[:, 3] == col(2, 1, 0)

# ================= Section 9 =================
v1, v2, v3 = col(1, -1, 2), col(2, 1, 1), col(0, 3, -3)
R = red("ex9_1", aug(v1, v2, v3, zeros(3, 1)))
assert 2*v1 - v2 + v3 == zeros(3, 1) and R[:, :3] == Matrix([[1, 0, -2], [0, 1, 1], [0, 0, 0]])
A = Matrix.hstack(col(1, 0, 2), col(2, 1, 0), col(0, 1, 1))
red("ex9_2", A, aug=False, backward=False, groups=[[("add", 3, 1, -2)], [("add", 3, 2, 4)]])
assert A.rank() == 3
# checkpoint 9
A = Matrix.hstack(col(1, 2, 0), col(0, 1, 3), col(1, 0, 1)); assert A.rank() == 3
red("c9_1", A, aug=False, backward=False)
v1, v2, v3 = col(1, 2, 3), col(2, -1, 1), col(4, 3, 7)
R = red("c9_2", aug(v1, v2, v3, zeros(3, 1)))
assert 2*v1 + v2 - v3 == zeros(3, 1)
A = Matrix([[1, 2, 0], [3, 6, 1], [-1, -2, 4]])
R = red("c9_3", aug(A, zeros(3, 1)))
assert null(A) == [col(-2, 1, 0)]
M = Matrix.hstack(col(1, -1, 2), col(3, -2, 5), col(1, 0, h))
assert M.det().expand() == h - 1


# ================= Section 10 =================
v1, v2, v3, v4 = col(1, 0, 1), col(0, 1, 1), col(1, 1, 0), col(2, 3, 5)
R = red("ex10_3", Matrix.hstack(v1, v2, v3, v4), aug=False)
assert 2*v1 + 3*v2 - v4 == zeros(3, 1)
assert null(Matrix.hstack(v1, v2, v3, v4)) == [col(-2, -3, 0, 1)]
uu, vv = col(1, 2, -1), col(3, 1, 2)
assert Matrix.hstack(uu, vv, uu + vv).rank() == 2 and Matrix.hstack(uu, vv, col(0, 0, 1)).rank() == 3
red("c10_2", Matrix.hstack(uu, vv, col(0, 0, 1)), aug=False, backward=False)
v1, v2, v3, v4 = col(1, -1, 0), col(2, 1, 3), col(0, 1, 1), col(3, 1, 5)
A = Matrix.hstack(v1, v2, v3, v4)
R = red("c10_3", A, aug=False)
assert A.rank() == 3 and null(A) == [col(Rt(2, 3), Rt(-1, 3), 1, 0)]
assert 2*v1 - v2 + 3*v3 == zeros(3, 1)
assert not in_span(v4, v1, v2, v3)

# ================= Section 11 =================
aa, bb_, tt = col(5, 30, 2), col(10, 15, 5), col(35, 120, 16)
G111 = [[("scale", 1, Rt(1, 5))], [("add", 2, 1, -30), ("add", 3, 1, -2)], [("swap", 2, 3)], [("add", 3, 2, 45)], [("add", 1, 2, -2)]]
R = red("ex11_1", aug(aa, bb_, tt), groups=G111)
assert R[:, 2] == col(3, 2, 0) and 3*aa + 2*bb_ == tt
assert not in_span(col(35, 120, 18), aa, bb_)
assert Matrix([[2, 1], [1, 3]]).solve(col(7, 11)) == col(2, 3)
c1, c2, c3 = col(12, 30, 8, 25), col(5, 5, 3, 4), col(17, 35, 11, 29)
assert c1 + c2 == c3 and Matrix.hstack(c1, c2).rank() == 2
# checkpoint 11
P, Q = col(2, 10, 1), col(6, 5, 2)
R = red("c11_1", aug(P, Q, col(20, 50, 8)))
assert 4*P + 2*Q == col(20, 50, 8) and not in_span(col(20, 50, 10), P, Q)
assert 5*col(1, 2) - 2*col(3, -1) == col(-1, 12)
c1, c2, c3 = col(1, 2, 0, 3), col(2, 1, 1, 0), col(4, 5, 1, 6)
R = red("c11_3", Matrix.hstack(c1, c2, c3), aug=False)
assert 2*c1 + c2 - c3 == zeros(4, 1) and null(Matrix.hstack(c1, c2, c3)) == [col(-2, -1, 1)]

# ================= Mixed review =================
assert 3*col(2, -1, 4) - 2*col(1, 3, -2) == col(4, -9, 16)
assert Matrix([[2, -1, 0], [1, 3, -2]])*col(3, 2, 1) == col(4, 7)
a1, a2 = col(1, 0, 2), col(1, 1, 1)
R = red("m5", aug(a1, a2, col(2, -1, 5)))
assert 3*a1 - a2 == col(2, -1, 5) and not in_span(col(2, -1, 6), a1, a2)
assert col(1, 0, -1).dot(col(1, 0, 1)) == 0 and col(0, 2, 0).dot(col(1, 0, 1)) == 0
A = Matrix([[1, 2, -3], [2, 5, -4]])
R = red("m7", aug(A, zeros(2, 1)))
assert null(A) == [col(7, -2, 1)]
R = red("m8", aug(A, col(1, 4)))
assert A*col(-3, 2, 0) == col(1, 4)
A = Matrix.hstack(col(1, 1, 0), col(0, 1, 1), col(1, 0, 1)); assert A.rank() == 3
red("m9a", A, aug=False, backward=False)
A = Matrix.hstack(col(1, 1, 0), col(0, 1, 1), col(1, 0, -1)); assert A.rank() == 2
R = red("m9b", A, aug=False)
assert col(1, 1, 0) - col(0, 1, 1) - col(1, 0, -1) == zeros(3, 1)
A = Matrix([[1, 3, -2], [-1, -2, 4], [2, 5, -6]]); assert A.rank() == 2
for w in (A.col(0), A.col(1), A.col(2)):
    assert w[0] == w[1] + w[2]
for hv in range(-5, 6):
    assert in_span(col(2, hv, 1), col(1, -1, 0), col(1, 2, 1)) == (hv == 1)
M = Matrix.hstack(col(1, 2, -1), col(2, h, 0), col(0, 1, 1))
assert M.det().expand() == h - 6
assert 2*col(1, 2, -1) + 2*col(0, 1, 1) == col(2, 6, 0)

print("ALL CHECKS PASSED")
print("displays with fractions:", FRAC)
