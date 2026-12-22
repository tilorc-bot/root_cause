"""Checks for SymPy issue 30784: cdf of LogitNormal outside its support (0, 1)."""
import signal
import sys

import mpmath as mp
from sympy import N, Rational, sympify
from sympy.stats import LogitNormal, cdf


class Timeout(Exception):
    pass


def on_alarm(signum, frame):
    raise Timeout


def expected_inside(q):
    """P(X <= q) for 0 < q < 1, by integrating the density for mu=1, s=2."""
    def pdf(t):
        return (mp.exp(-(mp.log(t/(1 - t)) - 1)**2/8)
                / (2*mp.sqrt(2*mp.pi)*t*(1 - t)))
    return mp.quad(pdf, [0, 0.001, 0.01, 0.05, 0.1, q])


def check(name, point, expected):
    signal.alarm(12)
    try:
        value = sympify(cdf(LogitNormal('X', 1, 2))(point))
        number = N(value)
        want = expected()
        try:
            ok = abs(complex(number) - complex(want)) < 1e-9
        except TypeError:  # not a number
            ok = False
        if ok:
            line = "OK [%s]" % name
        else:
            line = "BUG [%s] wrong-result: cdf(X)(%s) = %s, expected %s" % (
                name, point, number, mp.nstr(mp.mpf(want), 10))
    except Timeout:
        ok, line = False, "BUG [%s] timeout: no result in 12 s" % name
    except Exception as e:
        ok = False
        line = "BUG [%s] exception: %s: %s" % (
            name, type(e).__name__, " ".join(str(e).split()))
    finally:
        signal.alarm(0)
    print(line)
    return ok


signal.signal(signal.SIGALRM, on_alarm)
results = [
    check("cdf above the support, x = 2", 2, lambda: 1),
    check("cdf below the support, x = -1", -1, lambda: 0),
    check("control, cdf inside the support, x = 0.25", Rational(1, 4),
          lambda: expected_inside(mp.mpf(1)/4)),
    check("control, cdf inside the support, x = 0.75", Rational(3, 4),
          lambda: expected_inside(mp.mpf(3)/4)),
]
sys.exit(0 if all(results) else 1)
