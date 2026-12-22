import signal
import sys

from sympy import Rational as R, Symbol, gamma, integrate


x = Symbol("x")


def timeout(signum, frame):
    raise TimeoutError("exceeded 6 seconds")


def check(name, p, q, digits=20):
    signal.alarm(6)
    try:
        # Euler's beta integral for p, q > -1.
        expected = (gamma(p + 1) * gamma(q + 1) / gamma(p + q + 2)).evalf(25)
        result = integrate(x**p * (1 - x)**q, (x, 0, 1))
        actual = result.evalf(digits)
        tolerance = R(1, 20000) if digits == 5 else R(1, 10**16)
        if (abs(actual - expected) < tolerance) == True:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected.evalf(digits)}"
    except TimeoutError as exc:
        kind, detail = "timeout", str(exc)
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")
    return False


signal.signal(signal.SIGALRM, timeout)
third, half, quarter = R(1, 3), R(1, 2), R(1, 4)
checks = [
    check("original: cube root times square root", third, half),
    check("original: fourth root of x", quarter, half),
    check("original: control, swap exponents", half, third),
    check("original: control, raise 1-x to two thirds", third, 2*third),
    check("comment: singular endpoints at five digits", -3*quarter, -half, 5),
    check("comment: x to minus two thirds", -2*third, -half),
    check("comment: control, swap exponents", -half, -3*quarter),
    check("comment: control, raise 1-x to minus a third", -3*quarter, -third),
]
sys.exit(0 if all(checks) else 1)
