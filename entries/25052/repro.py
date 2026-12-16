"""Checks for SymPy issue 25052 and the examples in its comments."""

import signal
import time

import mpmath as mp
import sympy as sp
from sympy import cos, pi, sin, sqrt


class CheckTimeout(BaseException):
    pass


def expire(signum, frame):
    raise CheckTimeout


signal.signal(signal.SIGALRM, expire)
deadline = time.monotonic() + 52
failed = False


def check(name, compute, expected, *, numeric=False):
    global failed
    try:
        seconds = min(10, deadline - time.monotonic())
        if seconds <= 0:
            raise CheckTimeout
        signal.setitimer(signal.ITIMER_REAL, seconds)
        got = compute()
        if numeric:
            matches = abs(got - expected) < sp.Float('1e-25')
        else:
            matches = got == expected or (
                isinstance(got, sp.Expr) and sp.simplify(got - expected) == 0)
        if matches:
            print(f"OK [{name}]")
            return
        kind, detail = "wrong-result", f"gave {got}, expected {expected}"
    except CheckTimeout:
        kind, detail = "timeout", "time limit exceeded"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")


x = sp.Symbol('x')
negative = sp.Symbol('x', negative=True)
y = sp.Symbol('y', real=True)


def area(left, right):
    return sp.integrate(sp.Abs(cos(x)), (x, left, right))


# On [-pi/2, pi/2] the integrand equals cos(x), with primitive sin(x).
check("absolute cosine: negative quarter period", lambda: area(-pi/2, 0), 1)
check("absolute cosine: strictly inside negative quarter",
      lambda: area(-pi/3, -pi/6), (sqrt(3) - 1)/2)
check("absolute cosine: across zero", lambda: area(-pi/2, pi/2), 2)
check("absolute cosine: quarter period starting at two pi", lambda: area(2*pi, 5*pi/2), 1)
check("absolute cosine: control, reflected interval", lambda: area(0, pi/2), 1)
check("absolute cosine: control, without Abs",
      lambda: sp.integrate(cos(x), (x, -pi/2, 0)), 1)

p = sp.Piecewise((sin(x), cos(x) >= 0), (-sin(x), True))
check("Piecewise: negative quarter period", lambda: p._eval_interval(x, -pi/2, 0), 1)
check("Piecewise: control, substitute endpoints",
      lambda: p.subs(x, 0) - p.subs(x, -pi/2), 1)
# Over a full period the endpoint values coincide, but adding the
# increments on the three continuous pieces gives 1 + 2 + 1.
check("Piecewise: control, full period endpoint difference",
      lambda: p.subs(x, 2*pi) - p.subs(x, 0), 0)
check("Piecewise: control, full period interval evaluation",
      lambda: p._eval_interval(x, 0, 2*pi), 4)

# solve_univariate_inequality documents a one-period answer. Even one
# complete period on the negative axis has solutions to cos(x) > 0.
check("cosine inequality: control, first period",
      lambda: sp.solve_univariate_inequality(cos(x) > 0, x).as_set(),
      sp.Union(sp.Interval.Ropen(0, pi/2), sp.Interval.open(3*pi/2, 2*pi)))
check("cosine inequality: negative x has a solution",
      lambda: sp.solve_univariate_inequality(cos(negative) > 0, negative) != sp.S.false,
      True)

a, k = sp.symbols('a k', positive=True)
f = sin(k*(x + a))**2
# Set u = x + a and integrate (1 - cos(2*k*u))/2 from 0 to a.
value = a/2 - sin(2*a*k)/(4*k)
check("sine squared: direct", lambda: sp.integrate(f, (x, -a, 0)), value)
check("sine squared: meijerg=True",
      lambda: sp.integrate(f, (x, -a, 0), meijerg=True), value)
check("sine squared: control, meijerg=False",
      lambda: sp.integrate(f, (x, -a, 0), meijerg=False), value)
check("sine squared: control, substitute upper limit",
      lambda: sp.integrate(f, (x, -a, x)).subs(x, 0), value)


def expanded_at(symbol, point):
    h = sp.S.Half
    g = sp.meijerg(((-h,), (0, 0, h, 1)), ((-h, 0, 0), ()), symbol**-2)
    return sp.hyperexpand(g).subs(symbol, point).evalf(32)


def reference(point):
    # Evaluate the original G directly. Its argument is identical at ±t.
    with mp.workdps(40):
        h = mp.mpf('0.5')
        result = mp.meijerg(([-h], [0, 0, h, 1]), ([-h, 0, 0], []),
                            mp.mpf(point)**-2, series=2)
        return sp.Float(str(result), 32)


check("hyperexpand: negative symbol at -1",
      lambda: expanded_at(negative, -1), reference(-1), numeric=True)
check("hyperexpand: real symbol at -1",
      lambda: expanded_at(y, -1), reference(-1), numeric=True)
check("hyperexpand: real symbol at -2",
      lambda: expanded_at(y, -2), reference(-2), numeric=True)
check("hyperexpand: control, real symbol at 1",
      lambda: expanded_at(y, 1), reference(1), numeric=True)

raise SystemExit(int(failed))
