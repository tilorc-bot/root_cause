"""Checks for SymPy issue 30643.

y*y'**2 - (y - x)*y' - x = (x + y*y')*(y' - 1), so y' = 1 or y' = -x/y; the
solutions are the lines y = x + c and the circles x**2 + y**2 = c.
A point symmetry xi*d/dx + eta*d/dy of the equation has to satisfy the
linearised symmetry condition
    eta_x + (eta_y - xi_x)*p - xi_y*p**2 - xi*h_x - eta*h_y = 0 at p = h
for both roots h.  It is evaluated here without infinitesimals/checkinfsol.
"""
import signal
import sys

from sympy import Function, S, Symbol, simplify
from sympy.solvers.ode import checkinfsol
from sympy.solvers.ode.lie_group import infinitesimals

x, Y = Symbol('x'), Symbol('Y')
y = Function('y')(x)
dy = y.diff(x)
xi = Function('xi')(x, y)
eta = Function('eta')(x, y)

EQ = y*dy**2 - (y - x)*dy - x
ROOTS = [S.One, -x/Y]
TRANSLATION = {xi: S.Zero, eta: S.One}   # y -> y + e
SCALING = {xi: x, eta: y}                # (x, y) -> (k*x, k*y)

failed = False


class Timeout(Exception):
    pass


def on_alarm(signum, frame):
    raise Timeout


def check(name, func, seconds=12):
    """func returns None when the behaviour is right, else a description."""
    global failed
    signal.alarm(seconds)
    try:
        detail = func()
        kind = 'wrong-result'
    except Timeout:
        kind, detail = 'timeout', 'no result after %d s' % seconds
    except Exception as e:
        kind, detail = 'exception', '%s: %s' % (type(e).__name__, e)
    finally:
        signal.alarm(0)
    if detail is None:
        print('OK [%s]' % name)
    else:
        failed = True
        print('BUG [%s] %s: %s' % (name, kind, ' '.join(detail.split())))


def residuals(gen):
    """Residual of the symmetry condition on each root y' = h."""
    a, b = [S(gen[k]).subs(y, Y) for k in (xi, eta)]
    return [simplify(b.diff(x) + (b.diff(Y) - a.diff(x))*h
                     - a.diff(Y)*h**2 - a*h.diff(x) - b*h.diff(Y))
            for h in ROOTS]


def returned_generators():
    try:
        gens = infinitesimals(EQ, y)
    except NotImplementedError:
        return None   # documented "could not be found": no wrong generator
    for gen in gens:
        res = residuals(gen)
        if any(r != 0 for r in res):
            return ("infinitesimals returned xi=%s, eta=%s; symmetry condition "
                    "leaves %s for y'=1 and %s for y'=-x/Y (Y = y(x)), both "
                    "should be 0" % (gen[xi], gen[eta], res[0], res[1]))
    return None


def verdict_of_checkinfsol(eq, gen, expected):
    def func():
        got = checkinfsol(eq, [gen], y)
        if bool(got[0][0]) is not expected:
            return ('checkinfsol gave %s for xi=%s, eta=%s, expected %s'
                    % (got, gen[xi], gen[eta], expected))
        return None
    return func


signal.signal(signal.SIGALRM, on_alarm)

check('infinitesimals returns symmetries of the equation',
      returned_generators)
check('checkinfsol rejects the translation in y',
      verdict_of_checkinfsol(EQ, TRANSLATION, False))
check('control, checkinfsol accepts the scaling symmetry',
      verdict_of_checkinfsol(EQ, SCALING, True))
check("control, translation rejected for x + y*y' alone",
      verdict_of_checkinfsol(x + y*dy, TRANSLATION, False))

sys.exit(1 if failed else 0)
