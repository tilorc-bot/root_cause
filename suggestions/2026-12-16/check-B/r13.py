import sys, time, signal
from sympy import *

class TO(Exception): pass
def handler(*a): raise TO()
signal.signal(signal.SIGALRM, handler)

def resid(label, f, F, x, pts, limit=60):
    signal.alarm(limit)
    try:
        dF = diff(F, x)
        out = []
        for p in pts:
            out.append((p, N(f.subs(x, p) - dF.subs(x, p), 6)))
        signal.alarm(0)
        print(label, out, flush=True)
    except TO:
        print(label, 'TIMEOUT', flush=True)
    except Exception as e:
        signal.alarm(0)
        print(label, 'EXC', type(e).__name__, e, flush=True)

def integ(f, *a, **k):
    signal.alarm(120)
    try:
        r = integrate(f, *a, **k)
    finally:
        signal.alarm(0)
    return r

x, a = symbols('x a')
# 23566
f = 1/sqrt(x**2 - 1)
F = integ(f, x, meijerg=True); print('23566 meijerg F =', F)
resid('23566 meijerg', f, F, x, [-2, Rational(-3, 2), 2, S.Half, Rational(-1, 2)])
F = integ(f, x); print('23566 default F =', F)
resid('23566 default', f, F, x, [-2, 2])
print('23566 def meijerg', N(integ(f, (x, -2, -1), meijerg=True)), 'expected', N(Integral(f, (x, -2, -1))))
# 30231
f = sqrt(x**2 - 9)/x
F = integ(f, x); print('30231 F =', F)
resid('30231', f, F, x, [-4, 4, -5])
# 30234
f = 1/(1 + sqrt(1 - x**2))
F = integ(f, x, meijerg=True); print('30234 F =', F)
resid('30234 meijerg', f, F, x, [-2 + I/10, 2 + I/10, Rational(1, 2), Rational(-1, 2), -2, 2])
# 30236 first
f = x**2/sqrt(a**2 - x**2)
F = integ(f, x); print('30236a F =', F)
resid('30236a', f.subs(a, 2), F.subs(a, 2), x, [-3, 3, 1, -1])
# 30236 second
f = 1/(x*sqrt(x**2 - a**2))
F = integ(f, x); print('30236b F =', F)
resid('30236b a=2', f.subs(a, 2), F.subs(a, 2), x, [-3, 3])
ap = symbols('a', positive=True)
f = 1/(x*sqrt(x**2 - ap**2))
F = integ(f, x); print('30236b apos F =', F)
resid('30236b apos a=2', f.subs(ap, 2), F.subs(ap, 2), x, [-3, 3])
