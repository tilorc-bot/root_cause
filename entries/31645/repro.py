"""Check conditioning on empty events and on nearby nonempty events."""

import signal

from sympy import Eq, Rational, S, oo, pi, sqrt
from sympy.stats import Bernoulli, Die, E, Normal, P, Poisson, density, given, variance


def timed_out(signum, frame):
    raise TimeoutError("exceeded 2 seconds")


def check(name, compute, expected):
    # For an empty conditioning event either nan or ValueError signals
    # that there is no conditional law. No particular message is required.
    undefined = expected is S.NaN
    failure = None
    signal.alarm(2)
    try:
        actual = compute()
        if actual != expected:
            wanted = "nan or ValueError" if undefined else expected
            failure = ("wrong-result", f"gave {actual}, expected {wanted}")
    except TimeoutError as exc:
        failure = ("timeout", str(exc) or "timed out")
    except Exception as exc:
        if not (undefined and isinstance(exc, ValueError)):
            failure = ("exception", f"{type(exc).__name__}: {exc}")
    finally:
        signal.alarm(0)

    if failure is None:
        print(f"OK [{name}]")
        return True
    kind, detail = failure
    detail = " ".join(detail.split())[:500].rstrip()
    print(f"BUG [{name}] {kind}: {detail}")
    return False


D = Die("D", 6)
N = Normal("N", 0, 1)
M = Normal("M", 3, 1)
X = Poisson("X", 2)
B = Bernoulli("B", 0)


def die_density(condition):
    # Stop if a step already signalled an undefined distribution.
    rv = given(D, condition)
    if rv is S.NaN:
        return rv
    law = density(rv)
    return law if law is S.NaN else law.dict


cases = [
    ("P(D > 6, D > 6)", lambda: P(D > 6, D > 6), S.NaN),
    ("P(D > 3, D > 6)", lambda: P(D > 3, D > 6), S.NaN),
    ("E(D, D > 6)", lambda: E(D, D > 6), S.NaN),
    ("E(D + 10, D > 6)", lambda: E(D + 10, D > 6), S.NaN),
    ("variance(D, D > 6)", lambda: variance(D, D > 6), S.NaN),
    ("given(D, D > 6)", lambda: given(D, D > 6), S.NaN),
    ("density(given(D, D > 6)).dict", lambda: die_density(D > 6), S.NaN),
    ("P(N > 0, N > oo)", lambda: P(N > 0, N > oo), S.NaN),
    ("E(N, N > oo)", lambda: E(N, N > oo), S.NaN),

    # The opposite end of the die, a nonzero normal mean, and a count.
    ("E(D, D < 1)", lambda: E(D, D < 1), S.NaN),
    ("E(M, M > oo)", lambda: E(M, M > oo), S.NaN),
    ("P(X > 0, X < 0)", lambda: P(X > 0, X < 0), S.NaN),

    # The Bernoulli table includes the outcome 1 with mass zero.
    ("P(B > 0, B > 0)", lambda: P(B > 0, B > 0), S.NaN),
    ("E(B, B > 0)", lambda: E(B, B > 0), S.NaN),

    # An impossible target has probability zero under a valid law.
    ("P(D > 6)", lambda: P(D > 6), 0),
    ("P(N > oo)", lambda: P(N > oo), 0),
    ("P(D > 6, D > 5)", lambda: P(D > 6, D > 5), 0),
    ("P(D > 5, D > 5)", lambda: P(D > 5, D > 5), 1),

    # Given D > 4, faces 5 and 6 are equally likely.
    ("P(D > 5, D > 4)", lambda: P(D > 5, D > 4), S.Half),
    ("E(D, D > 4)", lambda: E(D, D > 4), Rational(11, 2)),
    ("E(D + 10, D > 4)", lambda: E(D + 10, D > 4), Rational(31, 2)),
    ("variance(D, D > 4)", lambda: variance(D, D > 4), Rational(1, 4)),
    ("density(given(D, D > 4)).dict", lambda: die_density(D > 4),
     {5: S.Half, 6: S.Half}),

    # The positive half of a standard normal has mean 2 times its density at 0.
    ("P(N > 0, N > 0)", lambda: P(N > 0, N > 0), 1),
    ("E(N, N > 0)", lambda: E(N, N > 0), sqrt(2/pi)),
    # Fixing N at a point of positive density is distinct from an empty event.
    ("E(N, Eq(N, 2))", lambda: E(N, Eq(N, 2)), 2),
]

signal.signal(signal.SIGALRM, timed_out)
results = [check(*case) for case in cases]
raise SystemExit(0 if all(results) else 1)
