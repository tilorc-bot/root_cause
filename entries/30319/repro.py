"""Check the integrals in SymPy issue 30319."""
from functools import cache
import os
import signal
import subprocess
import sys
from time import monotonic

# The time taken by the whole-line integral depends strongly on hash order.
# Start Python with a seed that lets the default method finish reproducibly.
if __name__ == "__main__" and os.environ.get("PYTHONHASHSEED") != "1":
    raise SystemExit(subprocess.call(
        [sys.executable, "-P", __file__], env=dict(os.environ, PYTHONHASHSEED="1")
    ))

from sympy import (
    Abs, Expr, Integral, Interval, Piecewise, Rational, S, Symbol, acsc, atan,
    cos, integrate, log, oo, pi, simplify, sin, sqrt,
)
from sympy.integrals.meijerint import meijerint_definite


class CheckTimeout(BaseException):
    pass


def stop_check(signum, frame):
    raise CheckTimeout


signal.signal(signal.SIGALRM, stop_check)
deadline = monotonic() + 52
failed = False
x = Symbol("x")


def check(name, compute, expected, *, allow_unevaluated=False, seconds=6):
    global failed
    budget = min(seconds, deadline - monotonic())
    try:
        if budget <= 0:
            raise CheckTimeout
        signal.setitimer(signal.ITIMER_REAL, budget)
        got = compute()
        ok = got == expected
        if not ok and isinstance(got, Expr):
            if got.has(Integral):
                ok = allow_unevaluated
            else:
                ok = simplify(got - expected) == 0
        if ok:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {str(got)[:320]}, expected {expected}"
    except CheckTimeout:
        kind = "timeout"
        detail = "script time budget exhausted" if budget <= 0 else f"exceeded {budget:g} s"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


# 3. Off the zeros of p the integrand is -d/dx atan(cos(x)/p).
# atan(cos(x)/p) tends to zero at both infinities. At each of -2, 0, 2
# cos(x)/p'(x) is negative, so the angle jumps from pi/2 to -pi/2.
p = x**3 - 4*x
whole = (p*sin(x) + (3*x**2 - 4)*cos(x))/(p**2 + cos(x)**2)
check("3 whole line", lambda: integrate(whole, (x, -oo, oo)), -3*pi, seconds=15)
# The comment reports that manual integration leaves integrals unevaluated.
# That is acceptable here, as is a correct evaluation.
check("3 whole line manual", lambda: integrate(whole, (x, -oo, oo), manual=True),
      -3*pi, allow_unevaluated=True)

# 1. Each arch has width pi/n and area 2/n. There are n**2 arches.
for n in (1, 2, 3, 4):
    check(f"1 abs sine n={n}",
          lambda: integrate(Abs(sin(n*x)), (x, 0, n*pi)), 2*n)
check("1 abs sine n=3 manual",
      lambda: integrate(Abs(sin(3*x)), (x, 0, 3*pi), manual=True), 6)
for arches in (2, 3):
    check(f"1 abs sine n=2 over {arches} arches",
          lambda: integrate(Abs(sin(2*x)), (x, 0, arches*pi/2)), arches)

# 2. sin(4x)/sin(x) = 2(cos(x) + cos(3x)), with a removable limit at 0.
ratio = sin(4*x)/sin(x)
check("2 Meijer sine ratio", lambda: meijerint_definite(ratio, x, 0, pi/2),
      (Rational(4, 3), True))
check("2 Meijer sine ratio shorter interval",
      lambda: meijerint_definite(ratio, x, 0, pi/4), (4*sqrt(2)/3, True))
check("2 Meijer double angle",
      lambda: meijerint_definite(sin(2*x)/sin(x), x, 0, pi/2), (2, True))
check("2 sine ratio default", lambda: integrate(ratio, (x, 0, pi/2)), Rational(4, 3))
check("2 sine ratio manual", lambda: integrate(ratio, (x, 0, pi/2), manual=True),
      Rational(4, 3))

# 4. The principal angle is 3*atan(x) until c and 3*atan(x)-pi after c.
# Integrate atan(x) using x*atan(x) - log(1+x**2)/2.
angle = atan((3*x - x**3)/(1 - 3*x**2))
c = 1/sqrt(3)
area = pi*c - 3*log(2)
check("4 triple angle", lambda: integrate(angle, (x, 0, sqrt(3))), area)
check("4 triple angle manual", lambda: integrate(angle, (x, 0, sqrt(3)), manual=True),
      area)
check("4 up to the jump", lambda: integrate(angle, (x, 0, c)),
      pi*c/2 - 3*log(Rational(4, 3))/2)
check("4 across the jump to one", lambda: integrate(angle, (x, 0, 1)),
      pi*c - pi/4 - 3*log(2)/2)


@cache
def primitive(f, method):
    if method == "implicit variable":
        return integrate(f)
    if method == "manual":
        return integrate(f, x, manual=True)
    return integrate(f, x)


def check_derivative(label, f, method, point):
    def derivative():
        result = primitive(f, method)
        if result.has(Integral):
            return result
        return simplify(result.diff(x).subs(x, point))

    check(f"{label} {method} derivative at {point}".replace("/", " over "),
          derivative, f.subs(x, point))


# 5. Compare derivatives directly with the integrands on both real components.
sample = Rational(333, 64)
for label, f in [
    ("5a reciprocal radical", 1/(x*sqrt(x**2 - 2))),
    ("5b radical", sqrt(x**2 - 1)/x),
    ("5c arccosecant", x**2*cos(acsc(x))),
]:
    for method in ("default", "manual"):
        for point in (-sample, sample):
            check_derivative(label, f, method, point)

# 6. An unreachable zero branch cannot change the primitive. Check explicitly
# that it cannot select zero on the domain of the logarithm, even if retained.
power_log = x**Rational(1, 4)*log(x)


def zero_branch_domain():
    result = primitive(power_log, "default")
    if isinstance(result, Piecewise) and result.args[0].expr == 0:
        radius = Symbol("r", real=True)
        cond = result.args[0].cond.subs(Abs(x), radius)
        return cond.as_set().intersect(Interval.open(0, oo))
    return S.EmptySet


check("6 zero branch has empty domain", zero_branch_domain, S.EmptySet)
for point in (S.Half, 2):
    check_derivative("6 power log", power_log, "default", point)
check_derivative("6 power log", power_log, "implicit variable", 2)
check_derivative("6 power log", power_log, "manual", 2)

# Also test principal values *along* the negative real axis. Differentiate
# F(-r) for real r > 0 so no complex derivative on a branch cut is required.
# log(-1/r) = -log(r) + I*pi whereas -log(-r) = -log(r) - I*pi.
r = Symbol("r", positive=True)
for method in ("default", "manual"):
    for radius in (S.Half, 2):
        check(f"6 power log {method} real derivative at -{float(radius):g}",
              lambda: -primitive(power_log, method).subs(x, -r).diff(r).subs(r, radius),
              power_log.subs(x, -radius))

sys.exit(int(failed))
