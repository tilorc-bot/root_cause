from sympy import *
def show(label, f):
    try:
        print(label, repr(f()))
    except Exception as e:
        print(label, 'EXC', type(e).__name__, e)

n = symbols("n", positive=True, integer=True)
X = MatrixSymbol("X", n, 1)
Y = MatrixSymbol("Y", n, 1)
show('26288 diff(X+Y,Y)', lambda: diff(X+Y, Y))
show('26288 diff(X,Y)', lambda: diff(X, Y))
a, b = symbols('a b')
e = a*X + b*Y
show('26288 diff(aX+bY,Y)', lambda: e.diff(Y))
show('26288 coeff', lambda: e.coeff(X))
show('26288 linear_eq_to_matrix', lambda: linear_eq_to_matrix([a*X + b*Y], [X, Y]))
X3 = MatrixSymbol("X", 3, 3)
A3 = MatrixSymbol("A", 3, 3)
av = MatrixSymbol("a", 3, 1)
show('28617 sqrt(a.T a).diff(X)', lambda: sqrt(av.T*av).diff(X3))
show('28617 (a.T a).diff(X)', lambda: (av.T*av).diff(X3))
show('PR A.diff(X)', lambda: A3.diff(X3))
show('X.diff(X)', lambda: X3.diff(X3))
show('Identity(3).diff(X)', lambda: Identity(3).diff(X3))
