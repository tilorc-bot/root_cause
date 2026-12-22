import signal

from sympy import Rational, Symbol, cos, integrate, pi, sin


def timed_out(signum, frame):
    raise TimeoutError("integration exceeded 5 seconds")


def check(name, expr, lower, upper, expected):
    signal.alarm(5)
    try:
        result = integrate(expr, (x, lower, upper))
        if result == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {result}, expected {expected}"
    except TimeoutError as exc:
        kind = "timeout"
        detail = str(exc) or "integration timed out"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)

    detail = " ".join(detail.splitlines())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")
    return False


signal.signal(signal.SIGALRM, timed_out)
x = Symbol("x")
product = abs(sin(x)*cos(x))
half = Rational(1, 2)

# Each quadrant has area 1/2 by translation from [0, pi/2].
cases = [
    ("reported full interval", product, 0, 2*pi, 2),
    ("first quadrant", product, 0, pi/2, half),
    ("first two quadrants", product, 0, pi, 1),
    ("first three quadrants", product, 0, 3*pi/2, 3*half),
    ("third quadrant", product, pi, 3*pi/2, half),
    ("second half", product, pi, 2*pi, 1),
    ("double angle form", abs(sin(2*x))/2, 0, 2*pi, 2),
    ("separate absolute values", abs(sin(x))*abs(cos(x)), 0, 2*pi, 2),
]

failed = False
for case in cases:
    if not check(*case):
        failed = True
raise SystemExit(int(failed))
