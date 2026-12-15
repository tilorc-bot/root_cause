"""Check definite integrals and the interval values of their primitives."""

import signal
from functools import cache
from time import monotonic

from sympy import (I, S, Si, atan, erf, erfc, exp, integrate, log, pi, sin,
                   sqrt, symbols, tanh)


class CheckTimeout(BaseException):
    pass


def expire(signum, frame):
    raise CheckTimeout


signal.signal(signal.SIGALRM, expire)
deadline = monotonic() + 50
failed = False


def check(name, compute, expected):
    global failed
    seconds = min(12, deadline - monotonic())
    try:
        if seconds <= 0:
            raise CheckTimeout
        signal.setitimer(signal.ITIMER_REAL, seconds)
        actual = compute()
        if actual == expected or (actual - expected).rewrite(erf).expand() == 0:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except CheckTimeout:
        kind = "timeout"
        detail = "exceeded time budget"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    detail = " ".join(detail.split())
    print(f"BUG [{name}] {kind}: {detail[:497] + '...' if len(detail) > 500 else detail}")


x, a = symbols("x a", real=True)
z = symbols("z")


@cache
def integral(expr, lo=-1, hi=1):
    return integrate(expr, (x, lo, hi))


def interval(primitive, lo=-1, hi=1):
    return primitive._eval_interval(x, S(lo), S(hi))


# For d > 0 the integral from 0 to d becomes the Gaussian tail
# from 1/d to infinity. Reflection gives the same area to the left.
def tail(d):
    return sqrt(pi)*erfc(1/S(d))/2


f = exp(-1/x**2)/x**2
area = 2*tail(1)
check("Gaussian: full interval", lambda: integral(f), area)
check("Gaussian: reversed bounds", lambda: integral(f, 1, -1), -area)
check("Gaussian: left half", lambda: integral(f, -1, 0), tail(1))
check("Gaussian: right half", lambda: integral(f, 0, 1), tail(1))
check("Gaussian: asymmetric crossing", lambda: integral(f, -2, 1), tail(2) + tail(1))
check("Gaussian: positive bounds", lambda: integral(f, 1, 2), tail(2) - tail(1))

# Substitute only after integration. Inside the interval the two areas
# add, while outside we take the difference of two areas on one side.
for label, shift, expected in [
    ("centre", 0, area),
    ("one half", S.Half, tail(S.Half) + tail(3*S.Half)),
    ("left endpoint", -1, tail(2)),
    ("right endpoint", 1, tail(2)),
    ("outside left", -2, tail(3) - tail(1)),
    ("outside right", 2, tail(3) - tail(1)),
]:
    check(f"Real shift: {label}",
          lambda t=shift: integral(f.subs(x, x-a)).subs(a, t), expected)

check("Unconstrained shift: zero",
      lambda: integral(f.subs(x, x-z)).subs(z, 0), area)
# At z = i the path avoids the singularity. The usual primitive
# -sqrt(pi)*erf(1/(x-i))/2 is analytic along the entire segment.
check("Unconstrained shift: imaginary unit",
      lambda: integral(f.subs(x, x-z)).subs(z, I),
      sqrt(pi)*(erf((-1+I)/2) - erf((1+I)/2))/2)

# The interval value is the sum of the changes on the two open
# halves. For an odd H with H(+infinity) = L this gives
# 2*(H(1)-L) at the centre and H(1/2)-L at either endpoint.
for func, limit in [(atan, pi/2), (tanh, 1), (erf, 1), (erfc, 0), (Si, pi/2)]:
    # erfc - 1 is odd, so the same differences apply to erfc.
    name = func.__name__
    fixed = func(1/x)
    moving = func(1/(x-a))
    centre = 2*(func(1) - limit)
    endpoint = func(S.Half) - limit
    check(f"{name}: fixed interval", lambda: interval(fixed), centre)
    check(f"{name}: shift to centre", lambda: interval(moving).subs(a, 0), centre)
    check(f"{name}: shift to left endpoint", lambda: interval(moving).subs(a, -1), endpoint)
    check(f"{name}: shift to right endpoint", lambda: interval(moving).subs(a, 1), endpoint)
    if func is atan:
        check("atan: integrate derivative",
              lambda: integral(fixed.diff(x)), -pi/2)
        check("atan: reverse interval", lambda: interval(fixed, 1, -1), pi/2)
    elif func is tanh:
        check("tanh: integrate derivative then set shift to zero",
              lambda: integral(moving.diff(x)).subs(a, 0), centre)
        check("tanh: integrate derivative then set shift to one",
              lambda: integral(moving.diff(x)).subs(a, 1), endpoint)
        check("tanh: integrate derivative with shift outside",
              lambda: integral(moving.diff(x)).subs(a, 2), tanh(S.One/3) - tanh(1))
    elif func is erf:
        # The first two primitives have equal left and right limits.
        check("erf: double pole", lambda: interval(erf(1/x**2)), 0)
        check("erf: squared primitive", lambda: interval(fixed**2), 0)
        check("erf: nonconstant numerator",
              lambda: interval(erf((x+1)/x)), erf(2) - 2)
    elif func is Si:
        # With u = 1/x each half is the Dirichlet integral less Si(1).
        check("Si: integrate sine over x", lambda: integral(sin(1/x)/x), pi - 2*Si(1))
        check("Si: upper bound zero", lambda: interval(fixed, 0, a).subs(a, 0), 0)
        check("Si: upper bound negative", lambda: interval(fixed, 0, a).subs(a, -1),
              pi/2 - Si(1))
        check("Si: upper bound positive", lambda: interval(fixed, 0, a).subs(a, 1),
              Si(1) - pi/2)

mixed = erf(1/x) + tanh(1/x)
total = 2*(erf(1) + tanh(1) - 2)
check("Mixed primitive: same jump direction", lambda: interval(mixed), total)
check("Mixed primitive: shift to centre",
      lambda: interval(mixed.subs(x, x-a)).subs(a, 0), total)
check("Mixed primitive: cancelling jumps",
      lambda: interval(erf(1/x) - tanh(1/x)), 2*(erf(1) - tanh(1)))

# The linked integrand equals 3*atan(x) up to x = 1/sqrt(3),
# then 3*atan(x) - pi. Integrate using x*atan(x) - log(1+x**2)/2.
check("30319 example 4: arctangent integral",
      lambda: integral(atan((3*x-x**3)/(1-3*x**2)), 0, sqrt(3)),
      pi/sqrt(3) - 3*log(2))

raise SystemExit(int(failed))
