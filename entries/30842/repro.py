"""Check the antiderivatives and definite integrals in SymPy issue 30842."""

import signal
from functools import lru_cache
from time import monotonic

import mpmath as mp
from sympy import (Integral, diff, hyperexpand, integrate, log,
                   meijerg, polylog, symbols, unpolarify)

x = symbols("x")
g = log(x)/(x + 2)
mp.mp.dps = 35
failed = False
deadline = monotonic() + 53


def timeout(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, timeout)


def check(name, compute, expected=0):
    global failed
    try:
        seconds = min(8, deadline - monotonic())
        if seconds <= 0:
            raise TimeoutError
        signal.setitimer(signal.ITIMER_REAL, seconds)
        value = compute()
        if isinstance(expected, Integral) and isinstance(value, Integral):
            # Risch may return the NonElementaryIntegral subclass.
            ok = value.args == expected.args
        else:
            # Also accept a closed form if it differentiates correctly.
            if isinstance(expected, Integral):
                value = residual(value, expected.function)
                expected = 0
            value = value.evalf(20)
            ok = abs(complex(value) - complex(expected)) < 1e-12
        if ok:
            print(f"OK [{name}]")
            return
        problem = f"wrong-result: gave {value}, expected {expected}"
    except TimeoutError:
        problem = "timeout: exceeded the check or script time limit"
    except Exception as exc:
        problem = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    print(f"BUG [{name}] {' '.join(problem.split())[:500]}")


@lru_cache(None)
def primitive(f):
    return integrate(f, x)


def residual(F, f, point=2, var=x):
    return (diff(F, var) - f).subs(var, point)


def linear_case(name, f, numeric_f, points=(2,)):
    for point in points:
        check(f"{name}: derivative error at x={point}",
              lambda point=point: residual(primitive(f), f, point))
    reference = mp.quad(numeric_f, [1, 3])
    check(f"{name}: integral from 1 to 3",
          lambda: integrate(f, (x, 1, 3)), reference)
    return reference


main = "log(x) over (x+2)"
reference = linear_case(main, g, lambda t: mp.log(t)/(t + 2), (1, 2, 5))
# Compare values of F directly, independently of symbolic differentiation.
check(f"{main}: F(3) minus F(1)",
      lambda: primitive(g).subs(x, 3) - primitive(g).subs(x, 1), reference)
y = symbols("y", positive=True)
gy = log(y)/(y + 2)
check(f"{main}: positive symbol at 2",
      lambda: residual(integrate(gy, y), gy, var=y))
check(f"{main}: meijerg=True at 2",
      lambda: residual(integrate(g, x, meijerg=True), g))
check(f"{main}: risch=True unevaluated or correct at 2",
      lambda: integrate(g, x, risch=True), Integral(g, x))
check(f"{main}: heurisch=True unevaluated or correct at 2",
      lambda: integrate(g, x, heurisch=True), Integral(g, x))

# The proposed primitive has its dilogarithm argument on the negative real axis.
check(f"{main}: reference derivative error at 2",
      lambda: residual(log(x)*log(1 + x/2) + polylog(2, -x/2), g))

linear_case("log(x) over (x+1)", log(x)/(x + 1), lambda t: mp.log(t)/(t + 1))
linear_case("log(x) over (x+3)", log(x)/(x + 3), lambda t: mp.log(t)/(t + 3))
linear_case("log(x) over (2x+1)", log(x)/(2*x + 1), lambda t: mp.log(t)/(2*t + 1))
linear_case("log(x+1) over (x+2)", log(x + 1)/(x + 2), lambda t: mp.log(t + 1)/(t + 2))
quadratic = log(x)/(x**2 + 2)
check("log(x) over (x^2+2): unevaluated or correct at 2",
      lambda: primitive(quadratic), Integral(quadratic, x))

# Vary both coefficients, then try coincident shifts and reversed shifts.
linear_case("log(x) over (3x+4)", log(x)/(3*x + 4), lambda t: mp.log(t)/(3*t + 4))
linear_case("log(x) over x", log(x)/x, lambda t: mp.log(t)/t)
linear_case("log(x+2) over (x+1)", log(x + 2)/(x + 1), lambda t: mp.log(t + 2)/(t + 1))

# A polar factor alone need not change the value of the quoted G function.
G = meijerg([1, 1], [], [1], [0, 0], x/2 + 1)
check("Meijer G: hyperexpand at x=2",
      lambda: (hyperexpand(G) - G).subs(x, 2))
check("Meijer G: unpolarify after hyperexpand at x=2",
      lambda: (unpolarify(hyperexpand(G)) - G).subs(x, 2))

raise SystemExit(int(failed))
