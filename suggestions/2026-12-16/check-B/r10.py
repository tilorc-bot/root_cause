from sympy import *
import traceback
def show(label, f):
    try:
        print(label, repr(f()))
    except Exception as e:
        tb = traceback.extract_tb(e.__traceback__)[-1]
        print(label, 'EXC', type(e).__name__, e, '@', tb.filename.split('sympy-git/')[-1].split('/sp/')[-1], tb.lineno)

L = Function("L")
X = MatrixSymbol("X", 3, 3)
show('28799 L.diff(X)', lambda: L.diff(X))
show('28799 L(X).diff(X)', lambda: L(X).diff(X))
n = Symbol('n', integer=True)
x = MatrixSymbol('x', n, 1)
f = Function('f')
show('26950 f(x).diff()', lambda: f(x).diff())
show('26950 f(x).diff(x)', lambda: f(x).diff(x))
x3 = MatrixSymbol('x', 3, 1)
show('26950 f(x3).diff(x3)', lambda: f(x3).diff(x3))
show('f.diff(x3)', lambda: f.diff(x3))
