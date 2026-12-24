import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from la import *
from sympy import Matrix, Rational as Rt, symbols, simplify

XY = ["x", "y"]; XYZ = ["x", "y", "z"]; X4 = ["x_1", "x_2", "x_3", "x_4"]; X3 = ["x_1", "x_2", "x_3"]
log = []

# ---------------- Section 3 / 5: the running example ----------------
S = [[1,1,1,6],[2,-1,1,3],[1,2,-1,2]]
G_fwd = [[("add",2,1,-2)], [("add",3,1,-1)], [("swap",2,3)], [("add",3,2,3)], [("scale",3,Rt(-1,7))]]
tex, E = eq_steps_tex(S, G_fwd, XYZ); write("ex3_eqsteps", tex)
assert E == Matrix([[1,1,1,6],[0,1,-2,-4],[0,0,1,3]])
tex, E2 = side_by_side_tex(S, G_fwd, XYZ); write("ex5_side", tex)
G_back = [[("add",2,3,2),("add",1,3,-1)], [("add",1,2,-1)]]
tex, R = steps_tex(E, G_back); write("ex6_back", tex)
assert R == Matrix(S).rref()[0] and R[:, -1] == Matrix([1,2,3])
tex, _ = eq_steps_tex(E, G_back, XYZ); write("ex6_back_eqs", tex)

# 2-variable geometric example (figure)
L = [[1,1,3],[2,-1,0]]
GL = [[("add",2,1,-2)], [("scale",2,Rt(-1,3))], [("add",1,2,-1)]]
tex, RL = steps_tex(L, GL); write("ex5_lines", tex)
assert RL == Matrix([[1,0,1],[0,1,2]])
tex, _ = side_by_side_tex(L, GL, XY); write("ex5_lines_side", tex)

# ---------------- Section 7 worked examples ----------------
A71 = [[0,1,2,-1],[2,4,-2,10],[3,5,1,10]]
G71 = [[("swap",1,2)], [("scale",1,Rt(1,2))], [("add",3,1,-3)], [("add",3,2,1)], [("scale",3,Rt(1,6))],
       [("add",2,3,-2),("add",1,3,1)], [("add",1,2,-2)]]
notes71 = {0: "need a nonzero pivot in row 1", 1: "make the pivot 1", 2: "zeros below pivot 1",
           3: "zero below pivot 2", 4: "echelon form reached; scale pivot 3",
           5: "backward phase: zeros above pivot 3", 6: "zero above pivot 2: RREF"}
tex, R = steps_tex(A71, G71, notes=notes71); write("ex7_1", tex)
assert R == Matrix(A71).rref()[0] and list(R[:, -1]) == [2,1,-1]

A72 = [[2,3,1,1],[3,2,2,5],[1,1,2,4]]
G72 = [[("swap",1,3)], [("add",2,1,-3),("add",3,1,-2)], [("scale",2,-1)], [("add",3,2,-1)], [("scale",3,Rt(-1,7))],
       [("add",2,3,-4),("add",1,3,-2)], [("add",1,2,-1)]]
notes72 = {0: "bring a row with leading 1 to the top", 1: "zeros below pivot 1", 2: "make pivot 2 equal 1",
           3: "zero below pivot 2", 4: "echelon form; scale pivot 3", 5: "zeros above pivot 3", 6: "zero above pivot 2"}
tex, R = steps_tex(A72, G72, notes=notes72); write("ex7_2", tex)
assert list(R[:, -1]) == [1,-1,2] and R == Matrix(A72).rref()[0]

# ---------------- Section 8 ----------------
A82 = [[1,2,-1,3,2],[2,4,1,0,10],[1,2,3,-5,10]]
G82 = [[("add",2,1,-2),("add",3,1,-1)], [("scale",2,Rt(1,3))], [("add",3,2,-4)], [("add",1,2,1)]]
notes82 = {0: "zeros below pivot 1", 1: "column 2 has no pivot; next pivot is in column 3", 2: "zero below pivot 2", 3: "zero above pivot 2: RREF"}
tex, R = steps_tex(A82, G82, notes=notes82); write("ex8_2", tex)
assert R == Matrix(A82).rref()[0]
sol, ps = read_solution(R, X4, ["s","t"]); check_solution(A82, sol, ps)
write("ex8_2_sol", "\\[" + sol_tex(sol, ps, X4) + "\\]")
log.append(("ex8_2", sol))

# ---------------- Section 9 ----------------
A91 = [[1,1,1,1],[1,2,3,2],[2,3,4,4]]
G91 = [[("add",2,1,-1),("add",3,1,-2)], [("add",3,2,-1)]]
tex, R = steps_tex(A91, G91); write("ex9_1", tex)
assert classify(A91) == "none"

# ---------------- Section 10 ----------------
T = [[1,0,0,-1,150],[1,-1,0,0,200],[0,-1,1,0,150],[0,0,1,-1,100]]
GT = [[("add",2,1,-1)], [("scale",2,-1)], [("add",3,2,1)], [("add",4,3,-1)]]
tex, R = steps_tex(T, GT); write("ex10_traffic", tex)
assert R == Matrix(T).rref()[0]
sol, ps = read_solution(R, X4, ["t"]); check_solution(T, sol, ps)
write("ex10_traffic_sol", "\\[" + sol_tex(sol, ps, X4) + "\\]")

C = [[3,0,-1,0,0],[8,0,0,-2,0],[0,2,-2,-1,0]]
GC = [[("scale",1,Rt(1,3))], [("add",2,1,-8)], [("swap",2,3)], [("scale",2,Rt(1,2))], [("scale",3,Rt(3,8))],
      [("add",2,3,1),("add",1,3,Rt(1,3))]]
tex, R = steps_tex(C, GC); write("ex10_chem", tex)
assert R == Matrix(C).rref()[0]
sol, ps = read_solution(R, X4, ["t"]); check_solution(C, sol, ps)
write("ex10_chem_sol", "\\[" + sol_tex(sol, ps, X4) + "\\]")
assert [e.subs(ps[0], 4) for e in sol] == [1,5,3,4]

P = [[1,1,1,6],[1,2,4,11],[1,3,9,18]]
GP = [[("add",2,1,-1),("add",3,1,-1)], [("add",3,2,-2)], [("scale",3,Rt(1,2))], [("add",2,3,-3),("add",1,3,-1)], [("add",1,2,-1)]]
tex, R = steps_tex(P, GP); write("ex10_parab", tex)
assert list(R[:, -1]) == [3,2,1]

# ================= ANSWERS =================
# Checkpoint 3 (equations only)
c3 = {
 "c3a": ([[1,-1,2,5],[0,1,1,4],[0,0,3,6]], XYZ, [3,2,2]),
 "c3b": ([[3,2,7],[1,-1,4]], XY, [3,-1]),
 "c3c": ([[1,1,1,2],[1,2,3,5],[2,3,5,9]], XYZ, [1,-1,2]),
 "c3d": ([[0,2,1,1],[1,1,-1,-2],[3,1,2,11]], XYZ, [2,-1,3]),
}
c3g = {
 "c3a": [[("scale",3,Rt(1,3))], [("add",2,3,-1),("add",1,3,-2)], [("add",1,2,1)]],
 "c3b": [[("swap",1,2)], [("add",2,1,-3)], [("scale",2,Rt(1,5))], [("add",1,2,1)]],
 "c3c": [[("add",2,1,-1),("add",3,1,-2)], [("add",3,2,-1)], [("add",2,3,-2),("add",1,3,-1)], [("add",1,2,-1)]],
 "c3d": [[("swap",1,2)], [("add",3,1,-3)], [("add",3,2,1)], [("scale",3,Rt(1,6))], [("add",2,3,-1),("add",1,3,1)], [("scale",2,Rt(1,2))], [("add",1,2,-1)]],
}
for k, (Ab, V, ans) in c3.items():
    tex, R = eq_steps_tex(Ab, c3g[k], V)
    assert R == Matrix(Ab).rref()[0] and list(R[:, -1]) == ans, (k, R)
    write(k, tex + "\\textbf{Solution:} $(" + ", ".join(ent(a) for a in ans) + ")$.\n")

# Checkpoint 5
A = [[1,2,3],[4,5,6]]; B = apply(A, ("add",2,1,-4)); assert B == Matrix([[1,2,3],[0,-3,-6]])
write("c5a", "\\[" + mat(A) + "\\;\\sim\\;" + mat(B) + "\\]")
A = [[0,2,4,6],[1,-1,3,2],[3,1,1,0]]
tex, R = steps_tex(A, [[("swap",1,2)], [("add",3,1,-3)], [("scale",2,Rt(1,2))]]); write("c5b", tex)
assert R == Matrix([[1,-1,3,2],[0,1,2,3],[0,4,-8,-6]])

# Checkpoint 6 (4): EF -> RREF
A = [[1,2,-1,3],[0,1,2,1],[0,0,1,2]]
tex, R = steps_tex(A, [[("add",2,3,-2),("add",1,3,1)], [("add",1,2,-2)]]); write("c6d", tex)
assert list(R[:, -1]) == [11,-3,2] and R == Matrix(A).rref()[0]

# Checkpoint 7
c7 = {
 "c7a": ([[1,3,5],[2,-1,3]], XY, [2,1]),
 "c7b": ([[1,2,1,1],[2,5,3,1],[-1,1,4,-6]], XYZ, [2,0,-1]),
 "c7c": ([[0,2,-1,4],[1,1,1,4],[3,-1,2,-2]], XYZ, [-1,3,2]),
 "c7d": ([[2,1,1,2],[4,-1,3,-3],[-2,2,1,2]], XYZ, [Rt(1,2),2,-1]),
 "c7e": ([[1,1,1,1,2],[1,-1,1,-1,0],[2,1,-1,1,3],[1,2,3,-1,-3]], X4, [1,-1,0,2]),
}
c7g = {
 "c7d": [[("scale",1,Rt(1,2))], [("add",2,1,-4),("add",3,1,2)], [("scale",2,Rt(-1,3))], [("add",3,2,-3)], [("scale",3,Rt(1,3))],
         [("add",2,3,Rt(1,3)),("add",1,3,Rt(-1,2))], [("add",1,2,Rt(-1,2))]],
}
for k, (Ab, V, ans) in c7.items():
    R, kind = answer_system(k, Ab, V, c7g.get(k))
    assert kind == "unique" and list(R[:, -1]) == ans, (k, R)

# Checkpoint 8
for k, (Ab, V) in {"c8a": ([[1,0,3,2],[0,1,-1,5]], X3), "c8b": ([[1,-4,0,0,1],[0,0,1,0,-2],[0,0,0,1,7]], X4)}.items():
    Ab = Matrix(Ab); assert Ab == Ab.rref()[0]
    sol, ps = read_solution(Ab, V); check_solution(Ab, sol, ps)
    write(k, "\\[" + sol_tex(sol, ps, V) + "\\]"); log.append((k, sol))
R, kind = answer_system("c8c", [[1,-1,2,1],[2,-1,5,4],[3,-1,8,7]], X3); assert kind == "infinite"
R, kind = answer_system("c8d", [[1,1,1,-1,1],[2,3,4,-5,2]], X4, params=["s","t"]); assert kind == "infinite"
E = Matrix([[3,-6,9,12]])
R, kind = answer_system("c8e", E, XYZ, params=["s","t"]); assert kind == "infinite"

# Checkpoint 9
R, kind = answer_system("c9b", [[1,2,-1,3],[2,5,1,7],[1,3,2,5]], XYZ); assert kind == "none"
h, k, a, b = symbols("h k a b")
A = Matrix([[1,h,-3],[-2,4,6]]); B = apply(A, ("add",2,1,2)); assert simplify(B[1,1]-(2*h+4))==0 and B[1,2]==0
A = Matrix([[1,3,2],[3,h,k]]); B = apply(A, ("add",2,1,-3)); assert simplify(B[1,1]-(h-9))==0 and simplify(B[1,2]-(k-6))==0
A = Matrix([[1,2,1,1],[2,3,1,0],[1,1,a,b]])
mats = run(A, [[("add",2,1,-2),("add",3,1,-1)], [("add",3,2,-1)]])
assert simplify(mats[-1][2,2]-a)==0 and simplify(mats[-1][2,3]-(b+1))==0
write("c9e", "\\[" + mat(A) + "\\;\\sim\\;" + mat(mats[1]) + "\\;\\sim\\;" + mat(mats[2]) + "\\]")
# a = 0, b = -1 general solution
Ab0 = A.subs({a:0, b:-1})
R, kind = answer_system("c9e_inf", Ab0, XYZ, conclude=True); assert kind == "infinite"

# Checkpoint 10
R, kind = answer_system("c10a", [[1,1,1,20],[4,3,5,80],[1,0,-2,0]], ["c","t","j"]); assert list(R[:, -1]) == [10,5,5]
R, kind = answer_system("c10b", [[1,-1,1,4],[1,1,1,0],[1,2,4,1]], ["a","b","c"]); assert list(R[:, -1]) == [1,-2,1]
R, kind = answer_system("c10c", [[1,0,-2,0],[0,2,-3,0]], X3); assert kind == "infinite"
R, kind = answer_system("c10d", [[2,0,-1,0,0],[6,0,0,-2,0],[0,2,-2,-1,0]], X4); assert kind == "infinite"
sol, ps = read_solution(R, X4); assert [e.subs(ps[0], 6) for e in sol] == [2,7,4,6]
R, kind = answer_system("c10e", [[1,0,-1,200],[1,-1,0,200],[0,1,-1,0]], X3); assert kind == "infinite"

# Mixed review
R, kind = answer_system("m2", [[2,3,1],[5,-1,11]], XY); assert list(R[:, -1]) == [2,-1]
M3 = Matrix([[1,3,-2,5],[2,6,-1,7],[-1,-3,4,-9]])
tex, R = steps_tex(M3, auto_groups(M3, ncoef=4), aug=False); write("m3", tex); assert R == M3.rref()[0]
log.append(("m3 rref", R, M3.rref()[1]))
R, kind = answer_system("m4", [[1,2,-1,3],[2,5,1,10],[3,7,0,13]], XYZ); assert kind == "infinite"
R, kind = answer_system("m5", [[1,-1,2,3],[2,1,1,4],[4,-1,5,9]], XYZ); log.append(("m5", kind))
R, kind = answer_system("m8", [[1,0,0,1],[1,1,0,3],[1,0,1,-1]], ["a","b","c"]); assert list(R[:, -1]) == [1,2,-2]
M11 = [[1,2,0,1,8],[2,3,1,0,7],[0,1,2,-1,-3],[1,0,1,2,6]]
R, kind = answer_system("m11", M11, X4); log.append(("m11", kind, list(R[:, -1])))
R, kind = answer_system("m13", [[1,0,-6,0,0],[0,2,-12,0,0],[2,1,-6,-2,0]], X4); log.append(("m13", read_solution(R, X4)[0]))
A = Matrix([[1,1,1,1],[1,2,3,2],[1,3,a,b]])
mats = run(A, [[("add",2,1,-1),("add",3,1,-1)], [("add",3,2,-2)]])
assert simplify(mats[-1][2,2]-(a-5))==0 and simplify(mats[-1][2,3]-(b-3))==0
write("m15", "\\[" + mat(A) + "\\;\\sim\\;" + mat(mats[1]) + "\\;\\sim\\;" + mat(mats[2]) + "\\]")
R, kind = answer_system("m15_inf_full", A.subs({a:5, b:3}), XYZ); assert kind == "infinite"
E5 = mats[2].subs({a:5, b:3}); F5 = apply(E5, ("add",1,2,-1))
assert F5 == A.subs({a:5, b:3}).rref()[0]
write("m15_inf", "\\[" + mat(E5) + "\\;\\sim\\;" + mat(F5) + "\\qquad \\op{R_1 \\leftarrow R_1 - R_2}\\]\n"
      "\\textbf{Infinitely many solutions.} With $t$ any real number:\n\\[x = t,\\quad y = 1 - 2t,\\quad z = t.\\]")
# parameter k problem (m6)
kk = symbols("k")
A = Matrix([[1,kk,1],[kk,1,1]]); B = apply(A, ("add",2,1,-kk))
assert simplify(B[1,1]-(1-kk**2))==0 and simplify(B[1,2]-(1-kk))==0
write("m6", "\\[" + mat(A) + "\\;\\sim\\;" + mat(B) + "\\]")

for item in log: print(item)
print("ALL CHECKS PASSED")

# ---- extra checks for hand-written answers ----
M = Matrix([[1,2,3],[2,4,7],[3,6,10]]); assert M.rref()[1] == (0, 2)
tex, R = steps_tex(M, [[("add",2,1,-2),("add",3,1,-3)], [("add",3,2,-1)]], aug=False); write("c6b", tex)
assert R == Matrix([[1,2,3],[0,0,1],[0,0,0]])
# 6.5: two echelon forms of [[2,4],[1,3]]
M = Matrix([[2,4],[1,3]])
assert apply(M, ("add",2,1,Rt(-1,2))) == Matrix([[2,4],[0,1]])
assert apply(apply(M, ("swap",1,2)), ("add",2,1,-2)) == Matrix([[1,3],[0,-2]])
# 2.2 substitution
p = [1,-2,3]
for row, rhs in [([1,1,1],2),([2,-1,1],7),([1,3,-1],-8)]:
    assert sum(a*b for a,b in zip(row,p)) == rhs
assert 2*2 - 0 + 0 != 7
# 2.4(c)
assert classify([[5,-1,2],[1,1,4]]) == "unique" and Matrix([[5,-1,2],[1,1,4]]).rref()[0][:, -1] == Matrix([1,3])
assert classify([[2,-3,6],[4,-6,12]]) == "infinite" and classify([[1,2,1],[3,6,2]]) == "none"
# 1.1, 1.2, 1.3
assert Matrix([[1,1,4],[1,-1,2]]).rref()[0][:, -1] == Matrix([3,1])
assert classify([[2,1,3],[4,2,6]]) == "infinite" and classify([[1,-2,1],[2,-4,5]]) == "none"
assert Matrix([[1,1,9],[12,7,88]]).rref()[0][:, -1] == Matrix([5,4])
assert classify([[-2,1,1],[-2,1,-3]]) == "none" and classify([[-2,1,1],[1,1,4]]) == "unique"
assert Matrix([[-2,1,1],[1,1,4]]).rref()[0][:, -1] == Matrix([1,3])
# 9.1 classify
assert classify([[1,2,-1,3],[0,1,4,2],[0,0,5,0]]) == "unique"
assert classify([[1,-3,2,1],[0,0,1,4],[0,0,0,0]]) == "infinite"
assert classify([[2,1,0,4],[0,3,-1,1],[0,0,0,6]]) == "none"
assert classify([[1,0,5,2,-1],[0,1,-2,0,3]]) == "infinite"
# 9.6(c) example and (d) example
assert classify([[1,1,2],[1,-1,0],[2,1,3]]) == "unique"
assert classify([[1,0,2],[0,1,3],[0,0,0]]) == "unique"
# M9 sample system
t = symbols("t"); sol = [1-t, t, 2]
check_solution([[1,1,0,1],[0,0,1,2],[2,2,1,4]], sol, [t])
# M10(b)
R, kind = answer_system("m10b", [[1,1,1,1],[1,-1,0,0]], XYZ); assert kind == "infinite"
check_solution([[1,1,1,1],[1,-1,0,0]], [t, t, 1-2*t], [t])
# M1
write("m1", "\\[" + mat([[4,-1,2,0],[1,0,3,-2],[0,1,-1,5]]) + "\\]")
# 4.x answers
write("c4a", "\\[\\text{coefficient matrix } " + mat([[1,-3],[2,1]], aug=False) + ",\\qquad \\text{augmented matrix } " + mat([[1,-3,4],[2,1,-1]]) + "\\]")
write("c4b", "\\[" + mat([[2,0,-1,5],[-3,1,0,-4],[1,1,1,0]]) + "\\]")
# M7(c) counterexample
assert classify([[1,1,1],[1,1,2]]) == "none"
# example 9.2/9.3 symbolic
A = Matrix([[1,-3,h],[-2,6,-5]]); B = apply(A, ("add",2,1,2)); assert B[1,0]==0 and B[1,1]==0 and simplify(B[1,2]-(2*h-5))==0
write("ex9_2", "\\[" + mat(A) + "\\;\\sim\\;" + mat(B) + "\\quad \\color{opblue} R_2 \\leftarrow R_2 + 2R_1\\]")
A = Matrix([[1,h,4],[3,6,8]]); B = apply(A, ("add",2,1,-3)); assert simplify(B[1,1]-(6-3*h))==0 and B[1,2]==-4
write("ex9_3", "\\[" + mat(A) + "\\;\\sim\\;" + mat(B) + "\\quad \\color{opblue} R_2 \\leftarrow R_2 - 3R_1\\]")
A = Matrix([[1,h,-3],[-2,4,6]]); B = apply(A, ("add",2,1,2)); write("c9c", "\\[" + mat(A) + "\\;\\sim\\;" + mat(B) + "\\]")
A = Matrix([[1,3,2],[3,h,k]]); B = apply(A, ("add",2,1,-3)); write("c9d", "\\[" + mat(A) + "\\;\\sim\\;" + mat(B) + "\\]")
print("EXTRA CHECKS PASSED")
tex, _ = eq_steps_tex([[1,1,3],[2,-1,0]], [[("add",2,1,-2)], [("scale",2,Rt(-1,3))], [("add",1,2,-1)]], XY); write("ex3_lines_eqs", tex)
print("ex3 lines ok")
