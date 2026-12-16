import signal
import sys

from sympy import (
    Rational, Symbol, cosh, exp, integrate, simplify, sinh, symbols, sympify,
    uppergamma,
)

x, m, b, a = symbols("x m b a")
real_m = Symbol("m", real=True)
f = sympify("x**(1+m)*cosh(b*x+a)")


class Deadline(BaseException):
    pass


def expired(signum, frame):
    raise Deadline


def check(name, comparison, *args, seconds=8):
    signal.alarm(seconds)
    try:
        problem = comparison(*args)
        if problem is None:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
    except Deadline:
        kind, problem = "timeout", f"exceeded {seconds} seconds"
    except Exception as exc:
        kind, problem = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    detail = " ".join(problem.split())[:500]
    print(f"BUG [{name}] {kind}: {detail}")
    return False


def check_integral(g):
    # This also accepts an unevaluated Integral, whose derivative is g.
    derivative = integrate(g, x).diff(x)
    if derivative == g:
        return
    # Hypergeometric and Piecewise answers need not simplify symbolically.
    values = {x: 2, a: 1, b: Rational(2, 3), m: Rational(1, 3), real_m: Rational(1, 3)}
    point = {s: v for s, v in values.items() if s in g.free_symbols}
    got = derivative.subs(point).evalf(30)
    expected = g.subs(point).evalf(30)
    if not (abs(got - expected) < 1e-20):
        return f"derivative at {point} gave {got}, expected {expected}"


def check_reference():
    # Keep the powers separate to preserve their branches.
    primitive = -sum(
        exp(s*a)*x**m*(-s*b*x)**(-m)*uppergamma(m + 2, -s*b*x)
        for s in (1, -1)
    ) / (2*b**2)
    residual = simplify((primitive.diff(x) - f).rewrite(exp))
    if residual != 0:
        return f"derivative minus integrand gave {residual}, expected 0"


signal.signal(signal.SIGALRM, expired)
cases = [
    ("integrate x**(1+m)*cosh(b*x+a)", f),
    ("integrate x**m*cosh(x+1)", x**m*cosh(x + 1)),
    ("integrate x**(1+m)*sinh(b*x+a)", x**(1 + m)*sinh(b*x + a)),
    ("control, real m", f.subs(m, real_m)),
    ("control, m = 0", f.subs(m, 0)),
    ("control, a = 0", f.subs(a, 0)),
]
results = [check(name, check_integral, g) for name, g in cases]
results.append(check("control, differentiate the proposed gamma expression",
                     check_reference, seconds=4))
sys.exit(0 if all(results) else 1)
