import sys, time, signal
from sympy import *

class TO(Exception): pass
def handler(*a): raise TO()
signal.signal(signal.SIGALRM, handler)

def run(label, f, expected=None, limit=60):
    signal.alarm(limit)
    t = time.time()
    try:
        r = f()
        signal.alarm(0)
        v = N(r, 12)
        ok = '' if expected is None else ('OK' if abs(v - N(expected, 12)) < 1e-9 else 'WRONG expected %s' % N(expected, 12))
        print(label, '%.1fs' % (time.time()-t), r, '=', v, ok, flush=True)
    except TO:
        print(label, 'TIMEOUT', flush=True)
    except Exception as e:
        signal.alarm(0)
        print(label, 'EXC', type(e).__name__, e, flush=True)

which = sys.argv[1:] or ['a', 'b', 'c']
x = Symbol('x')
if 'a' in which:
    run('29751 body', lambda: integrate(x**Rational(1, 3)*(1 - x)**Rational(1, 2), (x, 0, 1)), beta(Rational(4, 3), Rational(3, 2)))
    run('29751 comment', lambda: integrate(x**(-Rational(3, 4))*(1 - x)**(-Rational(1, 2)), (x, 0, 1)), beta(Rational(1, 4), Rational(1, 2)))
if 'b' in which:
    X = Symbol("x", positive=True)
    Y = Symbol("y", positive=True)
    z = Symbol("z", real=True)
    run('26477 general', lambda: simplify(Integral(z**(X-1)*(1-z)**(Y-1), (z, 0, 1)).doit()))
    run('26477 x+0.5', lambda: simplify(Integral(z**(X+0.5-1)*(1-z)**(Y-1), (z, 0, 1)).doit()))
    run('26477 x+1/2', lambda: simplify(Integral(z**(X-Rational(1, 2))*(1-z)**(Y-1), (z, 0, 1)).doit()))
    run('26477 sqrt float', lambda: simplify(Integral(z**(X-0.5)*sqrt(1-z), (z, 0, 1)).doit()))
    run('26477 sqrt rational', lambda: simplify(Integral(z**(X-Rational(1, 2))*sqrt(1-z), (z, 0, 1)).doit()))
    run('26477 sqrt rational at X=1', lambda: Integral(z**(1-Rational(1, 2))*sqrt(1-z), (z, 0, 1)).doit(), beta(Rational(3, 2), Rational(3, 2)))
    run('26477 X=2,Y=5/2', lambda: Integral(z**(2+Rational(1, 2)-1)*(1-z)**(Rational(5, 2)-1), (z, 0, 1)).doit(), beta(Rational(5, 2), Rational(5, 2)))
if 'c' in which:
    xr = Symbol("x", real=True)
    run('31365 min', lambda: integrate((xr - 1)**2*sqrt(xr)*sqrt(1 - xr), (xr, 0, 1)), 5*pi/128)
    eb = xr*(1 - xr)*diff((1 - xr)**2, xr)**2*sqrt(xr)*sqrt(1 - xr)
    run('31365 expr_bug', lambda: integrate(eb, (xr, 0, 1)), 7*pi/256)
    run('31365 (1-x)(x-1)^2', lambda: integrate((1 - xr)*(xr - 1)**2*sqrt(xr)*sqrt(1 - xr), (xr, 0, 1)), 7*pi/256)
    run('31365 x(1-x)(x-1)^2', lambda: integrate(xr*(1 - xr)*(xr - 1)**2*sqrt(xr)*sqrt(1 - xr), (xr, 0, 1)), 7*pi/1024)
    xp = Symbol("x", positive=True)
    run('31365 min positive', lambda: integrate((xp - 1)**2*sqrt(xp)*sqrt(1 - xp), (xp, 0, 1)), 5*pi/128)
    run('31365 min plain', lambda: integrate((x - 1)**2*sqrt(x)*sqrt(1 - x), (x, 0, 1)), 5*pi/128)
