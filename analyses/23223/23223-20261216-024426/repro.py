"""Check periodic integrals and inequalities from SymPy issue 23223."""
import signal
from time import monotonic

from sympy import (
    Abs, Integral, Interval, N, Piecewise, Reals, cos, integrate, oo, pi,
    sin, solve_univariate_inequality, solveset, sqrt, symbols,
)
from sympy.solvers.inequalities import _solve_inequality


class CheckTimeout(BaseException):
    pass


def expired(signum, frame):
    raise CheckTimeout


signal.signal(signal.SIGALRM, expired)
deadline = monotonic() + 50
failed = False


def check(name, compute, expected, *, seconds=5):
    global failed
    budget = min(seconds, deadline - monotonic())
    try:
        if budget <= 0:
            raise CheckTimeout
        signal.setitimer(signal.ITIMER_REAL, budget)
        value = compute()
        if value == expected:
            print(f"OK [{name}]")
            return
        detail = f"wrong-result: gave {value}, expected {expected}"
    except CheckTimeout:
        detail = f"timeout: exceeded {max(0, budget):g} seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    detail = " ".join(detail.split())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {detail}")


theta, phi, x = symbols("theta phi x", real=True)
c = Abs(cos(theta))
s = Abs(sin(theta))
h = pi/2

# cos(theta) >= 0 throughout [-h, h]. Each half has area 1.
check("absolute cosine: symmetric interval",
      lambda: Integral(c, (theta, -h, h)).doit(), 2)
check("absolute cosine: negative half",
      lambda: Integral(c, (theta, -h, 0)).doit(), 1)
check("absolute cosine: control, positive half",
      lambda: Integral(c, (theta, 0, h)).doit(), 1)
check("absolute cosine: control, subtract middle interval",
      lambda: (Integral(c, (theta, 0, 2*pi))
               - Integral(c, (theta, h, 3*h))).doit(), 2)
check("absolute cosine: control, shift negative half by 2 pi",
      lambda: (integrate(Abs(cos(x)), (x, 3*h, 2*pi))
               + integrate(Abs(cos(x)), (x, 0, h))), 2)


def slope(point):
    return Integral(c, theta).doit().diff(theta).subs(theta, point)


# Interior points avoid any choice of value or derivative at a branch cut.
check("cosine primitive: slope at negative pi over 4",
      lambda: slope(-pi/4), sqrt(2)/2)
check("cosine primitive: control, slope at pi over 4",
      lambda: slope(pi/4), sqrt(2)/2)
check("cosine primitive: slope at 9 pi over 4",
      lambda: slope(9*pi/4), sqrt(2)/2)

# Each period of |sin(theta)| contributes the integral of sin from 0 to pi.
for n in range(1, 5):
    prefix = "control, " if n <= 2 else ""
    check(f"absolute sine: {prefix}zero to {n} pi",
          lambda n=n: Integral(s, (theta, 0, n*pi)).doit(), 2*n)
check("absolute sine: third period alone",
      lambda: Integral(s, (theta, 2*pi, 3*pi)).doit(), 2)

shifted = cos(theta - phi)
limits = (theta, 0, pi)


def shifted_absolute():
    # The claim concerns an exception. An equivalent unevaluated integral
    # is acceptable, as is the exact area of one period for every real phi.
    original = Integral(Abs(shifted), limits)
    result = original.doit()
    return result in (original, original.rewrite(Piecewise), 2)


check("shifted cosine: control, signed integral",
      lambda: Integral(shifted, limits).doit(), 2*sin(phi))
check("shifted cosine: absolute integral with symbolic phase",
      shifted_absolute, True)
check("shifted cosine: control, absolute with phase pi over 4",
      lambda: Integral(Abs(cos(theta - pi/4)), limits).doit(), 2)

# A ConditionSet can answer membership without an explicit union of intervals.
# For theta = phase - 2*pi the cosine equals 1.
check("shifted solveset: symbolic phase minus one turn",
      lambda: solveset(shifted >= 0, theta, domain=Reals).contains(phi - 2*pi),
      True)
check("shifted solveset: fixed phase minus one turn",
      lambda: solveset(cos(theta - pi/4) >= 0, theta,
                       domain=Reals).contains(-7*pi/4), True)
check("shifted solveset: control, fixed phase on zero to pi",
      lambda: solveset(cos(theta - pi/4) >= 0, theta, domain=Interval(0, pi)),
      Interval(0, 3*pi/4))


def branches():
    return Abs(cos(x)).rewrite(Piecewise).piecewise_integrate(x)


def intervals_consistent():
    # _intervals may decline to solve. If it succeeds, the first matching
    # interval at -pi/4 must select sin(x), since cos(-pi/4) is positive.
    ok, pieces = branches()._intervals(x)
    if not ok:
        return True
    for lo, hi, expr, index in pieces:
        if lo < -pi/4 < hi:
            return expr == sin(x)
    return False


check("piecewise cosine: control, branch primitives",
      branches, Piecewise((sin(x), cos(x) >= 0), (-sin(x), True)))
check("piecewise cosine: evaluate symmetric interval",
      lambda: branches()._eval_interval(x, -h, h), 2)
check("piecewise cosine: intervals valid at negative pi over 4",
      intervals_consistent, True)
y, z, t = symbols("y z t")
check("piecewise cosine: control, linear thresholds",
      lambda: Piecewise((y, x > 2), (z, x > 1), (t, x > 0))._intervals(x),
      (True, [(2, oo, y, 0), (1, oo, z, 1), (0, oo, t, 2)]))

# The isolated relation must agree with cos(x) > 0 at the test point.
check("cosine inequality: isolated relation at negative pi over 4",
      lambda: _solve_inequality(cos(x) > 0, x).subs(x, -pi/4), True)
check("cosine inequality: symmetric domain",
      lambda: solve_univariate_inequality(
          cos(x) > 0, x, domain=Interval(-h, h)).as_set(), Interval.open(-h, h))
check("cosine inequality: control, nonnegative domain",
      lambda: solve_univariate_inequality(
          cos(x) > 0, x, domain=Interval(0, h)).as_set(), Interval.Ropen(0, h))

# |sin(x) cos(x)| = |sin(2*x)|/2, with area 1/2 per quadrant.
product = Abs(sin(x)*cos(x))
whole = Integral(product, (x, 0, 2*pi))
check("sine cosine product: zero to 2 pi", whole.doit, 2)
check("sine cosine product: control, numerical integral",
      lambda: round(float(N(whole)), 3), 2, seconds=10)
check("sine cosine product: control, zero to pi",
      lambda: Integral(product, (x, 0, pi)).doit(), 1)
check("sine cosine product: pi to 2 pi",
      lambda: Integral(product, (x, pi, 2*pi)).doit(), 1)

raise SystemExit(int(failed))
