"""SymPy issue 30593: Sum((-1)**k*binomial(n, k), (k, 0, n)).doit() is 0, wrong at n = 0.

By the binomial theorem the sum is (1 - 1)**n: 1 at n = 0 and 0 for n >= 1.
Any form of the answer (Piecewise, 0**n, KroneckerDelta, unevaluated Sum) is
accepted, as long as it has the right value once n is substituted.
"""
import signal
import sys
from math import comb

from sympy import Sum, binomial, symbols

n, k = symbols('n k', integer=True, nonnegative=True)
S = Sum((-1)**k*binomial(n, k), (k, 0, n))


def brute(nn):
    return sum((-1)**kk*comb(nn, kk) for kk in range(nn + 1))


def doit_then_subs(values):
    closed = S.doit()
    return [(nn, closed.subs(n, nn).doit(), closed) for nn in values]


def subs_then_doit(values):
    return [(nn, S.subs(n, nn).doit(), S) for nn in values]


class Timeout(Exception):
    pass


def on_alarm(signum, frame):
    raise Timeout


def check(name, compute, values):
    signal.alarm(15)
    try:
        bad = ["n=%s: got %s, expected %s (from %s)" % (nn, got, brute(nn), src)
               for nn, got, src in compute(values) if got != brute(nn)]
        line = "wrong-result: " + "; ".join(bad) if bad else None
    except Timeout:
        line = "timeout: no result in 15 s"
    except Exception as e:
        line = "exception: %s: %s" % (type(e).__name__, e)
    finally:
        signal.alarm(0)
    if line is None:
        print("OK [%s]" % name)
        return True
    print("BUG [%s] %s" % (name, " ".join(line.split())))
    return False


signal.signal(signal.SIGALRM, on_alarm)
results = [
    check("symbolic sum evaluated at n=0", doit_then_subs, [0]),
    check("control, symbolic sum evaluated at n=1 to 3", doit_then_subs, [1, 2, 3]),
    check("control, n=0 substituted before doit", subs_then_doit, [0]),
]
sys.exit(0 if all(results) else 1)
