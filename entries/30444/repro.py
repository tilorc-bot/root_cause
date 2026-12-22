"""Checks for SymPy issue 30444: Integral(...) evaluated on construction.

Integral is documented as "Represents unevaluated integral" and its constructor
as "Create an unevaluated integral".  An integral counts as unevaluated here if
an Integral object is left in it, either around the integrand or inside its
components (as for vectors), so both designs are accepted.
"""
import sys

from sympy import Integral, Quaternion, S, cos, sin, symbols
from sympy.vector import CoordSys3D

x, y = symbols('x y')
N = CoordSys3D('N')
q = Quaternion(x, x**2, sin(x), 1)
v = x*N.i + x**2*N.j + y*N.k

failed = False


def one_line(e):
    return ' '.join(str(e).split())


def check(name, func):
    """func returns None when all is well, otherwise what is wrong."""
    global failed
    try:
        problem = func()
    except Exception as e:
        problem = 'exception: %s: %s' % (type(e).__name__, one_line(e))
    else:
        if problem is not None:
            problem = 'wrong-result: ' + one_line(problem)
    if problem is None:
        print('OK [%s]' % name)
    else:
        failed = True
        print('BUG [%s] %s' % (name, problem))


def unevaluated(f, limit):
    r = Integral(f, limit)
    if not r.has(Integral):
        return 'Integral(%s, %s) was evaluated without doit(): %s' % (
            f, limit, r)


def value(f, limit, expected):
    # An already evaluated result is unchanged by doit(), so this checks the
    # value alone, whether or not the constructor evaluates.
    r = Integral(f, limit).doit()
    if r != expected:
        return 'got %s, expected %s' % (r, expected)


definite = (x, 0, 1)

check('Quaternion: indefinite Integral stays unevaluated',
      lambda: unevaluated(q, x))
check('Quaternion: definite Integral stays unevaluated',
      lambda: unevaluated(q, definite))
check('Quaternion: control, value after doit',
      lambda: value(q, definite,
                    Quaternion(S.Half, S.One/3, 1 - cos(1), 1)))
check('Vector: control, definite Integral stays unevaluated',
      lambda: unevaluated(v, definite))
check('Vector: control, value after doit',
      lambda: value(v, definite, N.i/2 + N.j/3 + y*N.k))

sys.exit(1 if failed else 0)
