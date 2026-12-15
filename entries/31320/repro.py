"""Check definite integrals of scaled delta sums and mixed probabilities."""

import signal

from sympy import DiracDelta, Rational, S, Sum, integrate, oo, symbols
from sympy.stats import Geometric, P, Uniform


class CheckTimeout(BaseException):
    pass


def timed_out(signum, frame):
    raise CheckTimeout


def check(name, compute, expected):
    signal.alarm(4)
    try:
        actual = compute()
        if actual == expected:
            print(f"OK [{name}]")
            return True
        kind = "wrong-result"
        detail = f"gave {str(actual)[:430]}, expected {expected}"
    except CheckTimeout:
        kind, detail = "timeout", "exceeded 4 seconds"
    except Exception as exc:
        kind, detail = "exception", f"{type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {kind}: {' '.join(detail.split())[:500]}")
    return False


signal.signal(signal.SIGALRM, timed_out)
x, y = symbols("x y")
delta = DiracDelta(x - y)
f = Sum(delta, (y, 1, 3))
limits = (x, 0, 5)
U = Uniform("U", 0, 2)
G = Geometric("G", S.Half)

# Evaluate every check even when an earlier comparison fails.
results = [
    check("unscaled sum", lambda: integrate(f, limits), 3),
    check("half the sum", lambda: integrate(f / 2, limits), Rational(3, 2)),
    check("twice the sum", lambda: integrate(2 * f, limits), 6),
    check("half inside the sum",
          lambda: integrate(Sum(delta / 2, (y, 1, 3)), limits), Rational(3, 2)),
    check("half the expanded sum",
          lambda: integrate(f.doit() / 2, limits), Rational(3, 2)),
    # Only y = 1 and y = 2 lie below the upper limit.
    check("half the sum with two masses in range",
          lambda: integrate(f / 2, (x, 0, Rational(5, 2))), 1),
    check("half a geometrically weighted infinite sum",
          lambda: integrate(Sum(delta * 2**(-y), (y, 1, oo)) / 2,
                            (x, 0, Rational(5, 2))), Rational(3, 8)),
    # For 0 < U < 1 and 1 < U < 2 the respective cutoffs differ by one.
    check("G >= 2", lambda: P(G >= 2), S.Half),
    check("G >= 3", lambda: P(G >= 3), Rational(1, 4)),
    check("U - G <= -1", lambda: P(U - G <= -1), Rational(3, 8)),
    check("U - G <= 0", lambda: P(U - G <= 0), Rational(3, 4)),
]
raise SystemExit(0 if all(results) else 1)
