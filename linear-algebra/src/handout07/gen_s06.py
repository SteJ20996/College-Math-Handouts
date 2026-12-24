# ---------------- Sections 6-12 ----------------
def projW(y, *us):
    y = Matrix(y); return sum((dot(y, u)/dot(u, u)*Matrix(u) for u in us), zeros(len(y), 1))
def onc(Q):  # orthonormal columns
    assert simplify(Q.T*Q - eye(Q.cols)) == zeros(Q.cols, Q.cols)
def gs(*xs):
    vs = []
    for x in xs:
        v = Matrix(x) - sum((dot(x, w)/dot(w, w)*w for w in vs if dot(w, w) != 0), zeros(len(x), 1))
        vs.append(v)
    return vs
def same_dir(v, w):
    v, w = Matrix(v), Matrix(w); return Matrix.hstack(v, w).rank() == 1 and dot(v, w) > 0
# Section 6
u1, u2, y = col(2,5,-1), col(-2,1,1), col(1,2,3); orthset(u1, u2)
assert dot(y,u1) == 9 and dot(u1,u1) == 30 and dot(y,u2) == 3 and dot(u2,u2) == 6
yh = projW(y, u1, u2); assert yh == col(Rt(-2,5),2,Rt(1,5)) and y-yh == col(Rt(7,5),0,Rt(14,5))
perp(y-yh, u1, u2); assert simplify(nrm(y-yh) - 7*sqrt(5)/5) == 0
u1, u2, y = col(5,-2,1), col(1,2,-1), col(-1,-5,10); orthset(u1, u2)
assert dot(y,u1)/dot(u1,u1) == Rt(1,2) and dot(y,u2)/dot(u2,u2) == Rt(-7,2)
yh = projW(y, u1, u2); assert yh == col(-1,-8,4) and y-yh == col(0,3,6) and nrm(y-yh) == 3*sqrt(5); perp(y-yh, u1, u2)
U = Matrix.hstack(col(1,2,2)/3, col(2,1,-2)/3); onc(U)
P = U*U.T; assert P == Matrix([[5,4,-2],[4,5,2],[-2,2,8]])/9 and P*col(9,0,0) == col(5,4,-2)
assert col(9,0,0)-col(5,4,-2) == col(4,-4,2) and dot(col(4,-4,2), col(1,2,2)) == 0 and dot(col(4,-4,2), col(2,1,-2)) == 0
assert P*P == P and P.T == P
# Checkpoint 6
yh = projW((6,0,3), (1,1,1), (1,-2,1)); assert yh == col(Rt(9,2),0,Rt(9,2)) and col(6,0,3)-yh == col(Rt(3,2),0,Rt(-3,2))
assert dot((6,0,3),(1,1,1))/3 == 3 and dot((6,0,3),(1,-2,1))/6 == Rt(3,2)
orthset(col(1,3,-2), col(5,1,4)); yh = projW((3,-1,7),(1,3,-2),(5,1,4)); assert yh == col(4,-2,6) and col(3,-1,7)-yh == col(-1,1,1)
assert dot((3,-1,7),(1,3,-2))/14 == -1 and dot((3,-1,7),(5,1,4))/42 == 1
orthset(col(1,-2,1), col(1,1,1)); yh = projW((0,-3,6),(1,-2,1),(1,1,1)); assert yh == col(3,-3,3) and nrm(col(0,-3,6)-yh) == 3*sqrt(2)
assert dot((0,-3,6),(1,-2,1))/6 == 2 and dot((0,-3,6),(1,1,1))/3 == 1
U = Matrix.hstack(col(1,1,1,1)/2, col(1,-1,1,-1)/2); onc(U); P = U*U.T
assert P == Matrix([[1,0,1,0],[0,1,0,1],[1,0,1,0],[0,1,0,1]])/2 and P*col(1,2,3,4) == col(2,3,2,3)
perp(col(1,2,3,4)-col(2,3,2,3), U[:,0], U[:,1])
assert proj((0,1,0),(1,0,0)) + proj((0,1,0),(1,1,0)) == col(Rt(1,2),Rt(1,2),0)
# Section 7
U = Matrix([[1/sqrt(2), Rt(2,3)],[1/sqrt(2), Rt(-2,3)],[0, Rt(1,3)]]); onc(U)
x = col(sqrt(2), 3); assert simplify(U*x - col(3,-1,1)) == zeros(3,1) and nrm(x) == sqrt(11) == nrm(col(3,-1,1))
U = Matrix([[1,2,2],[2,1,-2],[2,-2,1]])/3; onc(U); assert U.T == U and U.det() == -1
assert U.T*col(0,3,3) == col(4,-1,-1) and U*col(4,-1,-1) == col(0,3,3) and nrm((0,3,3)) == nrm((4,-1,-1))
th = symbols('theta'); R = Matrix([[cos(th), -sin(th)],[sin(th), cos(th)]]) if False else None
# Checkpoint 7
onc(Matrix([[Rt(3,5),Rt(-4,5)],[Rt(4,5),Rt(3,5)]])); M = Matrix([[1,1],[-1,1]]); assert (M.T*M) == 2*eye(2)
onc(Matrix([[0,0,1],[1,0,0],[0,1,0]]))
U = Matrix.hstack(col(1,1,0)/sqrt(2), col(1,-1,1)/sqrt(3)); onc(U)
assert simplify(U*col(sqrt(2), sqrt(3)) - col(2,0,1)) == zeros(3,1) and nrm(col(sqrt(2),sqrt(3))) == sqrt(5) == nrm(col(2,0,1))
assert simplify(U*U.T) != eye(3) and simplify(U*U.T) == Matrix([[5,1,2],[1,5,-2],[2,-2,2]])/6
U = Matrix([[2,3,6],[3,-6,2],[6,2,-3]])/7; onc(U); assert U.T*col(7,0,7) == col(8,5,3) and nrm((8,5,3)) == nrm((7,0,7))
for ab, d in [((-1,1),1), ((1,-1),-1)]:
    M = Matrix([[1/sqrt(2), ab[0]/sqrt(2)],[1/sqrt(2), ab[1]/sqrt(2)]]); onc(M); assert simplify(M.det()) == d
# Section 8
v = gs((3,6,0),(1,2,2)); assert v[1] == col(0,0,2) and dot((1,2,2),(3,6,0))/45 == Rt(1,3)
assert gs((2,1),(3,4))[1] == col(-1,2) and proj((3,4),(2,1)) == col(4,2)
v = gs((1,1,1,1),(0,1,1,1),(0,0,1,1)); assert v[1] == col(Rt(-3,4),Rt(1,4),Rt(1,4),Rt(1,4)) and v[2] == col(0,Rt(-2,3),Rt(1,3),Rt(1,3))
w2 = col(-3,1,1,1); assert dot((0,0,1,1),(1,1,1,1))/4 == Rt(1,2) and dot((0,0,1,1),w2)/12 == Rt(1,6)
assert col(0,0,1,1) - Rt(1,2)*col(1,1,1,1) - Rt(1,6)*w2 == col(0,Rt(-2,3),Rt(1,3),Rt(1,3)); orthset(col(1,1,1,1), w2, col(0,-2,1,1))
# Checkpoint 8
v = gs((1,1,0),(1,0,1)); assert v[1] == col(Rt(1,2),Rt(-1,2),1)
v = gs((3,4),(2,11)); assert v[1] == col(-4,3) and dot((2,11),(3,4)) == 50
v = gs((1,1,1),(0,1,1),(0,0,1)); assert v[1] == col(Rt(-2,3),Rt(1,3),Rt(1,3)) and v[2] == col(0,Rt(-1,2),Rt(1,2))
assert dot((0,0,1),(-2,1,1))/6 == Rt(1,6)
v = gs((1,1,1,1),(1,3,5,7)); assert v[1] == col(-3,-1,1,3) and dot((1,3,5,7),(1,1,1,1))/4 == 4
v = gs((1,1,0),(2,2,0),(1,0,1)); assert v[1] == zeros(3,1) and v[2] == col(Rt(1,2),Rt(-1,2),1)
# Section 9 QR
def qr_check(A, Q, R):
    A, Q, R = Matrix(A), Matrix(Q), Matrix(R); onc(Q)
    assert simplify(Q*R - A) == zeros(*A.shape) and simplify(Q.T*A - R) == zeros(*R.shape) and R.is_upper
    assert all(simplify(R[i,i]) > 0 for i in range(R.rows))
s5, s3, s6 = sqrt(5), sqrt(3), sqrt(6)
qr_check([[3,1],[6,2],[0,2]], [[1/s5,0],[2/s5,0],[0,1]], [[3*s5, s5],[0,2]])
qr_check([[1,0,0],[1,1,0],[1,1,1],[1,1,1]],
         [[Rt(1,2), -s3/2, 0],[Rt(1,2), s3/6, -s6/3],[Rt(1,2), s3/6, s6/6],[Rt(1,2), s3/6, s6/6]],
         [[2, Rt(3,2), 1],[0, s3/2, s3/3],[0, 0, s6/3]])
assert simplify(-3/sqrt(12) + s3/2) == 0 and simplify(1/sqrt(12) - s3/6) == 0 and simplify(-2/s6 + s6/3) == 0
# Checkpoint 9
qr_check([[3,2],[4,11]], [[Rt(3,5),Rt(-4,5)],[Rt(4,5),Rt(3,5)]], [[5,10],[0,5]])
s2 = sqrt(2)
qr_check([[1,1],[1,0],[0,1]], [[1/s2, 1/s6],[1/s2, -1/s6],[0, 2/s6]], [[s2, s2/2],[0, s6/2]])
qr_check([[1,1],[1,3],[1,5],[1,7]], [[Rt(1,2), -3/(2*s5)],[Rt(1,2), -1/(2*s5)],[Rt(1,2), 1/(2*s5)],[Rt(1,2), 3/(2*s5)]], [[2,8],[0,2*s5]])
assert simplify(Matrix([[1,1],[1,3],[1,5],[1,7]]).T*Matrix([[1,1],[1,3],[1,5],[1,7]]) - Matrix([[2,8],[0,2*s5]]).T*Matrix([[2,8],[0,2*s5]])) == zeros(2,2)
# Section 10 least squares
def ls(A, b, xh):
    A, b, xh = Matrix(A), Matrix(b), Matrix(xh)
    assert A.T*A*xh == A.T*b; perp(b - A*xh, *[A[:,j] for j in range(A.cols)])
    return A.T*A, A.T*b, A*xh, b - A*xh
AtA, Atb, bh, r = ls([[4,0],[0,2],[1,1]], (2,0,11), (1,2))
assert AtA == Matrix([[17,1],[1,5]]) and Atb == col(19,11) and bh == col(4,4,3) and r == col(-2,-4,8) and nrm(r) == 2*sqrt(21) == sqrt(84)
red("ex10_1", Matrix([[17,1,19],[1,5,11]]), groups=[[("swap",1,2)],[("add",2,1,-17)],[("scale",2,Rt(-1,84))],[("add",1,2,-5)]])
assert OUT["ex10_1"] == Matrix([[1,0,1],[0,1,2]])
A = Matrix([[1,2],[1,2],[0,0]]); b = col(1,3,4); assert A.T*A == Matrix([[2,4],[4,8]]) and A.T*b == col(4,8)
t = symbols('t'); xh = col(2-2*t, t); assert expand(A.T*A*xh - A.T*b) == zeros(2,1) and expand(A*xh) == col(2,2,0); perp(b - col(2,2,0), (1,1,0))
red("ex10_2", Matrix([[2,4,4],[4,8,8]]), groups=[[("scale",1,Rt(1,2))],[("add",2,1,-4)]])
AtA, Atb, bh, r = ls([[3,1],[6,2],[0,2]], (10,10,6), (1,3)); assert r == col(4,-2,0) and bh == col(6,12,6)
Q = Matrix([[1/s5,0],[2/s5,0],[0,1]]); assert simplify(Q.T*col(10,10,6) - col(6*s5, 6)) == zeros(2,1)
# Checkpoint 10
AtA, Atb, bh, r = ls([[1,1],[1,-1],[1,0]], (3,1,-1), (1,1)); assert AtA == diag(3,2) and Atb == col(3,2) and bh == col(2,0,1) and r == col(1,1,-2)
AtA, Atb, bh, r = ls([[1,3],[1,-1],[1,1]], (5,1,0), (1,1)); assert AtA == Matrix([[3,3],[3,11]]) and Atb == col(6,14) and bh == col(4,0,2) and r == col(1,1,-2)
red("a10_2", Matrix([[3,3,6],[3,11,14]]), groups=[[("add",2,1,-1)],[("scale",1,Rt(1,3)),("scale",2,Rt(1,8))],[("add",1,2,-1)]])
A = Matrix([[1,1,0],[1,1,0],[1,0,1],[1,0,1]]); b = col(1,3,8,2)
assert A.T*A == Matrix([[4,2,2],[2,2,0],[2,0,2]]) and A.T*b == col(14,4,10)
xh = col(5-t, t-3, t); assert expand(A.T*A*xh - A.T*b) == zeros(3,1) and expand(A*xh) == col(2,2,5,5); perp(b-col(2,2,5,5), *[A[:,j] for j in range(3)])
red("a10_3", Matrix([[4,2,2,14],[2,2,0,4],[2,0,2,10]]))
AtA, Atb, bh, r = ls([[1,1],[1,0],[0,1]], (1,2,3), (Rt(2,3),Rt(5,3))); assert AtA == Matrix([[2,1],[1,2]]) and Atb == col(3,4)
assert bh == col(Rt(7,3),Rt(2,3),Rt(5,3)) and r == col(Rt(-4,3),Rt(4,3),Rt(4,3))
Q = Matrix([[1/s2, 1/s6],[1/s2, -1/s6],[0, 2/s6]]); assert simplify(Q.T*col(1,2,3) - col(3/s2, 5/s6)) == zeros(2,1)
assert simplify((5/s6)/(s6/2) - Rt(5,3)) == 0
# Section 11 data fitting
def fitline(xs, ys, beta):
    X = Matrix([[1, x] for x in xs]); y = Matrix(ys); beta = Matrix(beta)
    assert X.T*X*beta == X.T*y; return X.T*X, X.T*y, y - X*beta
XtX, Xty, r = fitline([0,1,2,3], [1,3,4,4], (Rt(3,2),1))
assert XtX == Matrix([[4,6],[6,14]]) and Xty == col(12,23) and r == col(Rt(-1,2),Rt(1,2),Rt(1,2),Rt(-1,2)) and dot(r,r) == 1
red("ex11_1", Matrix([[4,6,12],[6,14,23]]), groups=[[("scale",1,Rt(1,4))],[("add",2,1,-6)],[("scale",2,Rt(1,5))],[("add",1,2,Rt(-3,2))]])
X = Matrix([[1,x,x**2] for x in [-1,0,1,2]]); yv = col(0,1,3,1); beta = col(Rt(7,4),Rt(5,4),Rt(-3,4))
assert X.T*X == Matrix([[4,2,6],[2,6,8],[6,8,18]]) and X.T*yv == col(5,5,7) and X.T*X*beta == X.T*yv
assert yv - X*beta == col(Rt(1,4),Rt(-3,4),Rt(3,4),Rt(-1,4))
red("ex11_2", Matrix([[4,2,6,5],[2,6,8,5],[6,8,18,7]]), backward=False, groups=[[("swap",1,2)],[("add",2,1,-2),("add",3,1,-3)],[("add",3,2,-1)]])
assert OUT["ex11_2"] == Matrix([[2,6,8,5],[0,-10,-10,-5],[0,0,4,-3]])
b2=Rt(-3,4); b1=(-5+10*b2)/(-10); b0=(5-6*b1-8*b2)/2; assert (b0,b1,b2)==(Rt(7,4),Rt(5,4),Rt(-3,4))
# Checkpoint 11
XtX, Xty, r = fitline([1,2,4,5], [0,1,2,3], (Rt(-3,5),Rt(7,10))); assert XtX == Matrix([[4,12],[12,46]]) and Xty == col(6,25)
XtX, Xty, r = fitline([-2,-1,0,1,2], [1,1,2,3,3], (2,Rt(3,5))); assert XtX == diag(5,10) and Xty == col(10,6)
assert r == col(Rt(1,5),Rt(-2,5),0,Rt(2,5),Rt(-1,5))
XtX, Xty, r = fitline([2,3,5,6], [3,2,1,0], (Rt(43,10),Rt(-7,10))); assert XtX == Matrix([[4,16],[16,74]]) and Xty == col(6,17)
X = Matrix([[1,x,x**2] for x in [-1,0,1,2]]); yv = col(0,0,2,1); beta = col(Rt(3,4),Rt(3,4),Rt(-1,4))
assert X.T*yv == col(3,4,6) and X.T*X*beta == X.T*yv and yv - X*beta == col(Rt(1,4),Rt(-3,4),Rt(3,4),Rt(-1,4))
# Section 12 inner products
ev = lambda p, q: sum(p.subs(t, s)*q.subs(t, s) for s in (-1, 0, 1))
one = Integer(1)
assert ev(t, t**2) == 0 and ev(one, one) == 3 and ev(t, t) == 2 and ev(t**2, t**2) == 2
assert ev(t, one) == 0 and ev(t**2, one) == 2 and ev(t**2, t) == 0
v3 = t**2 - Rt(2,3); assert ev(v3, one) == 0 and ev(v3, t) == 0
ip = lambda f, g: integrate(f*g, (t, 0, 1))
assert ip(one, t) == Rt(1,2) and sqrt(ip(t, t)) == 1/sqrt(3) and acos(ip(one,t)/sqrt(ip(t,t))) == pi/6
# Checkpoint 12
assert ev(1+t, t**2) == 2 and ev(1+t, 1+t) == 5 and ev(1-t, 1+t) == 1 and ev(t**2 - Rt(2,3), t**2 - Rt(2,3)) == Rt(2,3)
assert sqrt(ev(1+t,1+t)) == sqrt(5) and sqrt(Rt(2,3)) == sqrt(6)/3
assert ip(t, t**2) == Rt(1,4) and sqrt(ip(t**2,t**2)) == 1/sqrt(5) and ip(t - Rt(1,2), one) == 0
ipm = lambda f, g: integrate(f*g, (t, -1, 1))
assert ipm(t**2, one)/ipm(one, one) == Rt(1,3) and ipm(t**2, t) == 0 and ipm(t, one) == 0
assert ipm(t**2 - Rt(1,3), one) == 0 and ipm(t**2 - Rt(1,3), t) == 0
assert ipm(t, t) == Rt(2,3) and ipm(one,one) == 2
