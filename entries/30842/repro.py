"""Check log-linear integrals on intervals where the integrand is real."""

import signal
from functools import cache
from time import monotonic

import mpmath as mp
from sympy import (Integral, diff, hyperexpand, integrate, log, meijerg,
                   polylog, symbols)


class CheckTimeout(BaseException):
    pass


def alarm(signum, frame):
    raise CheckTimeout


signal.signal(signal.SIGALRM, alarm)
deadline = monotonic() + 52
failed = False


def check(name, compute, expected=0):
    global failed
    seconds = min(7, deadline - monotonic())
    try:
        if seconds <= 0:
            raise CheckTimeout
        signal.setitimer(signal.ITIMER_REAL, seconds)
        value = compute()
        if isinstance(expected, Integral):
            # Risch can return the NonElementaryIntegral subclass.
            ok = isinstance(value, Integral) and value.args == expected.args
        else:
            value = value.evalf(18)
            ok = abs(complex(value) - complex(expected)) < 1e-12
        if ok:
            print(f"OK [{name}]")
            return
        detail = f"wrong-result: gave {value}, expected {expected}"
    except CheckTimeout:
        detail = "timeout: exceeded time budget"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")


x = symbols("x")
g = log(x)/(x + 2)


@cache
def primitive():
    return integrate(g, x)


def residual(f, point, var=x, **options):
    F = integrate(f, var, **options)
    # The quadratic case can pass formally as an unevaluated integral.
    return (diff(F, var) - f).subs(var, point)


for a in (1, 2, 5):
    check(f"derivative residual at x={a}",
          lambda: (diff(primitive(), x) - g).subs(x, a))

# Test the values of F independently of symbolic differentiation.
with mp.workdps(40):
    area = mp.quad(lambda t: mp.log(t)/(t + 2), [1, 3])
check("definite integral from 1 to 3", lambda: integrate(g, (x, 1, 3)), area)
check("F(3) - F(1)", lambda: primitive().subs(x, 3) - primitive().subs(x, 1), area)

reference = log(x)*log(1 + x/2) + polylog(2, -x/2)
check("alternative primitive derivative at x=2",
      lambda: (diff(reference, x) - g).subs(x, 2))

for label, shift, slope, offset in [
    ("denominator x+1", 0, 1, 1),
    ("denominator x+3", 0, 1, 3),
    ("denominator 2*x+1", 0, 2, 1),
    ("numerator log(x+1)", 1, 1, 2),
    ("denominator 3*x+2", 0, 3, 2),
    ("numerator log(x+2)", 2, 1, 2),
    ("numerator log(x+3)", 3, 1, 2),
]:
    f = log(x + shift)/(slope*x + offset)
    check(f"{label} derivative residual at x=2", lambda: residual(f, 2))
    with mp.workdps(40):
        area = mp.quad(lambda t: mp.log(t + shift)/(slope*t + offset), [1, 3])
    check(f"{label} integral from 1 to 3", lambda: integrate(f, (x, 1, 3)), area)

check("quadratic denominator x**2+2 derivative residual at x=2",
      lambda: residual(log(x)/(x**2 + 2), 2))

p = symbols("p", positive=True)
check("positive symbol derivative residual at p=2",
      lambda: residual(log(p)/(p + 2), 2, p))
check("meijerg=True derivative residual at x=2",
      lambda: residual(g, 2, meijerg=True))

for method in ("risch", "heurisch"):
    check(f"{method}=True leaves original integral unevaluated",
          lambda: integrate(g, x, **{method: True}), Integral(g, x))

# A polar factor alone is harmless if expansion preserves the value.
G = meijerg([1, 1], [], [1], [0, 0], x/2 + 1)
check("hyperexpand Meijer G value change at x=2",
      lambda: (hyperexpand(G) - G).subs(x, 2))

raise SystemExit(int(failed))
