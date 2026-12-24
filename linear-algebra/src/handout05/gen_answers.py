# Answer displays (executed from gen.py); every stated number is checked here.
def cols(*vs): return Matrix([list(v) for v in vs]).T
def nb(A, expect):
    A = Matrix(A)
    for v in expect: assert A*Matrix(v) == zeros(A.rows, 1), (A, v)
    assert len(expect) == A.cols - A.rank()

# Checkpoint 3
assert Matrix([[2,1,-1],[1,-1,4]])*Matrix([1,-3,-1]) == zeros(2,1)
assert Matrix([[2,1,-1],[1,-1,4]])*Matrix([1,1,1]) == Matrix([2,4])
A = [[1,3,-2,4],[0,0,1,-3]]; red("a3_2", wz(A)); nb(A, [[-3,1,0,0],[2,0,3,1]])
A = [[1,2,1,0],[2,4,3,1],[-1,-2,1,2]]; R = red("a3_3", wz(A))
assert R[:, :4] == Matrix([[1,2,0,-1],[0,0,1,1],[0,0,0,0]]); nb(A, [[-2,1,0,0],[1,0,-1,1]])
nb([[1,1,1]], [[-1,1,0],[-1,0,1]])
A = [[1,1,1],[1,-1,0]]; red("a3_4b", wz(A), backward=False, groups=[[("add",2,1,-1)]]); nb(A, [[1,1,-2]])
A = [[1,-1,2,0],[2,-2,3,-1]]; R = red("a3_5", wz(A)); nb(A, [[1,1,0,0],[2,0,-1,1]])
assert R[:, :4] == Matrix([[1,-1,0,-2],[0,0,1,1]])

# Checkpoint 4
A = Matrix([[1,2,-1],[2,5,0],[3,7,-1]])
R = red("a4_2", Matrix.hstack(A, Matrix([1,3,4]), Matrix([1,3,5])), aug=3, backward=False)
assert R == Matrix([[1,2,-1,1,1],[0,1,2,1,1],[0,0,0,0,1]])
assert A*Matrix([-1,1,0]) == Matrix([1,3,4])
A = Matrix([[1,-2,3],[2,-4,6]]); assert A*Matrix([2,1,0]) == zeros(2,1)

# Checkpoint 5
A = [[1,2,0,-1],[2,4,1,1],[3,6,1,0]]; R = red("a5_4", wz(A)); nb(A, [[-2,1,0,0],[1,0,-3,1]])
assert Matrix(A).rank() == 2

# Checkpoint 6
M = cols([1,2,-1],[0,1,3],[2,5,1]); R = red("a6_2", M, aug=False)
assert M.rank() == 2 and Matrix([2,5,1]) == 2*Matrix([1,2,-1]) + Matrix([0,1,3])
assert cols([1,1,0],[0,1,1],[1,0,1]).det() == 2

# Checkpoint 7
A = Matrix([[1,-2,1,3],[2,-4,3,4],[3,-6,5,5]])
assert A.rref()[0] == Matrix([[1,-2,0,5],[0,0,1,-2],[0,0,0,0]]); nb(A, [[2,1,0,0],[-5,0,2,1]])
A = [[1,2,0,3],[-1,-2,1,1],[2,4,1,10]]; R = red("a7_2", A, aug=False)
assert R == Matrix([[1,2,0,3],[0,0,1,4],[0,0,0,0]]); nb(A, [[-2,1,0,0],[-3,0,-4,1]])
V = [Matrix(v) for v in ([1,2,-1],[0,1,1],[2,3,-3],[1,4,1])]
R = red("a7_3", Matrix.hstack(*V), aug=False)
assert R == Matrix([[1,0,2,1],[0,1,-1,2],[0,0,0,0]])
assert V[2] == 2*V[0] - V[1] and V[3] == V[0] + 2*V[1]
P = [Matrix(v) for v in ([1,1,0],[2,2,0],[0,1,-1],[1,3,-2])]
R = red("a7_5", Matrix.hstack(*P), aug=False)
assert R == Matrix([[1,2,0,1],[0,0,1,2],[0,0,0,0]]) and P[3] == P[0] + 2*P[2]

# Checkpoint 8
assert 3*Matrix([1,1]) - 2*Matrix([1,-1]) == Matrix([1,5])
assert 3*Matrix([1,1]) + 2*Matrix([1,-1]) == Matrix([5,1])
R = red("a8_3", Matrix([[1,2,0,5],[0,1,1,1],[1,0,1,0]]))
assert R[:, 3] == Matrix([1,2,-1])
R = red("a8_4", Matrix([[1,1,1,3],[0,1,1,1],[0,0,1,-1]]))
assert R[:, 3] == Matrix([2,2,-1])
M = cols([1,2,0],[3,-1,1],[5,3,1]); R = red("a8_5", M, aug=False)
assert R == Matrix([[1,0,2],[0,1,1],[0,0,0]])

# Checkpoint 9
M = cols([1,2,0],[-3,-6,1],[1,2,1]); R = red("a9_2", M, aug=False)
assert R == Matrix([[1,0,4],[0,1,1],[0,0,0]])

# Checkpoint 10
A = [[1,2,1],[2,4,3],[3,6,4],[1,2,0]]; R = red("a10_2", A, aug=False)
assert R == Matrix([[1,2,0],[0,0,1],[0,0,0],[0,0,0]])

# Checkpoint 11
A = [[1,-1,2],[2,1,1],[0,3,-3]]; R = red("a11_2", A, aug=False)
assert R == Matrix([[1,0,1],[0,1,-1],[0,0,0]]) and Matrix(A).det() == 0
N = Matrix([[0,1],[0,0]]); assert N*N == zeros(2,2)

# Checkpoint 12
P = Matrix([[2,1],[-1,3]]); assert P*Matrix([1,-1]) == Matrix([1,-4])
Pc, Pb = cols([1,2],[1,1]), cols([3,1],[5,2])
R = red("a12_2", Matrix.hstack(Pc, Pb), aug=2); P = R[:, 2:]
assert P == Matrix([[-2,-3],[5,8]]) and P.inv() == Matrix([[-8,-3],[5,2]])
assert P*Matrix([1,1]) == Matrix([-5,13]) and Pc*Matrix([-5,13]) == Pb*Matrix([1,1]) == Matrix([8,3])
P = Matrix([[3,1],[5,2]]); assert P.inv() == Matrix([[2,-1],[-5,3]]) and P.inv()*Matrix([4,7]) == Matrix([1,1])
P = Matrix([[1,-1,0],[0,1,-1],[0,0,1]]); assert P*Matrix([3,1,-1]) == Matrix([2,2,-1])
assert cols([1,0,0],[1,1,0],[1,1,1])*P == eye(3)

# Checkpoint 13
A = [[1,0,-1,0],[4,0,0,-2],[0,2,-2,-1]]; R = red("a13_1", A, aug=False, backward=False, groups=[[("add",2,1,-4)],[("swap",2,3)],[("scale",3,Rt(1,2))]])
assert R == Matrix([[1,0,-1,0],[0,2,-2,-1],[0,0,2,-1]]); nb(A, [[1,2,1,2]])
A = [[1,0,-1,-1],[0,2,-1,-2]]; nb(A, [[2,1,2,0],[1,1,0,1]])
A = [[1,-1,0,0,0],[0,1,-1,0,1],[0,0,1,-1,0],[-1,0,0,1,-1]]; R = red("a13_3", A, aug=False)
assert R == Matrix([[1,0,0,-1,1],[0,1,0,-1,1],[0,0,1,-1,0],[0,0,0,0,0]]); nb(A, [[1,1,1,1,0],[-1,-1,0,0,1]])
assert Matrix(A)*Matrix([0,0,1,1,1]) == zeros(4,1)
from sympy import symbols, expand
t = symbols('t')
assert expand(7 + 7*(t-2) + 2*(t-2)**2) == expand(1 - t + 2*t**2)
assert expand(6 + 5*(t-1) + (t-1)**2) == expand(2 + 3*t + t**2)

# Mixed review
A = Matrix([[2,3,1],[1,1,0]]); assert A*Matrix([1,-1,1]) == zeros(2,1) and A*Matrix([1,1,0]) == Matrix([5,2])
Pb = cols([1,2],[3,7]); assert Pb*Matrix([2,-1]) == Matrix([-1,-3]) and Pb.inv()*Matrix([1,0]) == Matrix([7,-2])
A = [[1,2,-1,1],[2,4,1,5],[3,6,0,6]]; R = red("aM6", A, aug=False)
assert R == Matrix([[1,2,0,2],[0,0,1,1],[0,0,0,0]]); nb(A, [[-2,1,0,0],[-2,0,-1,1]])
Pb = cols([1,0,1],[1,1,0],[0,1,1]); assert Pb.det() == 2
R = red("aM7", Matrix.hstack(Pb, Matrix([2,2,2]))); assert R[:, 3] == Matrix([1,1,1])
M = cols([1,0,1],[2,1,3],[0,-1,-1]); R = red("aM8", M, aug=False)
assert R == Matrix([[1,0,2],[0,1,-1],[0,0,0]])
for v in ([1,0,1],[2,1,3]): assert v[2] == v[0] + v[1]
M = cols([1,0,1],[0,1,-1],[2,1,1]); R = red("aM9", M, aug=False)
assert R == Matrix([[1,0,2],[0,1,1],[0,0,0]])
Pc, Pb = cols([1,0],[1,1]), cols([1,1],[2,3])
R = red("aM11", Matrix.hstack(Pc, Pb), aug=2); P = R[:, 2:]
assert P == Matrix([[0,-1],[1,3]]) and P*Matrix([1,2]) == Matrix([-2,7]) and Pb*Matrix([1,2]) == Matrix([5,7])
from sympy import Symbol
h = Symbol('h'); assert expand(cols([1,2,h],[0,1,1],[1,h,2]).det()) == expand(4 - 2*h)
assert cols([1,2,2],[0,1,1],[1,2,2]).rank() == 2
assert Matrix([[1,0,0,0],[1,1,1,1]]).rank() == 2
N = Matrix([[0,0,1],[0,0,0],[0,0,0]]); assert N*N == zeros(3,3) and N.rank() == 1
