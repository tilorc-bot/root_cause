"""Compare negative element indices with positions counted from the end."""

import signal

from sympy import (
    BlockMatrix, FunctionMatrix, Identity, Lambda, Matrix, MatrixSymbol,
    PermutationMatrix, SparseMatrix, nan, symbols,
)
from sympy.combinatorics import Permutation
from sympy.matrices.expressions.matexpr import MatrixElement


failed = False


def timed_out(signum, frame):
    raise TimeoutError("exceeded one second")


signal.signal(signal.SIGALRM, timed_out)


def check(name, compute, expected):
    global failed
    signal.alarm(1)
    try:
        value = compute()
        if value == expected:
            print(f"OK [{name}]")
            return
        want = "IndexError" if expected is IndexError else expected
        kind, detail = "wrong-result", f"gave {value}, expected {want}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        if expected is IndexError and isinstance(exc, IndexError):
            print(f"OK [{name}]")
            return
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.splitlines())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")


I3 = Identity(3)
check("example 1: Identity at (-1, 2)", lambda: I3[-1, 2], 1)
check("example 1: Identity at (-1, -1)", lambda: I3[-1, -1], 1)
check("example 1: flat index -1", lambda: I3[-1], 1)
check("example 1: explicit Identity", lambda: I3.as_explicit()[-1, 2], 1)
check("example 1: sparse Identity", lambda: SparseMatrix.eye(3)[-1, 2], 1)
check("example 1: Identity at (2, -1)", lambda: I3[2, -1], 1)
check("example 1: off diagonal", lambda: I3[-1, 0], 0)
check("example 1: flat index 8", lambda: I3[8], 1)

i, j = symbols("i j")
rule = Lambda((i, j), i + 10*j)
F = FunctionMatrix(3, 3, rule)
check("example 2: FunctionMatrix at (-1, 0)", lambda: F[-1, 0], 2)
check("example 2: explicit FunctionMatrix", lambda: F.as_explicit()[-1, 0], 2)
check("example 2: negative column", lambda: F[0, -1], 20)
check("example 2: both coordinates negative", lambda: F[-1, -1], 22)
check("example 2: nonnegative coordinates", lambda: F[2, 0], 2)
# In a 2 by 3 matrix, flat index -4 is position 2, i.e. (0, 2).
R = FunctionMatrix(2, 3, rule)
check("example 2: rectangular flat index -4", lambda: R[-4], 20)
check("example 2: rectangular last entry", lambda: R[-1, -1], 21)

Xs = MatrixSymbol("Xs", 10, 10)
sub = Xs[2:5, 3:6]
check("example 3: MatrixSlice corner", lambda: sub[-1, -1], Xs[4, 5])
check("example 3: explicit slice", lambda: sub.as_explicit()[-1, -1], Xs[4, 5])
check("example 3: nonnegative slice indices", lambda: sub[2, 2], Xs[4, 5])
check("example 3: strided slice corner",
      lambda: Xs[2:8:2, 3:9:2][-1, -1], Xs[6, 7])

W = MatrixSymbol("W", 2, 2)
check("example 4: element at (-1, 0)", lambda: W[-1, 0], MatrixElement(W, 1, 0))
check("example 4: element at (1, 0)", lambda: W[1, 0].indices, (1, 0))
check("example 4: derivative", lambda: W[-1, 0].diff(W[1, 0]), 1)
check("example 4: equality", lambda: W[-1, 0] == W[1, 0], True)
check("example 4: difference", lambda: W[-1, 0] - W[1, 0], 0)
check("example 4: derivative for distinct rows", lambda: W[-1, 0].diff(W[0, 0]), 0)
check("example 4: via last row slice", lambda: W[-1, :][0, 0], W[1, 0])
check("example 4: direct MatrixElement", lambda: MatrixElement(W, -1, 0), W[1, 0])
check("example 4: substitute negative row", lambda: W[i, 0].subs(i, -1), W[1, 0])
check("example 4: substitute explicit matrix",
      lambda: W[-1, 0].subs(W, Matrix([[1, 2], [3, 4]])), 3)

A = MatrixSymbol("A", 3, 3)
B = MatrixSymbol("B", 3, 3)
last_first = sum(A[2, k]*B[k, 0] for k in range(3))
check("example 5: MatMul at (-1, 0)", lambda: (A*B)[-1, 0], last_first)
check("example 5: MatMul at (2, 0)", lambda: (A*B)[2, 0], last_first)
check("example 5: negative column", lambda: (A*B)[0, -1],
      sum(A[0, k]*B[k, 2] for k in range(3)))

# Distinct entries in four blocks distinguish the global and local corners.
E = BlockMatrix([[Matrix([[1, 2], [3, 4]]), Matrix([5, 6])],
                 [Matrix([[7, 8]]), Matrix([[9]])]])
check("BlockMatrix: last entry", lambda: E[-1, -1], 9)
check("BlockMatrix: nonnegative indices", lambda: E[2, 2], 9)
P = PermutationMatrix(Permutation([1, 2, 0]))
check("PermutationMatrix: last row", lambda: P[-1, 0], 1)
check("PermutationMatrix: nonnegative row", lambda: P[2, 0], 1)

# Positive dimensions guarantee that the last row and column exist.
n, m = symbols("n m", integer=True, positive=True)
X = MatrixSymbol("X", n, m)
Z = MatrixSymbol("Z", n, 4)
check("symbolic shape: last row", lambda: X[-1, 0], X[n - 1, 0])
check("symbolic shape: equal element hashes",
      lambda: hash(X[-1, 0]) == hash(X[n - 1, 0]), True)
check("symbolic shape: last column", lambda: X[0, -1], X[0, m - 1])
check("symbolic shape: first row via -n", lambda: X[-n, 0], X[0, 0])
check("symbolic shape: flat index with four columns", lambda: Z[-1], Z[n - 1, 3])
check("symbolic shape: Identity corner", lambda: Identity(n)[-1, -1], 1)
check("symbolic shape: derivative", lambda: X[-1, 0].diff(X[n - 1, 0]), 1)
check("symbolic shape: substitute five rows",
      lambda: X[-1, 0].subs(n, 5), MatrixSymbol("X", 5, m)[4, 0])
check("symbolic shape: substitute before doit",
      lambda: X[-1, 0].subs(n, 5).doit(), MatrixSymbol("X", 5, m)[4, 0])
check("symbolic shape: substitute after doit",
      lambda: X[-1, 0].doit().subs(n, 5), MatrixSymbol("X", 5, m)[4, 0])
check("symbolic shape: penultimate of three rows",
      lambda: X[-2, 0].subs(n, 3), MatrixSymbol("X", 3, m)[1, 0])
check("symbolic shape: penultimate row derivative",
      lambda: X[-2, 0].diff(X[n - 2, 0]).subs(n, 3), 1)
check("symbolic shape: penultimate row of Identity",
      lambda: Identity(n)[-2, 0].subs(n, 2), 1)


def penultimate_of_one():
    # Either rejection or an undefined value is consistent with no such row.
    entry = X[-2, 0]
    try:
        return entry.subs(n, 1)
    except IndexError:
        return nan


check("symbolic shape: no penultimate row when n is one", penultimate_of_one, nan)

check("bounds: lowest valid row", lambda: R[-2, 0], 0)
check("bounds: lowest valid flat index", lambda: R[-6], 0)
check("bounds: row before first", lambda: R[-3, 0], IndexError)
check("bounds: column before first", lambda: R[0, -4], IndexError)
check("bounds: flat index before first", lambda: R[-7], IndexError)
check("bounds: flat index with zero columns",
      lambda: MatrixSymbol("Empty", 2, 0)[-1], IndexError)

raise SystemExit(int(failed))
