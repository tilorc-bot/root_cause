"""SymPy issue 30442: integrate(..., manual=True) gives 0 for a positive integrand.

With a = x + pi/4 and b = 2*x + pi/4, a + b = 3*x + pi/2, so
    -1/(cot(a)*cot(b) - 1) = sin(a)*sin(b)/sin(3*x) = 1/2 + cos(x)/(2*sin(3*x))
which has the antiderivative x/2 + log(sin(x))/6 - log(3 - 4*sin(x)**2)/12 on
[pi/6, pi/4]. The integral is therefore pi/24 + log(2)/6 = 0.246424...
"""
import signal
import sys

import mpmath
from sympy import Integral, cos, cot, integrate, pi, sin, symbols

x = symbols('x')
f = -1/(cot(x + pi/4)*cot(2*x + pi/4) - 1)
f_rewritten = (1 + cos(x)/sin(3*x))/2
expected = mpmath.pi/24 + mpmath.log(2)/6
failed = False


class Timeout(Exception):
    pass


def on_alarm(signum, frame):
    raise Timeout


signal.signal(signal.SIGALRM, on_alarm)


def check(name, compute, seconds=15):
    global failed
    signal.alarm(seconds)
    try:
        value = compute()
        number = complex(value.evalf(15))
        if abs(number - complex(expected)) < 1e-9:
            problem = None
        else:
            problem = 'wrong-result: got %s, expected pi/24 + log(2)/6 = %s' % (
                value, mpmath.nstr(expected, 10))
    except Timeout:
        problem = 'timeout: no result in %d s' % seconds
    except Exception as e:
        problem = 'exception: %s: %s' % (type(e).__name__, e)
    finally:
        signal.alarm(0)
    if problem is None:
        print('OK [%s]' % name)
    else:
        failed = True
        print('BUG [%s] %s' % (name, ' '.join(problem.split())))


limits = (x, pi/6, pi/4)
check('definite integral with manual=True',
      lambda: integrate(f, limits, manual=True))
check('control, numerical value of the unevaluated Integral',
      lambda: Integral(f, limits).evalf(15))
check('control, manual=True on the integrand without cot',
      lambda: integrate(f_rewritten, limits, manual=True))
sys.exit(1 if failed else 0)
