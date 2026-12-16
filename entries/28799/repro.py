import signal

from sympy import (
    Array, Derivative, Function, Identity, MatrixSymbol, Subs, Symbol,
    Trace, ZeroMatrix, diff, eye,
)


def timed_out(signum, frame):
    raise TimeoutError("exceeded 3 seconds")


signal.signal(signal.SIGALRM, timed_out)
failed = False
REJECT = object()


def check(name, compute, expected):
    global failed
    problem = None
    signal.alarm(3)
    try:
        got = compute()
        if expected is REJECT:
            problem = f"wrong-result: gave {got}, expected rejection of uncalled function"
        elif got != expected:
            problem = f"wrong-result: gave {got}, expected {expected}"
    except TimeoutError as exc:
        problem = f"timeout: {exc}"
    except Exception as exc:
        if expected is not REJECT or not isinstance(exc, (TypeError, ValueError)):
            problem = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)

    if problem is None:
        print(f"OK [{name}]")
    else:
        failed = True
        print(f"BUG [{name}] {' '.join(problem.split())[:500]}")


L = Function("L")
X = MatrixSymbol("X", 3, 3)
Y = MatrixSymbol("Y", 3, 3)
v = MatrixSymbol("v", 3, 1)
x = Symbol("x")

# An uncalled function is not a differentiation operand (issue 21655).
check("example 4: L.diff(X)", lambda: L.diff(X), REJECT)
check("example 4: diff(L, X)", lambda: diff(L, X), REJECT)
check("example 4: L.diff(x) with scalar x", lambda: L.diff(x), REJECT)
check("example 4: control, Derivative rejects bare L",
      lambda: Derivative(L, X), REJECT)
# Flattening each pair of indices gives the ordinary 9 by 9 identity.
check("example 4: control, X.diff(X) is the rank-four identity",
      lambda: X.diff(X).as_explicit(), Array(eye(9)).reshape(3, 3, 3, 3))

gradient = Derivative(L(X), X)
check("example 5: L(X).diff(X)", lambda: L(X).diff(X), gradient)
check("example 5: evaluating the formal gradient", gradient.doit, gradient)
check("example 5: column vector argument",
      lambda: L(v).diff(v), Derivative(L(v), v))
check("example 5: independent scalar as first argument",
      lambda: L(x, X).diff(X), Derivative(L(x, X), X))
check("example 5: control, partial in the only argument",
      lambda: L(X).fdiff(), gradient)
check("example 5: control, gradient shape with evaluate=False",
      lambda: L(X).diff(X, evaluate=False).shape, (3, 3))
check("example 5: control, independent matrix variable",
      lambda: L(X).diff(Y), ZeroMatrix(3, 3))
check("example 5: control, scalar argument",
      lambda: L(x).diff(x), Derivative(L(x), x))
check("example 5: control, scalar trace as argument",
      lambda: L(Trace(X)).diff(X),
      Subs(Derivative(L(x), x), x, Trace(X)) * Identity(3))

raise SystemExit(int(failed))
