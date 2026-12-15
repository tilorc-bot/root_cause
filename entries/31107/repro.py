"""Compare negative matrix indices with positions counted from the end."""

import signal

from sympy import (
    BlockMatrix, FunctionMatrix, Identity, Lambda, Matrix, MatrixSymbol,
    PermutationMatrix, SparseMatrix, ZeroMatrix, symbols,
)
from sympy.combinatorics import Permutation
from sympy.matrices.expressions.matexpr import MatrixElement


def timeout(signum, frame):
    raise TimeoutError("exceeded one second")


signal.signal(signal.SIGALRM, timeout)
failed = False


def check(name, compute, expected):
    global failed
    signal.alarm(1)
    try:
        value = compute()
        if value == expected:
            print(f"OK [{name}]")
            return
        wanted = "IndexError" if expected is IndexError else str(expected)
        detail = f"wrong-result: gave {value}, expected {wanted}"
    except TimeoutError as exc:
        detail = f"timeout: {exc}"
    except Exception as exc:
        if expected is IndexError and isinstance(exc, IndexError):
            print(f"OK [{name}]")
            return
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")


I3 = Identity(3)
check("Identity negative row", lambda: I3[-1, 2], 1)
check("Identity both negative", lambda: I3[-1, -1], 1)
check("Identity flat last", lambda: I3[-1], 1)
check("Identity explicit negative row", lambda: I3.as_explicit()[-1, 2], 1)
check("Identity negative column", lambda: I3[2, -1], 1)
check("Identity off diagonal", lambda: I3[-1, 1], 0)
check("Identity flat positive last", lambda: I3[8], 1)
check("Identity first row from end", lambda: I3[-3, 0], 1)
check("Identity row below lower bound", lambda: I3[-4, 0], IndexError)
check("ZeroMatrix negative row", lambda: ZeroMatrix(3, 3)[-1, 2], 0)

i, j = symbols("i j")
rule = Lambda((i, j), i + 10*j)
F = FunctionMatrix(3, 3, rule)
check("FunctionMatrix negative row", lambda: F[-1, 0], 2)
check("FunctionMatrix explicit negative row", lambda: F.as_explicit()[-1, 0], 2)
check("FunctionMatrix positive row", lambda: F[2, 0], 2)

# A 2 by 4 matrix distinguishes row, column and flat offsets.
R = FunctionMatrix(2, 4, rule)
check("Rectangular negative column", lambda: R[1, -2], 21)
check("Rectangular both negative", lambda: R[-1, -1], 31)
check("Rectangular flat previous row", lambda: R[-5], 30)
check("Rectangular flat first", lambda: R[-8], 0)
check("Rectangular flat below lower bound", lambda: R[-9], IndexError)
check("Rectangular column below lower bound", lambda: R[0, -5], IndexError)
check("Flat empty columns", lambda: MatrixSymbol("E", 2, 0)[-1], IndexError)
check("Flat empty rows", lambda: MatrixSymbol("E", 0, 2)[-1], IndexError)

Xs = MatrixSymbol("Xs", 10, 10)
sub = Xs[2:5, 3:6]
check("Slice last element", lambda: sub[-1, -1], Xs[4, 5])
check("Slice explicit last element", lambda: sub.as_explicit()[-1, -1], Xs[4, 5])
check("Slice positive corner", lambda: sub[2, 2], Xs[4, 5])
check("Negative row with full column slice", lambda: Xs[-1, :], Xs[9, :])

W = MatrixSymbol("W", 2, 2)
last_row = MatrixElement(W, 1, 0)
check("MatrixSymbol negative row", lambda: W[-1, 0], last_row)
check("MatrixSymbol positive row", lambda: W[1, 0], last_row)
check("MatrixSymbol alias derivative", lambda: W[-1, 0].diff(W[1, 0]), 1)
check("MatrixSymbol alias equality", lambda: W[-1, 0] == W[1, 0], True)
check("MatrixSymbol alias difference", lambda: W[-1, 0] - W[1, 0], 0)
check("Negative entry self derivative", lambda: W[-1, 0].diff(W[-1, 0]), 1)
check("Different rows derivative", lambda: W[-1, 0].diff(W[0, 0]), 0)
check("Direct MatrixElement negative row", lambda: MatrixElement(W, -1, 0), last_row)
check("Substitute positive entry", lambda: W[-1, 0].subs(W[1, 0], 7), 7)
values = [[1, 2], [3, 4]]
check("Substitute dense matrix", lambda: W[-1, 0].subs(W, Matrix(values)), 3)
check("Sparse matrix negative row", lambda: SparseMatrix(values)[-1, 0], 3)
check("Transpose negative row", lambda: W.T[-1, 0], W[0, 1])

A = MatrixSymbol("A", 3, 3)
B = MatrixSymbol("B", 3, 3)
dot = sum(A[2, k]*B[k, 0] for k in range(3))
check("MatMul last row", lambda: (A*B)[-1, 0], dot)
check("MatMul explicit last row", lambda: (A*B).as_explicit()[-1, 0], dot)
check("MatAdd last row", lambda: (A+B)[-1, 0], A[2, 0] + B[2, 0])

blocks = BlockMatrix([[Matrix([[1, 2], [3, 4]]), Matrix([5, 6])],
                      [Matrix([[7, 8]]), Matrix([[9]])]])
check("BlockMatrix bottom right", lambda: blocks[-1, -1], 9)
check("BlockMatrix positive corner", lambda: blocks[2, 2], 9)
perm = PermutationMatrix(Permutation([1, 2, 0]))
check("PermutationMatrix last row", lambda: perm[-1, 0], 1)

# Positive dimensions guarantee that -1 is in range.
n, m = symbols("n m", positive=True, integer=True)
X = MatrixSymbol("X", n, m)
Y = MatrixSymbol("Y", n, 4)
check("Symbolic last row", lambda: X[-1, 0], X[n - 1, 0])
check("Symbolic last column", lambda: X[0, -1], X[0, m - 1])
check("Symbolic alias hashes", lambda: hash(X[-1, 0]) == hash(X[n - 1, 0]), True)
check("Symbolic first row from end", lambda: X[-n, 0], X[0, 0])
check("Symbolic flat last", lambda: Y[-1], Y[n - 1, 3])
check("Symbolic Identity both negative", lambda: Identity(n)[-1, -1], 1)
check("Symbolic Identity mixed signs", lambda: Identity(n)[-1, n - 1], 1)
check("Symbolic alias derivative", lambda: X[-1, 0].diff(X[n - 1, 0]), 1)
check("Symbolic direct MatrixElement", lambda: MatrixElement(X, -1, 0), X[n - 1, 0])
check("Substitute row count", lambda: X[-1, 0].subs(n, 5), MatrixSymbol("X", 5, m)[4, 0])
check("Substitute concrete five by five matrix",
      lambda: X[-1, 0].subs(X, Matrix(5, 5, range(25))), 20)

# For -2, test concrete specializations without prescribing a symbolic form.
check("Second last row at size three", lambda: X[-2, 0].subs(n, 3),
      MatrixSymbol("X", 3, m)[1, 0])
check("Second last row derivative at size three",
      lambda: X[-2, 0].diff(X[n - 2, 0]).subs(n, 3), 1)
check("Identity second last row at size two", lambda: Identity(n)[-2, 0].subs(n, 2), 1)
# A maintainer specified IndexError for this substitution in PR #31623.
check("Second last row at size one", lambda: X[-2, 0].subs(n, 1), IndexError)

raise SystemExit(int(failed))
