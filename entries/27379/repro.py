"""Definite integrals from SymPy issue 27379."""

import signal

from sympy import Abs, Rational, Symbol, cos, integrate, pi, solve, sqrt


def timed_out(signum, frame):
    raise TimeoutError


def check(name, compute, expected):
    signal.alarm(5)
    try:
        value = compute()
        if value == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {value}, expected {expected}"
    except TimeoutError:
        kind, detail = "timeout", "exceeded 5 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    detail = " ".join(detail.split())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")
    return False


signal.signal(signal.SIGALRM, timed_out)
x = Symbol("x")
c = cos(x)
limits = (x, -pi/2, 0)

# On each side of zero up to the nearest zero of cos, use sin as
# the primitive. On the adjacent interval to the left, use -sin.
checks = [
    ("Abs(cos(x)): reported interval",
     lambda: integrate(Abs(c), limits), 1),
    ("Abs(cos(x)): strictly inside the reported interval",
     lambda: integrate(Abs(c), (x, -pi/3, -pi/6)), (sqrt(3) - 1)/2),
    ("Abs(cos(x)): from -pi to zero across a sign change",
     lambda: integrate(Abs(c), (x, -pi, 0)), 2),
    ("Abs(cos(x)): control, adjacent interval on the left",
     lambda: integrate(Abs(c), (x, -pi, -pi/2)), 1),
    ("Abs(cos(x)): control, reflected interval",
     lambda: integrate(Abs(c), (x, 0, pi/2)), 1),
    ("Abs(cos(x)): control, plain cosine",
     lambda: integrate(c, limits), 1),
    ("Abs(cos(x)): control, negated cosine from the comment",
     lambda: integrate(-c, limits), -1),
    ("Abs(cos(x)): control, solve for zeros modulo two pi",
     lambda: {r % (2*pi) for r in solve(c, x)}, {pi/2, 3*pi/2}),
    ("sqrt(cos(x)**2): reported interval",
     lambda: integrate(sqrt(c**2), limits), 1),
    ("sqrt(cos(x)**2): from minus pi over six to zero",
     lambda: integrate(sqrt(c**2), (x, -pi/6, 0)), Rational(1, 2)),
    ("sqrt(cos(x)**2): control, reflected interval",
     lambda: integrate(sqrt(c**2), (x, 0, pi/2)), 1),
]

results = [check(*case) for case in checks]
raise SystemExit(0 if all(results) else 1)
