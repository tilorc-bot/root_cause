import time, signal
from sympy import *
from sympy.calculus.util import function_range
from sympy.solvers.inequalities import solve_univariate_inequality
class TO(Exception): pass
def h(*a): raise TO()
signal.signal(signal.SIGALRM, h)
x, y = symbols('x y', real=True)
def run(l, f, t=60):
    signal.alarm(t); t0=time.time()
    try: r=f()
    except TO: r='TIMEOUT'
    except Exception as e: r='EXC %s %s'%(type(e).__name__, str(e)[:150])
    signal.alarm(0); print(l, '%.1fs'%(time.time()-t0), r, flush=True)
run('integral', lambda: Integral(Abs(cos(x + y)), y).doit())
run('integrate', lambda: integrate(Abs(cos(x + y)), y))
run('definite 0..pi', lambda: integrate(Abs(cos(x + y)), (y, 0, pi)))
run('function_range', lambda: function_range(cos(x + y), y, Interval(0, 2*pi)))
run('sui', lambda: solve_univariate_inequality(cos(x + y) >= 0, y))
run('solveset', lambda: solveset(cos(x+y) >= 0, y, Reals))
