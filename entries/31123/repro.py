"""Check expectations against moments derived from the log-logistic density."""

import signal
from time import monotonic

from sympy import S, log, oo, pi, simplify, sqrt
from sympy.stats import E, LogLogistic, density, variance
from sympy.stats.crv import SingleContinuousDistribution


class CheckTimeout(BaseException):
    pass


def timed_out(signum, frame):
    raise CheckTimeout


signal.signal(signal.SIGALRM, timed_out)
deadline = monotonic() + 54
failed = False


def check(name, compute, expected, limit=4):
    global failed
    seconds = min(limit, deadline - monotonic())
    try:
        if seconds <= 0:
            raise CheckTimeout
        signal.setitimer(signal.ITIMER_REAL, seconds)
        actual = compute()
        if expected is oo:
            # LogLogistic uses NaN for a nonexistent mean. Either convention
            # for divergence rules out a spurious finite moment.
            correct = actual in (oo, S.NaN)
        else:
            correct = simplify(actual - expected) == 0
        if correct:
            print(f"OK [{name}]")
            return
        kind = "wrong-result"
        detail = f"gave {actual}, expected {expected}"
    except CheckTimeout:
        kind = "timeout"
        detail = f"exceeded {max(seconds, 0):.1f} seconds"
    except Exception as exc:
        kind = "exception"
        detail = f"{type(exc).__name__}: {exc}"
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    failed = True
    detail = " ".join(detail.split())
    if len(detail) > 500:
        detail = detail[:497] + "..."
    print(f"BUG [{name}] {kind}: {detail}")


# For scale a and shape b, t = (x/a)**b has density 1/(1+t)**2.
# Thus E(X**k) = a**k * B(1+k/b, 1-k/b) for |k| < b.
X = LogLogistic("X", 1, 3)
mean = 2*sqrt(3)*pi/9
second = 4*sqrt(3)*pi/9
var = second - mean**2
check("E(X)", lambda: E(X), mean)
check("E(X**2)", lambda: E(X**2), second)
check("E(log(X))", lambda: E(log(X)), 0)
check("E(2*X)", lambda: E(2*X), 2*mean)
check("variance(X)", lambda: variance(X), var, limit=12)

x = X.symbol
check("E(X + 1)", lambda: E(X + 1), mean + 1)
check("distribution expectation of x + 1",
      lambda: density(X).expectation(x + 1, x), mean + 1)
check("E(X**3) at the divergence threshold", lambda: E(X**3), oo)
Y = LogLogistic("Y", 2, 4)
check("E(Y**3) with scale 2 and shape 4", lambda: E(Y**3), 6*sqrt(2)*pi)

# log(Z/2) has a symmetric distribution even though Z has no finite mean.
Z = LogLogistic("Z", 2, 1)
check("E(log(Z)) with scale 2 and shape 1", lambda: E(log(Z)), log(2))

# Exercise the generic integrations mentioned in the issue without changing
# the distribution class. The centered integral can be very slow.
def generic(expr):
    return SingleContinuousDistribution.expectation(density(X), expr, x)


check("generic second moment", lambda: generic(x**2), second)
check("generic variance", lambda: generic((x - mean)**2), var, limit=53)

raise SystemExit(int(failed))
