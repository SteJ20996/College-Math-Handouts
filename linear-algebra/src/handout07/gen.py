"""Handout 7: generates row-reduction displays in gen/*.tex and checks every stated number with sympy."""
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from la import *
from sympy import Matrix, Rational as Rt, zeros, eye, symbols, sqrt, simplify, nsimplify, acos, pi, expand, integrate, diag, cos, sin, Integer

FRAC = []
OUT = {}
HERE = os.path.dirname(os.path.abspath(__file__))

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

def wz(A):
    A = Matrix(A); return Matrix.hstack(A, zeros(A.rows, 1))
def col(*v): return Matrix(v)
def dot(u, v): return (Matrix(u).T * Matrix(v))[0]
def nrm(u): return sqrt(dot(u, u))
def proj(y, u): y, u = Matrix(y), Matrix(u); return dot(y, u) / dot(u, u) * u
def ang(u, v): return acos(dot(u, v) / (nrm(u) * nrm(v)))
def perp(z, *vs):
    for v in vs: assert simplify(dot(z, v)) == 0, (z, v)
def orthset(*vs):
    for i in range(len(vs)):
        for j in range(i+1, len(vs)): assert dot(vs[i], vs[j]) == 0, (vs[i], vs[j])
def nulbasis(A, basis):
    A = Matrix(A)
    for v in basis: assert A * Matrix(v) == zeros(A.rows, 1)
    assert len(basis) == A.cols - A.rank() and (len(basis) == 0 or Matrix.hstack(*[Matrix(v) for v in basis]).rank() == len(basis))

for f in sorted(os.listdir(HERE)):
    if f.startswith("gen_") and f.endswith(".py"):
        exec(open(os.path.join(HERE, f)).read())

print("fractions in:", FRAC)
print("all checks passed")
