"""Check sums over fixed roots and roots that depend on a parameter."""

import signal
from functools import cache
from math import fsum

from sympy import Lambda, Poly, RootSum, exp, integrate, log, simplify, sinh, sqrt, symbols


def timed_out(signum, frame):
    raise TimeoutError


signal.signal(signal.SIGALRM, timed_out)
failed = False


def check(name, compute, expected, tol=None):
    global failed
    signal.setitimer(signal.ITIMER_REAL, 2.5)
    try:
        value = compute()
        if tol is None:
            # Allow a derivative that is itself a sum over roots.
            ok = simplify((value - expected).doit().rewrite(exp)) == 0
        else:
            ok = abs(complex(value) - expected) <= tol
        if ok:
            print(f"OK [{name}]")
            return
        detail = f"wrong-result: gave {value}, expected {expected}"
    except TimeoutError:
        detail = "timeout: exceeded 2.5 seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")


x, y, a = symbols("x y a")
p = Poly(x**3 + x + 1, x)
one = Lambda(x, 1)
check("cubic constant constructor", lambda: RootSum(p, one), 3)
check("cubic constant via new", lambda: RootSum.new(p, one), 3)
check("linear symbolic constant via new",
      lambda: RootSum.new(Poly(x - 2, x), Lambda(x, y)), y)
check("double root symbolic constant via new",
      lambda: RootSum.new(Poly((x - 2)**2, x), Lambda(x, y)), 2*y)


def log_sum():
    return RootSum(p.as_expr(), Lambda(x, log(x*y)))


# For each nonzero root r, d log(r*y)/dy = 1/y.
check("cubic log product", lambda: log_sum().diff(y), 3/y)
check("cubic log product expanded first",
      lambda: log_sum().doit().diff(y).simplify(), 3/y)
check("quadratic log product",
      lambda: RootSum(x**2 + 1, Lambda(x, log(x*y))).diff(y), 2/y)
# The sum of 1/(y-r) is p'(y)/p(y).
check("cubic log difference",
      lambda: RootSum(p.as_expr(), Lambda(x, log(y-x))).diff(y),
      (3*y**2 + 1)/(y**3 + y + 1))


def exp_sum():
    return RootSum(x**2 - a, Lambda(x, exp(x)), x)


# The roots are +/-sqrt(a), so the sum is 2*cosh(sqrt(a)).
da = sinh(sqrt(a))/sqrt(a)
check("exponential sum", lambda: exp_sum().diff(a), da)
check("exponential sum expanded first", lambda: exp_sum().doit().diff(a), da)
check("exponential sum at a=1", lambda: exp_sum().diff(a).subs(a, 1), sinh(1))
check("exponential with a in both roots and summand",
      lambda: RootSum(x**2 - a, Lambda(x, exp(a*x)), x).diff(a),
      3*sqrt(a)*sinh(a*sqrt(a)))

# Both squared roots equal a, whether or not the sum is evaluated eagerly.
check("sum of squares automatic",
      lambda: RootSum(x**2 - a, Lambda(x, x**2), x).diff(a), 2)
check("sum of squares held",
      lambda: RootSum(x**2 - a, Lambda(x, x**2), x, auto=False).diff(a), 2)


f = 1/(x**3 - a)


@cache
def primitive():
    return integrate(f, x)


mixed = 1/(x**3 - a)**2
check("integrand parameter derivative", lambda: simplify(f.diff(a)), mixed)
check("primitive x derivative", lambda: primitive().diff(x), f)
check("primitive x then a", lambda: primitive().diff(x).diff(a), mixed)
check("primitive a then x", lambda: simplify(primitive().diff(a).diff(x)), mixed)

# The log coefficients in this primitive sum to zero, so it tends to
# zero at +infinity. At x=2, integrate the geometric series for 1/(t**3-a)
# from infinity to 2. Term k is -a**k / ((3*k+2)*2**(3*k+2)).
# Differentiating at a=1 weights each term by k. Both tails are < 1e-21.
terms = [-1/((3*k + 2)*2**(3*k + 2)) for k in range(24)]
slope = fsum(k*term for k, term in enumerate(terms))


def finite_difference():
    eps = 1e-6
    upper = primitive().subs({x: 2, a: 1 + eps}).evalf()
    lower = primitive().subs({x: 2, a: 1 - eps}).evalf()
    return complex((upper - lower)/(2*eps))


check("primitive at x=2 a=1",
      lambda: primitive().subs({x: 2, a: 1}).evalf(), fsum(terms), tol=1e-12)
check("primitive finite difference at x=2 a=1", finite_difference, slope, tol=1e-9)
check("primitive parameter derivative at x=2 a=1",
      lambda: complex(primitive().diff(a).subs({x: 2, a: 1})), slope, tol=1e-12)

raise SystemExit(int(failed))
