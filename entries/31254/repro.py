"""Real solution sets and principal logarithm values for SymPy #31254."""

import signal

from sympy import (
    FiniteSet, I, Interval, S, log, logcombine, oo, pi, simplify, solveset,
    sqrt, symbols,
)


def expire(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, expire)
failed = False


def check(name, compute, expected):
    global failed
    signal.setitimer(signal.ITIMER_REAL, 2.5)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except TimeoutError:
        kind, detail = "timeout", "exceeded 2.5 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    detail = " ".join(detail.splitlines())
    print(f"BUG [{name}] {kind}: {detail[:500]}")


x = symbols("x", real=True)
t = symbols("t", positive=True)
positive = Interval.open(0, oo)
negative = Interval.open(-oo, 0)
turn = 2*I*pi
f = 2*log(x) - log(x**2)


def roots(name, expr, expected, domain=S.Reals):
    check(name, lambda: solveset(expr, x, domain=domain), expected)


roots("log square over reals", f, positive)
check("log square at -1", lambda: f.subs(x, -1), turn)
check("log square at zero", lambda: f.subs(x, 0), S.NaN)
check("log square at positive t", lambda: simplify(f.subs(x, t)), 0)
check("log square at negative t", lambda: simplify(f.subs(x, -t)), turn)
check("forced log combination", lambda: logcombine(f, force=True), 0)

# Separate the negative half-line from the singular endpoint.
roots("log square on positive domain", f, positive, positive)
roots("log square on negative domain", f, S.EmptySet, negative)
roots("log square on nonnegative domain", f, positive, Interval(0, oo))
roots("log square on three points", f, FiniteSet(1), FiniteSet(-1, 0, 1))
roots("half the log square residual", f/2, positive)
roots("log square equals 2*pi*I", f - turn, negative)

# Exponentiating either target gives (x-3)*(x+3) = 1. Both arguments
# are positive at sqrt(10) and both contribute I*pi at -sqrt(10).
g = log(x - 3) + log(x + 3)
r = sqrt(10)
roots("sum of logs equals zero", g, FiniteSet(r))
check("sum at sqrt(10)", lambda: simplify(g.subs(x, r)), 0)
check("sum at -sqrt(10)", lambda: simplify(g.subs(x, -r)), turn)
roots("sum of logs equals 2*pi*I", g - turn, FiniteSet(-r))
roots("log of the product", log(x**2 - 9), FiniteSet(-r, r))


def docstring_example():
    from sympy.solvers.solveset import _solve_logarithm
    z = symbols("x")
    return _solve_logarithm(log(z - 3) + log(z + 3), 0, z, S.Reals)


check("_solve_logarithm docstring example", docstring_example, FiniteSet(r))

# Scaling by 2 preserves the argument of every nonzero real number.
roots("scaled logs cancel except at zero", log(x) - log(2*x) + log(2),
      S.Reals - FiniteSet(0))
roots("equal logs with positive arguments", log(x + 1) - log(2*x - 1),
      FiniteSet(2))
roots("negative arguments with cancelling phases", log(x) - log(x + 1) - log(2),
      FiniteSet(-2))

raise SystemExit(int(failed))
