# ---------------- Answers 6-12 extras and Mixed review ----------------
U = Matrix.hstack(col(1,1,0)/sqrt(2), col(1,-1,1)/sqrt(3))
# 7.4 reflection line at 22.5 degrees
M = Matrix([[1/sqrt(2), 1/sqrt(2)],[1/sqrt(2), -1/sqrt(2)]]); assert simplify(M*col(cos(pi/8), sin(pi/8)) - col(cos(pi/8), sin(pi/8))) == zeros(2,1)
# 9: Q columns lengths
assert nrm((-3,-1,1,3)) == 2*sqrt(5)
# 10.4 back substitution
assert simplify(sqrt(2)*Rt(2,3) + sqrt(2)/2*Rt(5,3) - 3/sqrt(2)) == 0
# 10.5(b) for Example 10.1
assert nrm((2,0,11))**2 == 125 == nrm((4,4,3))**2 + 84
# 11.1 residuals
X = Matrix([[1,x] for x in [1,2,4,5]]); r = col(0,1,2,3) - X*col(Rt(-3,5),Rt(7,10)); assert r == col(Rt(-1,10),Rt(1,5),Rt(-1,5),Rt(1,10)) and sum(r) == 0
assert Matrix([[4,12],[12,46]]).inv() == Matrix([[46,-12],[-12,4]])/40
assert Matrix([[4,16],[16,74]]).inv() == Matrix([[74,-16],[-16,4]])/40 and Rt(43,10) - Rt(7,10)*4 == Rt(3,2)
X = Matrix([[1,x] for x in [2,3,5,6]]); r = col(3,2,1,0) - X*col(Rt(43,10),Rt(-7,10)); assert sum(r) == 0
# 12.4 extra
# Mixed review
assert dot((1,-2,2),(3,0,4)) == 11 and nrm((1,-2,2)) == 3 and nrm((3,0,4)) == 5
assert dot((1,2,-1,0),(3,-1,1,5)) == 0 and col(-6,8)/nrm((-6,8)) == col(Rt(-3,5),Rt(4,5))
assert proj((5,5),(3,1)) == col(6,2) and col(5,5)-col(6,2) == col(-1,3)
nulbasis(Matrix([[1,0,2,1],[0,1,-1,1]]), [(-2,1,1,0),(-1,-1,0,1)])
b1,b2,b3 = col(1,1,1), col(1,-1,0), col(1,1,-2); orthset(b1,b2,b3); y = col(4,2,6)
assert [dot(y,u)/dot(u,u) for u in (b1,b2,b3)] == [4,1,-1] and 4*b1+b2-b3 == y
yh = projW((3,1,5,-1),(1,0,1,0),(0,1,0,1)); assert yh == col(4,0,4,0) and nrm(col(3,1,5,-1)-yh) == 2
U = Matrix([[1,1],[-1,1]])/sqrt(2); onc(U); assert simplify(U.det()) == 1
assert simplify(U - Matrix([[cos(-pi/4), -sin(-pi/4)],[sin(-pi/4), cos(-pi/4)]])) == zeros(2,2)
v = gs((1,0,1),(2,1,0)); assert v[1] == col(1,1,-1)
qr_check([[1,2],[0,1],[1,0]], [[1/s2, 1/s3],[0, 1/s3],[1/s2, -1/s3]], [[s2, s2],[0, s3]])
AtA, Atb, bh, r = ls([[1,2],[0,1],[1,0]], (3,3,3), (2,1)); assert AtA == Matrix([[2,2],[2,5]]) and Atb == col(6,9) and bh == col(4,1,2) and r == col(-1,2,1)
Q = Matrix([[1/s2, 1/s3],[0, 1/s3],[1/s2, -1/s3]]); assert simplify(Q.T*col(3,3,3) - col(3*s2, s3)) == zeros(2,1)
XtX, Xty, r = fitline([1,2,3], [2,3,7], (-1,Rt(5,2))); assert XtX == Matrix([[3,6],[6,14]]) and Xty == col(12,29) and r == col(Rt(1,2),-1,Rt(1,2))
n = col(1,1,1); P = eye(3) - n*n.T/3; assert P == Matrix([[2,-1,-1],[-1,2,-1],[-1,-1,2]])/3 and P*col(3,0,0) == col(2,-1,-1)
pp = t**2 + t; assert ev(pp, one)/ev(one, one) == Rt(2,3) and ev(pp, t)/ev(t, t) == 1
e = pp - (Rt(2,3) + t); assert ev(e, one) == 0 and ev(e, t) == 0
A = col(1,2,2); P = A*(A.T*A).inv()*A.T; assert P == A*A.T/9 and P*P == P
