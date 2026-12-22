"""Checks for SymPy issue 30234.

integrate(1/(1 + sqrt(1 - x**2)), x, meijerg=True) returns an expression
whose derivative is not the integrand at x = -2 + I/10.
"""
import signal
import sys

from sympy import I, N, Rational, asin, diff, integrate, sqrt, symbols

LIMIT = 14  # seconds per check
x = symbols('x')
f = 1/(1 + sqrt(1 - x**2))
# Written out by hand (x = sin(t)): the derivative of this is f on the whole
# cut plane, so a closed form that is right at the reported point exists.
KNOWN = asin(x) + (sqrt(1 - x**2) - 1)/x
REPORTED = -2 + I/10


class Timeout(Exception):
    pass


def _alarm(signum, frame):
    raise Timeout


def antiderivative():
    return integrate(f, x, meijerg=True)


def compare(get, point):
    """None if d/dx get() equals f at the point, else a description."""
    got = N(diff(get(), x).subs(x, point), 20)
    want = N(f.subs(x, point), 20)
    if not (got.is_number and abs(complex(got) - complex(want)) < 1e-10):
        return "F'(%s) = %s, but the integrand is %s" % (
            point, N(got, 8), N(want, 8))
    return None


CHECKS = [
    ('derivative equals integrand at -2 + 0.1*I',
     lambda: compare(antiderivative, REPORTED)),
    ('control, same antiderivative at 2 - 0.1*I',
     lambda: compare(antiderivative, 2 - I/10)),
    ('control, same antiderivative at -0.5 + 0.1*I',
     lambda: compare(antiderivative, -Rational(1, 2) + I/10)),
    ('control, hand-derived antiderivative at -2 + 0.1*I',
     lambda: compare(lambda: KNOWN, REPORTED)),
]


def main():
    signal.signal(signal.SIGALRM, _alarm)
    bad = False
    for name, check in CHECKS:
        signal.alarm(LIMIT)
        try:
            detail = check()
            kind = 'wrong-result'
        except Timeout:
            kind, detail = 'timeout', 'no result in %d s' % LIMIT
        except Exception as e:
            kind = 'exception'
            detail = ' '.join(('%s: %s' % (type(e).__name__, e)).split())
        finally:
            signal.alarm(0)
        if detail is None:
            print('OK [%s]' % name)
        else:
            bad = True
            print('BUG [%s] %s: %s' % (name, kind, detail))
    return int(bad)


if __name__ == '__main__':
    sys.exit(main())
