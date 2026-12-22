"""Checks for SymPy issue 30782: MGF and characteristic function of QuadraticU.

X = QuadraticU('X', 1, 3) has the documented density 12/(b-a)**3*(x-(a+b)/2)**2
= 3/2*(x-2)**2 on [1, 3].  Every expected value is an integral against that
density, written out here independently of sympy.stats.
"""
import signal
import sys

import mpmath as mp
from sympy import Integer, N, Rational, integrate, symbols
from sympy.stats import (E, QuadraticU, Uniform, characteristic_function,
                         density, moment, moment_generating_function, variance)

LIMIT = 8  # seconds per check
x = symbols('x', real=True)
X = QuadraticU('X', 1, 3)
failed = False


class TimeOut(BaseException):
    pass


def on_alarm(signum, frame):
    raise TimeOut


def transform(z):
    """E(exp(z*X)) by quadrature of the density."""
    return mp.quad(lambda y: mp.exp(z*y)*1.5*(y - 2)**2, [1, 2, 3])


def exact(got, want):
    return got == want


def close(got, want):
    return abs(mp.mpmathify(N(got)) - want) < 1e-8


def check(name, compute, want, same):
    global failed
    signal.alarm(LIMIT)
    try:
        got = compute()
        ok = same(got, want)
        line = None if ok else 'wrong-result: got %s, expected %s' % (got, want)
    except TimeOut:
        line = 'timeout: no result in %d s' % LIMIT
    except Exception as e:
        line = 'exception: %s: %s' % (type(e).__name__, e)
    finally:
        signal.alarm(0)
    if line is None:
        print('OK [%s]' % name)
    else:
        failed = True
        print('BUG [%s] %s' % (name, ' '.join(line.split())))


signal.signal(signal.SIGALRM, on_alarm)

check('E of QuadraticU(1, 3)', lambda: E(X), Integer(2), exact)
check('variance of QuadraticU(1, 3)', lambda: variance(X), Rational(3, 5), exact)
# E(X**2) = variance + mean**2 = 3/5 + 4
check('second moment of QuadraticU(1, 3)', lambda: moment(X, 2),
      Rational(23, 5), exact)
check('MGF of QuadraticU(1, 3) at 0.3',
      lambda: N(moment_generating_function(X)(Rational(3, 10))),
      transform(mp.mpf(3)/10), close)
check('characteristic function of QuadraticU(1, 3) at 1',
      lambda: N(characteristic_function(X)(Integer(1))), transform(1j), close)

# The density is right: integrating it directly gives the correct mean.
check('control, mean by integrating the density',
      lambda: integrate(x*density(X)(x), (x, 1, 3)), Integer(2), exact)
# The same MGF-based route in E is right for another distribution.
check('control, E of Uniform(1, 3)', lambda: E(Uniform('U', 1, 3)),
      Integer(2), exact)

sys.exit(1 if failed else 0)
