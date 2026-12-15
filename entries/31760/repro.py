"""Definite integrals and interval evaluations from SymPy issue 31760."""

from functools import cache
import signal
from time import monotonic

from sympy import (
    I, S, Si, acot, atan, erf, erfc, exp, integrate, limit, log, oo, pi, sin, sqrt,
    symbols, tanh,
)


def expired(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, expired)
deadline = monotonic() + 53
failed = False


def check(name, compute, expected):
    global failed
    seconds = min(10, deadline - monotonic())
    try:
        if seconds <= 0:
            raise TimeoutError
        signal.setitimer(signal.ITIMER_REAL, seconds)
        got = S(compute())
        # Accept equivalent expressions, including erfc(t) and 1 - erf(t).
        if not got.has(S.NaN, S.ComplexInfinity):
            diff = (got - expected).rewrite(erf).expand()
            if diff == 0 or diff.simplify() == 0:
                print(f"OK [{name}]")
                return
        error = f"wrong-result: gave {got}, expected {expected}"
    except TimeoutError:
        error = "timeout: exceeded check or script time limit"
    except Exception as exc:
        error = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    print(f"BUG [{name}] {' '.join(error.split())}")


x, a = symbols("x a", real=True)
z = symbols("z")
f = exp(-1/x**2)/x**2


@cache
def integral(expr, left=-1, right=1):
    # Reuse the same symbolic integral for each subsequent substitution.
    return integrate(expr, (x, left, right))


def interval(primitive, left=-1, right=1):
    return primitive._eval_interval(x, S(left), S(right))


# u = 1/|x| maps a half interval of length d to [1/d, infinity).
def half(d):
    return sqrt(pi)*erfc(S.One/d)/2


whole = 2*half(1)
check("Gaussian", lambda: integral(f), whole)
check("Gaussian reversed", lambda: integral(f, 1, -1), -whole)
check("Gaussian left half", lambda: integral(f, -1, 0), half(1))
check("Gaussian right half", lambda: integral(f, 0, 1), half(1))
check("Gaussian asymmetric", lambda: integral(f, -1, 2), half(1) + half(2))
check("Gaussian away from zero", lambda: integral(f, 1, 2), half(2) - half(1))
check("Gaussian full real line", lambda: integral(f, -oo, oo), sqrt(pi))
primitive = -sqrt(pi)*erf(1/x)/2
check("Gaussian primitive left minus right limit",
      lambda: limit(primitive, x, 0, '-') - limit(primitive, x, 0, '+'), sqrt(pi))

shifted = f.subs(x, x-a)
for shift, expected in [
    (0, whole),
    (S.Half, half(S.Half) + half(3*S.Half)),
    (-1, half(2)), (1, half(2)),
    (-2, half(3) - half(1)), (2, half(3) - half(1)),
]:
    label = "one half" if shift == S.Half else str(shift)
    check(f"Gaussian real shift {label}",
          lambda t=shift: integral(shifted).subs(a, t), expected)

unrestricted = f.subs(x, x-z)
check("Gaussian unconstrained shift zero",
      lambda: integral(unrestricted).subs(z, 0), whole)
# For z = i the primitive -sqrt(pi)*erf(1/(x-i))/2 is smooth on the path.
check("Gaussian nonreal shift i", lambda: integral(unrestricted).subs(z, I),
      sqrt(pi)*(erf((-1+I)/2) - erf((1+I)/2))/2)

# The sine tail from 1 to infinity is the Dirichlet integral minus Si(1).
sine = sin(1/x)/x
check("Sine integral", lambda: integral(sine), pi - 2*Si(1))
check("Sine left half", lambda: integral(sine, -1, 0), pi/2 - Si(1))
check("Sine right half", lambda: integral(sine, 0, 1), pi/2 - Si(1))
check("Atan derivative", lambda: integral(atan(1/x).diff(x)), -pi/2)
check("Tanh derivative", lambda: integral(tanh(1/x).diff(x)), 2*tanh(1) - 2)
check("Tanh derivative left half",
      lambda: integral(tanh(1/x).diff(x), -1, 0), tanh(1) - 1)
check("Tanh derivative right half",
      lambda: integral(tanh(1/x).diff(x), 0, 1), tanh(1) - 1)
check("Tanh derivative real shift zero",
      lambda: integral(tanh(1/(x-a)).diff(x)).subs(a, 0), 2*tanh(1) - 2)

# On each side of zero evaluate the primitive from within that half.
# For odd H the two contributions are both H(1) - H(+infinity).
# erfc = 1 - erf, so each contribution for erfc is erfc(1).
for func, side, endpoint in [
    (erf, erf(1) - 1, erf(S.Half) - 1),
    (erfc, erfc(1), erfc(S.Half)),
    (Si, Si(1) - pi/2, Si(S.Half) - pi/2),
    (tanh, tanh(1) - 1, tanh(S.Half) - 1),
    (atan, -pi/4, atan(S.Half) - pi/2),
]:
    name = func.__name__
    check(f"{name} interval", lambda h=func: interval(h(1/x)), 2*side)
    check(f"{name} interval shift zero",
          lambda h=func: interval(h(1/(x-a))).subs(a, 0), 2*side)
    check(f"{name} interval shift one",
          lambda h=func: interval(h(1/(x-a))).subs(a, 1), endpoint)

for bound, expected in [(-1, pi/2 - Si(1)), (0, 0), (1, Si(1) - pi/2)]:
    check(f"Si from zero to symbolic bound {bound}",
          lambda b=bound: interval(Si(1/x), 0, a).subs(a, b), expected)

check("Erf even pole", lambda: interval(erf(1/x**2)), 0)
check("Erf squared", lambda: interval(erf(1/x)**2), 0)
check("Erf rational argument", lambda: interval(erf((x+1)/x)), erf(2) - 2)
check("Erf removable endpoint",
      lambda: interval(erf((x-1)/(x**2-1)), 0, 1), erf(S.Half) - erf(1))
mixed = erf(1/x) + tanh(1/x)
mixed_value = 2*erf(1) + 2*tanh(1) - 4
check("Erf plus tanh", lambda: interval(mixed), mixed_value)
check("Erf plus tanh shift zero",
      lambda: interval(mixed.subs(x, x-a)).subs(a, 0), mixed_value)
check("Cancelling atan and acot", lambda: interval(atan(1/x) - acot(x)), 0)
check("Cancelling erf and tanh", lambda: interval(erf(1/x) - tanh(1/x)),
      2*erf(1) - 2*tanh(1))

# Issue 30319 example 4. The principal angle is 3*atan(x) up to 1/sqrt(3)
# and 3*atan(x) - pi thereafter. Integrate the first term by parts.
angle = atan((3*x - x**3)/(1 - 3*x**2))
check("30319 example 4", lambda: integral(angle, 0, sqrt(3)),
      pi/sqrt(3) - 3*log(2))

raise SystemExit(int(failed))
