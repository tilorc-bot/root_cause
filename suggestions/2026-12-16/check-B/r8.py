from sympy import *
x, y = symbols('x y')
def show(label, f):
    try:
        print(label, f())
    except Exception as e:
        print(label, 'EXC', type(e).__name__, e)

show('17594 nonlinsolve', lambda: nonlinsolve([2**x + 2**y - 3, 4**x + 4**y - 5], [x, y]))
show('17594 solve', lambda: solve((2**x + 2**y - 3, 4**x + 4**y - 5)))
show('29315 nonlinsolve', lambda: nonlinsolve([x+y-4, 2**x+2**y-10], x, y))
m, n = symbols('m n', real=True)
show('30849 nonlinsolve', lambda: nonlinsolve([2**m - 2**(2*n), 4*2**m - 2**(4*n)], m, n))
xr, yr = symbols('x y', real=True)
show('17594 real', lambda: nonlinsolve([2**xr + 2**yr - 3, 4**xr + 4**yr - 5], [xr, yr]))
show('29315 real', lambda: nonlinsolve([xr+yr-4, 2**xr+2**yr-10], xr, yr))
