import sys, time, signal
from sympy import *
from sympy.core.cache import clear_cache
from sympy.abc import x

class TO(Exception): pass
def handler(*a): raise TO()
signal.signal(signal.SIGALRM, handler)

def timed(label, f, limit=40):
    clear_cache()
    signal.alarm(limit)
    t = time.time()
    try:
        r = f()
        signal.alarm(0)
        print(label, '%.2fs' % (time.time()-t), str(r)[:80], flush=True)
    except TO:
        print(label, 'TIMEOUT >%ds' % limit, flush=True)

which = sys.argv[1:] or ['a', 'b', 'c', 'd']
R = lambda k: CRootOf(x**5 + 11*x - 2, k)
if 'a' in which:
    sol = sum(exp(R(k))*R(k)**5 + 11*exp(R(k))*R(k) - 2*exp(R(k)) for k in range(5))
    print(len(sol.args))
    timed('15743 sol.evalf()', lambda: sol.evalf())
if 'b' in which:
    timed('15743 CRootOf(x**5+11x-2,4).evalf(100)', lambda: R(4).evalf(100))
if 'c' in which:
    a = CRootOf(x**4 + x**3 + x**2 + x + 1, 2)
    b = -1 - exp(2*I*pi/5) - exp(4*I*pi/5) - exp(6*I*pi/5)
    timed('15743 2021 (a-b).evalf()', lambda: (a - b).evalf())
    timed('15743 2021 CRootOf(quartic,2).evalf(100)', lambda: a.evalf(100))
if 'd' in which:
    r = CRootOf(x**12 - 3*x**10 + 9*x**8 - 4*x**6 + 9*x**4 - 3*x**2 + 1, 11)
    timed('28486 r.evalf()', lambda: r.evalf())
    timed('28486 r.evalf(100)', lambda: r.evalf(100), 60)
