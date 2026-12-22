"""SymPy issue 30783: moment generating function of Gompertz has a sign error.

Expected values are mpmath quadratures of the documented density
b*eta*exp(b*x)*exp(eta)*exp(-eta*exp(b*x)) on [0, oo), with b=1, eta=2.
"""
import signal
import sys

import mpmath as mp
from sympy import Rational, N, symbols
from sympy.stats import E, Gompertz, moment_generating_function, variance

B, ETA = 1, 2
LIMIT = 12  # seconds per check


class Timeout(Exception):
    pass


def on_alarm(signum, frame):
    raise Timeout


def expectation(g):
    # The density is below exp(-5000) at x = 8, so the tail is negligible.
    def integrand(x):
        return g(x)*B*ETA*mp.exp(B*x + ETA - ETA*mp.exp(B*x))
    return mp.quad(integrand, [0, 0.25, 0.5, 1, 2, 4, 8])


def mgf_at(value):
    t = symbols('t')
    return moment_generating_function(Gompertz('X', B, ETA))(t).subs(t, value)


def mean():
    return E(Gompertz('X', B, ETA)), expectation(lambda x: x)


def mgf_half():
    return mgf_at(Rational(1, 2)), expectation(lambda x: mp.exp(x/2))


def mgf_zero():
    return mgf_at(0), mp.mpf(1)


def var():
    m = expectation(lambda x: x)
    return variance(Gompertz('X', B, ETA)), expectation(lambda x: (x - m)**2)


CHECKS = [
    ("mean of Gompertz(1, 2)", mean),
    ("MGF of Gompertz(1, 2) at t=0.5", mgf_half),
    ("control, MGF at t=0 is 1", mgf_zero),
    ("control, variance of Gompertz(1, 2)", var),
]


def main():
    signal.signal(signal.SIGALRM, on_alarm)
    failed = False
    for name, func in CHECKS:
        signal.alarm(LIMIT)
        try:
            got, want = func()
            got = complex(N(got))
            problem = None
            if not abs(got - complex(want)) < 1e-9:
                shown = got.real if got.imag == 0 else got
                problem = "wrong-result: got %s, quadrature of the density gives %s" % (
                    shown, mp.nstr(want, 15))
        except Timeout:
            problem = "timeout: no result in %d s" % LIMIT
        except Exception as exc:
            text = " ".join(str(exc).split())
            problem = "exception: %s: %s" % (type(exc).__name__, text)
        finally:
            signal.alarm(0)
        if problem:
            failed = True
            print("BUG [%s] %s" % (name, problem))
        else:
            print("OK [%s]" % name)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
