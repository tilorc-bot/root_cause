import signal

from sympy import S, Symbol, cos, integrate, pi, sin


def timed_out(signum, frame):
    raise TimeoutError("integration exceeded 5 seconds")


def check(name, integrand, lower, upper, expected):
    signal.alarm(5)
    try:
        result = integrate(integrand, (x, lower, upper))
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
f = abs(sin(x)*cos(x))
# Each quadrant contributes 1/2. From pi to 5*pi/4 the extra area
# is sin(pi/4)**2/2 = 1/4 by periodicity.
cases = [
    ("reported integral from 0 to 2*pi", f, 0, 2*pi, 2),
    ("first half", f, 0, pi, 1),
    ("second half", f, pi, 2*pi, 1),
    ("first quadrant", f, 0, pi/2, S.Half),
    ("second quadrant", f, pi/2, pi, S.Half),
    ("third quadrant", f, pi, 3*pi/2, S.Half),
    ("fourth quadrant", f, 3*pi/2, 2*pi, S.Half),
    ("through the midpoint of the third quadrant", f, 0, 5*pi/4, S(5)/4),
    ("double angle form from 0 to 2*pi", abs(sin(2*x))/2, 0, 2*pi, 2),
]
results = [check(*case) for case in cases]
raise SystemExit(0 if all(results) else 1)
