# ---------------- Sections 1-5 ----------------
assert dot((2,-5,-1),(3,2,-3)) == -1 and dot((2,-5,-1),(2,-5,-1)) == 30
assert nrm((3,4)) == 5 and nrm((2,3,6)) == 7 and nrm((1,-2,2,0)) == 3
assert nrm((2,3)) == sqrt(13) and nrm(col(4,1)-col(1,3)) == sqrt(13) and nrm(col(5,1,-2)-col(3,-1,-1)) == 3
# Checkpoint 1
assert dot((-1,2),(4,6)) == 8 and dot((4,6),(4,6)) == 52 and dot((3,-1,-5),(6,-2,3)) == 5 and nrm((6,-2,3)) == 7
assert nrm((8,-15)) == 17
assert nrm(col(10,-3)-col(-1,-5)) == 5*sqrt(5) and nrm(col(0,-5,2)-col(-4,-1,8)) == 2*sqrt(17)
assert nrm((1,2,2)) == 3
assert 9 + 2*6 + 16 == 37
# Section 2
assert dot((2,1),(-1,2)) == 0 and nrm(col(2,1)-col(-1,2)) == nrm(col(2,1)+col(-1,2)) == sqrt(10)
assert dot((2,1,-1),(1,0,2)) == 0 and dot((1,2,2),(2,1,-2)) == 0 and dot((1,3,-2,1),(2,-1,0,4)) == 3
assert ang((3,1),(1,2)) == pi/4 and ang((1,1,0),(1,0,1)) == pi/3
# Checkpoint 2
assert dot((12,3,-5),(2,-3,3)) == 0 and dot((3,2,-5,0),(-4,1,-2,6)) == 0 and dot((-3,7,4,0),(1,-8,15,-7)) == 1
assert ang((1,sqrt(3)),(sqrt(3),1)) == pi/6 and ang((1,2,-1),(2,-1,0)) == pi/2 and ang((1,1,0),(-1,0,1)) == 2*pi/3
k = symbols('k'); from sympy import solve
assert solve(dot((1,k,3),(k,2,-1)), k) == [1]
assert dot((2,-1,2),(1,2,0)) == 0 and nrm(col(2,-1,2)+col(1,2,0))**2 == 14 == 9 + 5
assert dot(col(1,1)-col(4,3), col(2,6)-col(4,3)) == 0
assert dot(col(4,3)-col(1,1), col(2,6)-col(1,1)) != 0 and dot(col(1,1)-col(2,6), col(4,3)-col(2,6)) != 0
# Section 3
nulbasis(Matrix([[1,1,1]]), [(-1,1,0),(-1,0,1)])
red("ex3_1", wz([[1,2,1],[2,4,3]]), groups=[[("add",2,1,-2)],[("add",1,2,-1)]])
nulbasis(Matrix([[1,2,1],[2,4,3]]), [(-2,1,0)])
A = Matrix([[1,0,-1],[0,1,1],[1,1,0]])
red("ex3_2a", wz(A), groups=[[("add",3,1,-1)],[("add",3,2,-1)]])
assert OUT["ex3_2a"] == Matrix([[1,0,-1,0],[0,1,1,0],[0,0,0,0]])
nulbasis(A, [(1,-1,1)]); nulbasis(A.T, [(-1,-1,1)])
red("ex3_2b", wz(A.T), groups=[[("add",3,1,1)],[("add",3,2,-1)]])
assert OUT["ex3_2b"] == Matrix([[1,0,1,0],[0,1,1,0],[0,0,0,0]])
perp(col(1,-1,1), (1,0,-1), (0,1,1)); perp(col(-1,-1,1), (1,0,1), (0,1,1))
# Checkpoint 3
nulbasis(Matrix([[3,-4]]), [(4,3)])
W = Matrix([[1,-1,2],[0,1,1]]); nulbasis(W, [(-3,-1,1)])
red("a3_2", wz(W), groups=[[("add",1,2,1)]])
nulbasis(Matrix([[1,-2,3]]), [(2,1,0),(-3,0,1)])
A = Matrix([[1,3],[2,6],[-1,-3]]); nulbasis(A, [(-3,1)]); nulbasis(A.T, [(-2,1,0),(1,0,1)])
assert A.rank() == 1
# Section 4
orthset((2,1),(-1,2)); assert dot((4,7),(2,1))/5 == 3 and dot((4,7),(-1,2))/5 == 2 and 3*col(2,1)+2*col(-1,2) == col(4,7)
u1,u2,u3 = col(3,1,1), col(-1,2,1), col(-1,-4,7); orthset(u1,u2,u3); y = col(6,1,-8)
assert [dot(y,u)/dot(u,u) for u in (u1,u2,u3)] == [1,-2,-1] and u1-2*u2-u3 == y
assert [dot(u,u) for u in (u1,u2,u3)] == [11,6,66]
a, b = col(Rt(3,5),Rt(4,5)), col(Rt(-4,5),Rt(3,5)); orthset(a,b); assert nrm(a) == nrm(b) == 1
assert dot((10,5),a) == 10 and dot((10,5),b) == -5 and 10*a - 5*b == col(10,5)
# Checkpoint 4
v1,v2,v3 = col(1,-2,1), col(0,1,2), col(-5,-2,1); orthset(v1,v2,v3)
assert dot((2,-7,-1),(-6,-3,9)) == 0 and dot((-6,-3,9),(3,1,-1)) == -30 and dot((2,-7,-1),(3,1,-1)) == 0
orthset((2,-3),(6,4)); y = col(9,-7); assert dot(y,(2,-3))/13 == 3 and dot(y,(6,4))/52 == Rt(1,2) and 3*col(2,-3)+Rt(1,2)*col(6,4) == y
y = col(-3,-7,1); assert [dot(y,u)/dot(u,u) for u in (v1,v2,v3)] == [2,-1,1] and 2*v1-v2+v3 == y
assert [dot(u,u) for u in (v1,v2,v3)] == [6,5,30]
assert [simplify(dot(y,u)/nrm(u)) for u in (v1,v2,v3)] == [2*sqrt(6), -sqrt(5), sqrt(30)]
assert dot(col(6,1,-8),col(6,1,-8)) == 101 == 11 + 4*6 + 66
# Section 5
assert proj((7,6),(4,2)) == col(8,4) and col(7,6)-col(8,4) == col(-1,2) and nrm((-1,2)) == sqrt(5)
yh = proj((0,-10),(4,3)); assert yh == col(Rt(-24,5),Rt(-18,5)) and col(0,-10)-yh == col(Rt(24,5),Rt(-32,5))
assert nrm(yh) == 6 and nrm(col(0,-10)-yh) == 8
uu = col(1,1); assert uu*uu.T/2 == Matrix([[Rt(1,2),Rt(1,2)],[Rt(1,2),Rt(1,2)]])
uu = col(1,2); P = uu*uu.T/5; assert P*col(5,0) == col(1,2) and dot(col(4,-2),uu) == 0
# Checkpoint 5
assert proj((3,1),(1,2)) == col(1,2) and proj((2,6),(7,1)) == col(Rt(14,5),Rt(2,5)) and col(2,6)-col(Rt(14,5),Rt(2,5)) == col(Rt(-4,5),Rt(28,5))
yh = proj((2,3),(4,-7)); assert yh == col(Rt(-4,5),Rt(7,5)) and col(2,3)-yh == col(Rt(14,5),Rt(8,5)); perp(col(2,3)-yh,(4,-7))
yh = proj((-3,9),(1,2)); assert yh == col(3,6) and nrm(col(-3,9)-yh) == 3*sqrt(5)
for uu, P in [((1,-1), Rt(1,2)*Matrix([[1,-1],[-1,1]])), ((3,4), Rt(1,25)*Matrix([[9,12],[12,16]]))]:
    uu = col(*uu); assert uu*uu.T/dot(uu,uu) == P and P*P == P
