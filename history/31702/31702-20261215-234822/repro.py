"""SymPy issue 31702. Compare roots without depending on their order."""

import signal

from sympy import Rational, checksol, solve, sqrt, symbols
from sympy.solvers.solvers import unrad


class CheckTimeout(BaseException):
    pass


def expire(signum, frame):
    raise CheckTimeout


signal.signal(signal.SIGALRM, expire)
failed = False


def check(name, compute, expected, accepts=None):
    global failed
    signal.alarm(3)
    try:
        got = compute()
        ok = got == expected if accepts is None else accepts(got)
        if ok:
            print(f"OK [{name}]")
            return
        detail = f"wrong-result: gave {got}, expected {expected}"
    except CheckTimeout:
        detail = "timeout: exceeded 3 seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    failed = True
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")


def residual(u):
    return sqrt(u) + sqrt(sqrt(u)) - 6


x = symbols("x", real=True)
pos = symbols("x", positive=True)
neg = symbols("x", negative=True)
f = residual(x**2 + 7)
fp = residual(pos**2 + 7)

# The principal fourth root t satisfies (t - 2)(t + 3) = 0, so u = 16.
check("real x: nested roots", lambda: set(solve(f, x)), {-3, 3})
check("assumptions: positive x", lambda: set(solve(fp, pos)), {3})
check("assumptions: negative x",
      lambda: set(solve(residual(neg**2 + 7), neg)), {-3})

# Unchecked candidates may include spurious values from t = -3.
check("check=False: real x", lambda: solve(f, x, check=False),
      "both -3 and 3 among the candidates", lambda roots: {-3, 3}.issubset(roots))
check("check=False: positive x", lambda: solve(fp, pos, check=False),
      "3 among the candidates", lambda roots: 3 in roots)


def positive_fourth_roots():
    equation, (t, _) = unrad(f, x)
    return {r for r in solve(equation, t) if r.is_positive}


def inverse_at_two():
    _, (t, relation) = unrad(f, x)
    return {r.subs(t, 2) for r in solve(relation, x)}


check("real x: positive fourth root from unrad", positive_fourth_roots, {2})
check("real x: inverse relation at fourth root 2", inverse_at_two, {-3, 3})
check("real x: single square root", lambda: set(solve(sqrt(x**2 + 7) - 4, x)),
      {-3, 3})
check("real x: shifted square gives two positive roots",
      lambda: set(solve(residual((x - 4)**2 + 7), x)), {1, 7})
check("real x: coincident roots",
      lambda: set(solve(residual(x**2 + 16), x)), {0})
check("real x: linear radicand",
      lambda: set(solve(residual(x + 7), x)), {9})

d = (3 - 2*sqrt(2))**14
h = f + d*(x + 3)
check("perturbed: residual at 3", lambda: h.subs(x, 3), 6*d)
check("perturbed: default checksol at 3", lambda: checksol(h, x, 3), False)
check("perturbed: exact checksol at 3",
      lambda: checksol(h, x, 3, numerical=False, force=False), False)
check("perturbed: solve retains -3", lambda: solve(h, x),
      "roots including -3", lambda roots: -3 in roots)
check("perturbed: solve excludes 3", lambda: solve(h, x),
      "roots excluding 3", lambda roots: 3 not in roots)

# On x > 0, h is strictly increasing. At the endpoints below its values
# are about -7.86e-15 and +1.09e-14, respectively. The interval excludes 3.
lo = Rational("2.99999999987740")
hi = Rational("2.99999999987742")
check("perturbed: solve finds the nearby positive root", lambda: solve(h, x),
      "a root between 2.99999999987740 and 2.99999999987742",
      lambda roots: any(lo < r.evalf(30) < hi for r in roots))

raise SystemExit(int(failed))
