# Answer displays and checks for every stated number in the answers (executed from gen.py).
from sympy import sqrt, I as iu, atan, pi, N, ones
def col(*v): return Matrix(v)
def chk(A, v, l): A = Matrix(A); v = Matrix(v); assert A*v == l*v, (A, v, l)
# ---------- Checkpoint 1
A = Matrix([[1,2],[3,2]]); chk(A,(2,3),4); chk(A,(1,-1),-1); assert A*col(1,1) == col(3,5)
A = Matrix([[1,2],[4,3]]); eshow("a1_2a", A, 5, [[1,2]], backward=False, groups=[[("add",2,1,1),("scale",1,Rt(-1,2))]])
assert OUT["a1_2a"] == Matrix([[2,-1,0],[0,0,0]])
R = red("a1_2b", wz(A-3*eye(2)), backward=False, groups=[[("add",2,1,2)]]); assert (A-3*eye(2)).det() == -8
assert R == Matrix([[-2,2,0],[0,4,0]])
A = Matrix([[2,0,0],[-3,2,3],[-3,0,5]]); chk(A,(1,1,1),2)
eshow("a1_4", A, 5, [[0,1,1]], groups=[[("add",2,1,-1),("add",3,1,-1)],[("scale",1,Rt(-1,3)),("scale",2,Rt(-1,3))]])
# ---------- Checkpoint 2
A = Matrix([[7,4],[-3,-1]])
eshow("a2_1a", A, 1, [[2,-3]], backward=False, groups=[[("scale",1,Rt(1,2)),("add",2,1,1)]])
assert OUT["a2_1a"] == Matrix([[3,2,0],[0,0,0]])
eshow("a2_1b", A, 5, [[2,-1]], groups=[[("scale",1,Rt(1,2)),("add",2,1,3)]])
assert Matrix([[4,0,0],[1,-2,0],[7,3,0]]).det() == 0 and Matrix([[5,1,3],[0,5,-2],[0,0,1]]).det() == 25
A = Matrix([[2,0,0],[-3,2,3],[-3,0,5]])
eshow("a2_3", A, 2, [[0,1,0],[1,0,1]], groups=[[("swap",1,2),("add",3,1,-1),("scale",1,Rt(-1,3))]])
J = ones(3,3); assert J*col(1,1,1) == 3*col(1,1,1) and J.rank() == 1
assert (J+2*eye(3)).eigenvals() == {5:1, 2:2}
# ---------- Checkpoint 3
A = Matrix([[5,-3],[-4,4]]); assert expand((A-lam*eye(2)).det()) == lam**2-9*lam+8
chk(A,(3,4),1); chk(A,(1,-1),8)
assert expand(Matrix([[3-lam,-2],[1,-lam]]).det()) == lam**2-3*lam+2
assert expand(Matrix([[1-lam,-1],[1,1-lam]]).det()) == lam**2-2*lam+2
A = Matrix([[3,0,0],[1,2,1],[-1,1,2]]); assert factor((A-lam*eye(3)).det()) == factor(-(lam-3)**2*(lam-1))
h = symbols('h'); assert set(Matrix([[1,h],[1,1]]).eigenvals()) == {1-sqrt(h), 1+sqrt(h)}
A = Matrix([[1,1],[0,2]]); chk(A,(1,0),1); chk(A.T,(1,-1),1); assert (A.T-eye(2)).rank() == 1
# ---------- Checkpoint 4
A = Matrix([[1,2],[0,3]]); P = Matrix([[2,1],[1,1]]); assert P.inv() == Matrix([[1,-1],[-1,2]])
assert A*P == Matrix([[4,3],[3,3]]) and P.inv()*A*P == Matrix([[1,0],[2,3]])
B = Matrix([[3,0],[1,2]]); chk(B,(0,1),2); chk(B,(1,1),3); assert Matrix([[1,-1],[0,1]])*col(1,1) == col(0,1) and Matrix([[1,-1],[0,1]])*col(2,1) == col(1,1)
assert set(Matrix([[2,1],[1,2]]).eigenvals()) == {1,3}
# ---------- Checkpoint 5
A = Matrix([[2,3],[4,1]])
eshow("a5_1a", A, 5, [[1,1]], groups=[[("scale",1,Rt(-1,3)),("add",2,1,-4)]])
eshow("a5_1b", A, -2, [[3,-4]], backward=False, groups=[[("add",2,1,-1)]])
P = Matrix([[1,3],[1,-4]]); assert A*P == P*diag(5,-2) == Matrix([[5,-6],[5,8]])
A = Matrix([[7,4],[-3,-1]]); P = Matrix([[2,2],[-3,-1]]); assert A*P == P*diag(1,5) == Matrix([[2,10],[-3,-5]])
assert Matrix([[3,1,4],[0,-1,5],[0,0,2]]).is_diagonalizable() and not Matrix([[2,1],[0,2]]).is_diagonalizable()
A = Matrix([[2,0,0],[-3,2,3],[-3,0,5]]); P = Matrix([[0,1,0],[1,0,1],[0,1,1]])
assert factor((A-lam*eye(3)).det()) == factor(-(lam-2)**2*(lam-5)) and A*P == P*diag(2,2,5) and P.det() == -1
P = Matrix([[1,-2],[2,1]]); assert P*diag(1,-1)*P.inv() == Rt(1,5)*Matrix([[-3,4],[4,3]]) and P*diag(1,-1) == Matrix([[1,2],[2,-1]])
P = Matrix([[1,-3],[3,1]]); Ap = P*diag(1,0)*P.inv(); assert Ap == Rt(1,10)*Matrix([[1,3],[3,9]]) and Ap**2 == Ap and P*diag(1,0) == Matrix([[1,0],[3,0]])
# ---------- Checkpoint 6
assert (Matrix([[3,1],[0,3]])-3*eye(2)).rank() == 1
A = Matrix([[3,0,0],[1,2,1],[-1,1,2]])
eshow("a6_2a", A, 3, [[1,1,0],[-1,0,1]], groups=[[("swap",1,2),("add",3,1,1)]])
eshow("a6_2b", A, 1, [[0,1,-1]], groups=[[("swap",1,2),("add",2,1,-2),("add",3,1,1)],[("scale",2,Rt(-1,2)),("add",3,2,-2),("add",1,2,-1)]])
P = Matrix([[1,-1,0],[1,0,1],[0,1,-1]]); assert A*P == P*diag(3,3,1) and P.det() != 0
A = Matrix([[4,0,0],[1,4,0],[0,0,5]]); assert (A-4*eye(3)).rank() == 2 and not A.is_diagonalizable()
assert not Matrix([[2,1],[0,2]]).is_diagonalizable() and Matrix([[1,5],[0,2]]).is_diagonalizable()
# ---------- Checkpoint 7
A = Matrix([[1,1],[0,2]]); chk(A,(1,0),1); chk(A,(1,1),2); P = Matrix([[1,1],[0,1]]); assert P.inv() == Matrix([[1,-1],[0,1]])
for kk in range(1,8): assert A**kk == Matrix([[1,2**kk-1],[0,2**kk]])
A = Matrix([[2,3],[4,1]]); P = Matrix([[1,3],[1,-4]]); assert P.inv() == Rt(1,7)*Matrix([[4,3],[1,-1]])
assert P*diag(125,-8) == Matrix([[125,-24],[125,32]]) and A**3 == Matrix([[68,57],[76,49]]) and A**2 == Matrix([[16,9],[12,13]])
assert P*diag(125,-8)*P.inv() == A**3
Rf = Rt(1,5)*Matrix([[-3,4],[4,3]]); assert Rf**100 == eye(2)
x0 = col(4,-3); assert x0 == col(1,1) + col(3,-4)
for kk in range(6): assert A**kk*x0 == 5**kk*col(1,1) + (-2)**kk*col(3,-4)
# ---------- Checkpoint 8
A = Matrix([[4,-2],[1,1]]); P = Matrix([[1,1],[1,0]]); assert P.inv() == Matrix([[0,1],[1,-1]]) and A*P == Matrix([[2,4],[2,1]])
assert P.inv()*A*P == Matrix([[2,1],[0,3]]) and A*col(1,0) == col(4,1) == col(1,1) + 3*col(1,0)
P = Matrix([[1,1],[-1,1]]); assert P*diag(1,0)*P.inv() == Rt(1,2)*Matrix([[1,-1],[-1,1]])
t = symbols('t'); TB = Matrix([[1,1,1],[0,1,2],[0,0,1]])
assert expand((t+1)**2) == 1 + 2*t + t**2 and (TB-eye(3)).rank() == 2
E = lambda i,j: Matrix(2,2,lambda r,c: 1 if (r,c)==(i,j) else 0)
for X,l in [(E(0,0),1),(E(1,1),1),(E(0,1)+E(1,0),1),(E(0,1)-E(1,0),-1)]: assert X.T == l*X
# ---------- Checkpoint 9
assert expand((2+3*iu)*(1-iu)) == 5+iu and sqrt(3**2+4**2) == 5
assert set(Matrix([[0,-1],[1,0]]).eigenvals()) == {iu,-iu}
assert set(Matrix([[sqrt(3),-1],[1,sqrt(3)]]).eigenvals()) == {sqrt(3)+iu, sqrt(3)-iu}
A = Matrix([[1,-2],[1,3]]); assert set(A.eigenvals()) == {2+iu, 2-iu}
v = Matrix([-1-iu,1]); assert expand(A*v - (2-iu)*v) == zeros(2,1)
P = Matrix([[-1,-1],[1,0]]); C = Matrix([[2,-1],[1,2]]); assert A*P == P*C == Matrix([[-3,-1],[2,-1]])
M = Matrix([[Rt(4,5),Rt(-3,5)],[Rt(3,5),Rt(4,5)]]); assert set(M.eigenvals()) == {Rt(4,5)+Rt(3,5)*iu, Rt(4,5)-Rt(3,5)*iu}
# ---------- Checkpoint 10
A = Matrix([[Rt(2,5),Rt(3,10)],[Rt(-1,5),Rt(11,10)]]); chk(A,(1,2),1); chk(A,(3,1),Rt(1,2))
assert col(5,5) == 2*col(1,2) + col(3,1)
for kk in range(6): assert A**kk*col(5,5) == 2*col(1,2) + Rt(1,2)**kk*col(3,1)
A = Matrix([[Rt(5,4),Rt(3,4)],[Rt(3,4),Rt(5,4)]]); chk(A,(1,1),2); chk(A,(1,-1),Rt(1,2))
A = Matrix([[Rt(1,2),Rt(-1,2)],[Rt(1,2),Rt(1,2)]]); assert set(A.eigenvals()) == {Rt(1,2)+iu/2, Rt(1,2)-iu/2}
assert set(Matrix([[Rt(3,5),Rt(-4,5)],[Rt(4,5),Rt(3,5)]]).eigenvals()) == {Rt(3,5)+Rt(4,5)*iu, Rt(3,5)-Rt(4,5)*iu}
# ---------- Checkpoint 11
M = Matrix([[Rt(3,5),Rt(3,10)],[Rt(2,5),Rt(7,10)]]); chk(M,(3,4),1)
M = Matrix([[Rt(4,5),Rt(2,5)],[Rt(1,5),Rt(3,5)]]); x1 = M*col(1,0); assert x1 == col(Rt(4,5),Rt(1,5))
assert M*x1 == col(Rt(18,25),Rt(7,25)) and M*col(2,1) == col(2,1)
M = Matrix([[7,1,1],[1,9,0],[2,0,9]])/10; chk(M,(1,1,2),1)
R = red("a11_4", wz(10*(M-eye(3))), backward=False, groups=[[("swap",1,2),("add",2,1,3),("add",3,1,-2)],[("add",3,2,1)]])
assert R[:, :3] == Matrix([[1,-1,0],[0,-2,1],[0,0,0]])
a, b = symbols('a b', positive=True); M = Matrix([[1-a,b],[a,1-b]])
assert expand(M*col(b,a) - col(b,a)) == zeros(2,1) and expand(M*col(1,-1) - (1-a-b)*col(1,-1)) == zeros(2,1)
# ---------- Mixed review
A = Matrix([[2,1],[1,2]]); chk(A,(1,-1),1); chk(A,(1,1),3); assert A*col(1,2) == col(4,5)
assert Matrix([[3,0,0],[5,-1,0],[2,7,3]]).det() == -9
A = Matrix([[6,-2],[2,1]]); assert expand((A-lam*eye(2)).det()) == lam**2-7*lam+10; chk(A,(1,2),2); chk(A,(2,1),5)
A = Matrix([[1,3],[3,1]]); P = Matrix([[1,1],[1,-1]]); assert expand((A-lam*eye(2)).det()) == lam**2-2*lam-8
assert P.inv() == Rt(1,2)*Matrix([[1,1],[1,-1]]) and A*P == P*diag(4,-2) == Matrix([[4,-2],[4,2]])
for kk in range(1,8): assert A**kk == Rt(1,2)*Matrix([[4**kk+(-2)**kk, 4**kk-(-2)**kk],[4**kk-(-2)**kk, 4**kk+(-2)**kk]])
assert A**2 == Matrix([[10,6],[6,10]]) and A**3 == Matrix([[28,36],[36,28]])
A = Matrix([[1,1,1],[0,2,1],[0,0,1]])
eshow("aM_7a", A, 1, [[1,0,0],[0,-1,1]], groups=[[("add",2,1,-1)]])
eshow("aM_7b", A, 2, [[1,1,0]], groups=[[("add",3,2,1),("scale",1,-1)],[("add",1,2,1)]])
P = Matrix([[1,0,1],[0,-1,1],[0,1,0]]); assert A*P == P*diag(1,1,2) and P.det() != 0
A = Matrix([[5,-2],[1,3]]); v = Matrix([1-iu,1]); assert expand(A*v-(4-iu)*v) == zeros(2,1)
P = Matrix([[1,-1],[1,0]]); C = Matrix([[4,-1],[1,4]]); assert A*P == P*C
assert abs(N(atan(Rt(1,4))*180/pi) - 14.04) < 0.01
M = Matrix([[Rt(9,10),Rt(3,10)],[Rt(1,10),Rt(7,10)]]); chk(M,(3,1),1)
A = Matrix([[Rt(4,5),Rt(2,5)],[Rt(-1,10),Rt(13,10)]]); chk(A,(1,1),Rt(6,5)); chk(A,(4,1),Rt(9,10))
for kk in range(6): assert A**kk*col(5,2) == Rt(6,5)**kk*col(1,1) + Rt(9,10)**kk*col(4,1)
A = Matrix([[1,6],[5,2]]); chk(A,(1,1),7); chk(A,(6,-5),-4)
P = Matrix([[1,1],[1,-1]]); A = P*diag(3,1)*P.inv(); assert A == Matrix([[2,1],[1,2]]) and P*diag(3,1) == Matrix([[3,1],[3,-1]])
assert A**10*col(2,0) == col(59050,59048) and 3**10 == 59049
assert (Matrix([[0,1],[0,0]])+Matrix([[0,0],[1,0]])).eigenvals() == {1:1,-1:1}
print("answer checks passed")
