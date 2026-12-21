import signal
from functools import cache

from sympy import I, Rational, diff, integrate, simplify, sqrt, symbols


x = symbols("x")
f = sqrt(x**2 - 9) / x


@cache
def primitive():
    return integrate(f, x)


def derivative_at(point):
    return diff(primitive(), x).subs(x, point)


def reported_difference():
    return f.subs(x, -4).evalf() - derivative_at(-4).evalf()


def centered_slope():
    # Stay on the real interval x < -3 and check F independently of diff.
    h = Rational(1, 10**10)
    F = primitive()
    return ((F.subs(x, -4 + h) - F.subs(x, -4 - h)) / (2*h)).evalf(30)


def time_limit(signum, frame):
    raise TimeoutError("exceeded 5 seconds")


def check(name, compute, expected, tolerance=None):
    signal.alarm(5)
    try:
        value = compute()
        if tolerance is None:
            ok = simplify(value - expected) == 0
        else:
            ok = abs(complex((value - expected).evalf(20))) < tolerance
        if ok:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {value}, expected {expected}"
    except TimeoutError as exc:
        detail = f"timeout: {exc}"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(detail.splitlines())[:500]}")
    return False


signal.signal(signal.SIGALRM, time_limit)
target = -sqrt(7)/4
results = [
    check("control, integrand at -4", lambda: f.subs(x, -4), target),
    check("derivative at -4", lambda: derivative_at(-4), target),
    check("numerical difference at -4", reported_difference, 0, 1e-14),
    check("centered slope at -4", centered_slope, target, 1e-14),
    check("derivative at -5", lambda: derivative_at(-5), -Rational(4, 5)),
    check("control, derivative at 4", lambda: derivative_at(4), sqrt(7)/4),
    check("control, derivative at -2", lambda: derivative_at(-2), -I*sqrt(5)/2),
    check("control, derivative at 2", lambda: derivative_at(2), I*sqrt(5)/2),
    # Off the real axis, the principal square roots of 6 +/- 8*I
    # are (2 +/- I)*sqrt(2), since these roots have positive real part.
    check("derivative at -4 + I", lambda: derivative_at(-4 + I),
          (2 - I)*sqrt(2)/(-4 + I)),
    check("control, derivative at 4 + I", lambda: derivative_at(4 + I),
          (2 + I)*sqrt(2)/(4 + I)),
]
raise SystemExit(0 if all(results) else 1)
