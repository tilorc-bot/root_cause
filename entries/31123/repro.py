import signal
import sys

from sympy import Symbol, log, oo, pi, simplify, sqrt
from sympy.stats import E, LogLogistic, density, variance


class CheckTimeout(BaseException):
    pass


def alarm_handler(signum, frame):
    raise CheckTimeout


def check(name, compute, expected):
    signal.alarm(4)
    try:
        value = compute()
        if value == expected or simplify(value - expected) == 0:
            print(f"OK [{name}]")
            return True
        detail = f"wrong-result: gave {value}, expected {expected}"
    except CheckTimeout:
        detail = "timeout: exceeded 4 seconds"
    except Exception as exc:
        detail = f"exception: {type(exc).__name__}: {exc}"
    finally:
        signal.alarm(0)
    print(f"BUG [{name}] {' '.join(detail.split())[:500]}")
    return False


signal.signal(signal.SIGALRM, alarm_handler)
X = LogLogistic("X", 1, 3)
Y = LogLogistic("Y", 2, 4)
Z = LogLogistic("Z", 1, 1)
x = Symbol("x", positive=True)

# For scale a and shape b, t = (x/a)**b gives probability dt/(1+t)**2.
# For 0 < k < b the kth moment is a**k * (pi*k/b) / sin(pi*k/b).
# For k >= b the tail integral diverges. Symmetry under t -> 1/t
# gives E(log(t)) = 0, so the expected log is log(a) for all b > 0.
mean_x = 2*sqrt(3)*pi/9
second_x = 4*sqrt(3)*pi/9
mean_y = pi/sqrt(2)
second_y = 2*pi

results = [
    check("moments: E(X)", lambda: E(X), mean_x),
    check("moments: E(X**2)", lambda: E(X**2), second_x),
    check("moments: E(Y**2) at scale 2 and shape 4", lambda: E(Y**2), second_y),
    check("moments: E(X**3) at the shape", lambda: E(X**3), oo),
    check("moments: E(X**4) above the shape", lambda: E(X**4), oo),
    check("logarithm: E(log(X))", lambda: E(log(X)), 0),
    check("logarithm: E(log(Y)) at scale 2", lambda: E(log(Y)), log(2)),
    check("logarithm: E(log(Z)) at shape 1", lambda: E(log(Z)), 0),
    check("linearity: E(2*X)", lambda: E(2*X), 2*mean_x),
    check("linearity: E(X + 1)", lambda: E(X + 1), mean_x + 1),
    check("linearity: distribution expectation of x + 1",
          lambda: density(X).expectation(x + 1, x), mean_x + 1),
    check("variance: variance(X)", lambda: variance(X), second_x - mean_x**2),
    check("variance: variance(Y) at scale 2 and shape 4",
          lambda: variance(Y), second_y - mean_y**2),
]
sys.exit(0 if all(results) else 1)
