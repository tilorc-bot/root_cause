import sys, time, signal
from sympy import *

class TO(Exception): pass
def handler(*a): raise TO()
signal.signal(signal.SIGALRM, handler)

def guard(label, fn, limit=120):
    signal.alarm(limit)
    try:
        r = fn()
        signal.alarm(0)
        return r
    except TO:
        print(label, 'TIMEOUT', flush=True)
    except Exception as e:
        signal.alarm(0)
        print(label, 'EXC', type(e).__name__, e, flush=True)

def resid(label, f, F, x, pts):
    dF = diff(F, x)
    print(label, [(p, N(f.subs(x, p) - dF.subs(x, p), 6)) for p in pts], flush=True)

x = symbols('x')
f = 1/x/sqrt(x*x - 1)
r = guard('18060 definite', lambda: integrate(f, (x, -oo, -2)))
print('18060 definite', r, 'expected', -pi/6, flush=True)
F = guard('18060 F', lambda: integrate(f, x)); print('18060 F', F)
resid('18060', f, F, x, [-2, Rational(-333, 64), 2])
r = guard('18060 finite', lambda: integrate(f, (x, -3, -2)))
print('18060 finite [-3,-2]', r, N(r) if r is not None else None, 'expected', N(Integral(f, (x, -3, -2))), flush=True)

f = 1/(x*sqrt(x**2 - 2))
F = guard('30319 5a F', lambda: integrate(f, x)); print('30319 5a F', F)
resid('30319 5a', f, F, x, [Rational(-333, 64), -2, 2])
f = sqrt(x**2 - 1)/x
F = guard('30319 5b F', lambda: integrate(f, x)); print('30319 5b F', F)
resid('30319 5b', f, F, x, [Rational(-333, 64), -2, 2])
f = x**2*cos(acsc(x))
F = guard('30319 5c F', lambda: integrate(f, x)); print('30319 5c F', F)
resid('30319 5c', f, F, x, [Rational(-333, 64), -2, 2])
