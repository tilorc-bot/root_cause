import signal

from sympy import Rational, Symbol, diff, exp, integrate, log, sqrt
from sympy.integrals.manualintegrate import manualintegrate


class CheckTimeout(BaseException):
    pass


def alarm_handler(signum, frame):
    raise CheckTimeout


def check(name, x, f, point, *, wrapper=False):
    signal.alarm(4)
    try:
        F = integrate(f, x, manual=True) if wrapper else manualintegrate(f, x)
        residual = (diff(F, x) - f).subs(x, point).evalf(30)
        if abs(complex(residual)) < 1e-20:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: F'(x) - f(x) gave {residual}, expected 0"
    except CheckTimeout:
        detail = "timeout: exceeded 4 seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(detail.splitlines())[:500]}")
    return False


def terms(x, c=1):
    # Keep the squares expanded as in the report.
    t = log(x)
    return (x / sqrt(x**2 + 2*c*x + c**2),
            t / (x * sqrt(t**2 + 2*c*t + c**2)))


def main():
    signal.signal(signal.SIGALRM, alarm_handler)
    x = Symbol("x", positive=True)
    z = Symbol("x")
    a, b = terms(x)
    f = a + b
    unrestricted = sum(terms(z))
    shifted = sum(terms(x, 2))
    tenth = Rational(1, 10)
    half = Rational(1, 2)

    results = [
        check("manualintegrate positive x at 0.1", x, f, tenth),
        check("integrate manual=True positive x at 0.1", x, f, tenth, wrapper=True),
        check("manualintegrate unrestricted x at 0.1", z, unrestricted, tenth),
        check("integrate manual=True unrestricted x at 0.1", z, unrestricted, tenth, wrapper=True),
        check("manualintegrate positive x at exp(-2)", x, f, exp(-2)),
        check("manualintegrate positive x at 0.5", x, f, half),
        check("integrate manual=True positive x at 0.5", x, f, half, wrapper=True),
        check("first summand alone at 0.1", x, a, tenth),
        check("logarithmic summand alone at 0.1", x, b, tenth),
        # With c = 2 the sign changes at exp(-2), between 0.1 and 0.25.
        check("shift 2 at 0.1", x, shifted, tenth),
        check("shift 2 at 0.25", x, shifted, Rational(1, 4)),
    ]
    return 0 if all(results) else 1


if __name__ == "__main__":
    raise SystemExit(main())
