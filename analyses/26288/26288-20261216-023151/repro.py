"""Checks for SymPy issue 26288."""
import signal

from sympy import (Identity, Matrix, MatrixSymbol, ZeroMatrix, diff,
                   linear_eq_to_matrix, symbols)


def timeout(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, timeout)
failed = False


def describe(value):
    if isinstance(value, ZeroMatrix):
        return f"ZeroMatrix{value.shape}"
    if isinstance(value, Identity):
        return f"Identity({value.rows})"
    return str(value)


def check(name, compute, expected):
    global failed
    signal.alarm(3)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {describe(actual)}, expected {describe(expected)}"
    except TimeoutError:
        kind, detail = "timeout", "exceeded 3 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    detail = " ".join(detail.splitlines())
    print(f"BUG [{name}] {kind}: {detail[:500]}")


n = symbols("n", positive=True, integer=True)
X, Y = (MatrixSymbol(name, n, 1) for name in ("X", "Y"))
X3, Y3 = (MatrixSymbol(name, 3, 1) for name in ("X3", "Y3"))
a, b, x, y, i, j = symbols("a b x y i j")
linear = a*X + b*Y

# Removing the two singleton axes leaves one axis per vector.
check("derivatives: diff(X, Y)", lambda: diff(X, Y), ZeroMatrix(n, n))
check("derivatives: length 3", lambda: diff(X3, Y3), ZeroMatrix(3, 3))
check("derivatives: a*X with respect to Y", lambda: (a*X).diff(Y), ZeroMatrix(n, n))
check("derivatives: control, diff(X + Y, Y)", lambda: diff(X + Y, Y), Identity(n))
check("derivatives: control, a*X + b*Y with respect to Y",
      lambda: linear.diff(Y), b*Identity(n))
check("derivatives: control, individual entries", lambda: diff(X[i, 0], Y[j, 0]), 0)
check("derivatives: control, diff(x, y)", lambda: diff(x, y), 0)
check("derivatives: control, diff(x + y, y)", lambda: diff(x + y, y), 1)

check("coefficients: a*X + b*Y after expand",
      lambda: linear.expand().coeff(Y), b)
check("coefficients: length 3 after expand",
      lambda: (a*X3 + b*Y3).expand().coeff(Y3), b)
check("coefficients: control, direct coefficient of X", lambda: linear.coeff(X), a)
check("coefficients: control, linear_eq_to_matrix",
      lambda: linear_eq_to_matrix([linear], [X, Y]), (Matrix([[a, b]]), Matrix([[0]])))

# A small instance of the nested products described in the follow-up.
product = (a + b)*(X + Y)
check("expansion: Y coefficient after one expansion",
      lambda: product.expand().coeff(Y), a + b)
check("expansion: control, Y coefficient after two expansions",
      lambda: product.expand().expand().coeff(Y), a + b)
check("expansion: control, single scalar factor",
      lambda: (a*(X + Y)).expand().coeff(Y), a)

raise SystemExit(int(failed))
