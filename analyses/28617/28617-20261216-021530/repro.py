import signal
import sys

from sympy import MatrixSymbol, ZeroMatrix, sqrt
from sympy.tensor.array.expressions import ZeroArray


def timed_out(signum, frame):
    raise TimeoutError


def check(name, expr, variable, expected):
    signal.alarm(5)
    try:
        result = expr.diff(variable)
        # A 1×1 matrix output permits dropping both trailing singleton axes.
        if isinstance(expected, ZeroMatrix) and expr.is_Matrix:
            full = ZeroArray(*variable.shape, *expr.shape)
            matches = result in (expected, full)
            target = f"ZeroMatrix{expected.shape} or {full}"
        else:
            matches = result == expected
            target = f"ZeroMatrix{expected.shape}" if isinstance(expected, ZeroMatrix) else str(expected)
        if matches:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {result}, expected {target}"
    except TimeoutError:
        detail = "timeout: differentiation exceeded 5 seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")
    return False


signal.signal(signal.SIGALRM, timed_out)
X = MatrixSymbol("X", 3, 3)
Y = MatrixSymbol("Y", 2, 4)
a = MatrixSymbol("a", 3, 1)
results = []
for label, expr in (("sqrt(a.T*a)", sqrt(a.T*a)), ("a.T*a", a.T*a)):
    results.append(check(f"{label}: independent X", expr, X, ZeroMatrix(3, 3)))
    results.append(check(f"{label}: independent rectangular Y", expr, Y, ZeroMatrix(2, 4)))
    results.append(check(f"{label}: control, sole scalar entry", expr[0, 0], X, ZeroMatrix(3, 3)))
    results.append(check(f"{label}: control, add a.T*X*a", expr + a.T*X*a, X, a*a.T))

sys.exit(0 if all(results) else 1)
