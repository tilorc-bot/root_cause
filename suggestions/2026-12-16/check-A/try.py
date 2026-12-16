import signal, sys, traceback
from sympy import *
from sympy.solvers.inequalities import solve_univariate_inequality

class TO(Exception): pass
def _h(*a): raise TO()
signal.signal(signal.SIGALRM, _h)

def run(label, fn, t=40):
    signal.alarm(t)
    try:
        r = fn()
        print(label, '=>', r, flush=True)
    except TO:
        print(label, '=> TIMEOUT', t, flush=True)
    except Exception as e:
        print(label, '=> EXC', type(e).__name__, str(e).strip()[:200], flush=True)
    finally:
        signal.alarm(0)

sec = sys.argv[1:] or ['1','2','3','4','5','6','7']

if '1' in sec:
    for kw in [{}, {'real': True}]:
        x, y = symbols('x y', **kw)
        eqs = (-y**2 + log(y**2/x) + 2, -2*x*y + 2*x/y)
        def f():
            s = nonlinsolve(eqs, (x, y))
            res = [[simplify(e.subs({x: p[0], y: p[1]})) for e in eqs] for p in s] if isinstance(s, FiniteSet) else None
            return s, res
        run('R1 nonlinsolve %s' % kw, f)
        run('R1 solve manual %s' % kw, lambda: solve(eqs, manual=True))
        run('R1 solve default %s' % kw, lambda: solve(eqs, [x, y], dict=True))

if '2' in sec:
    x, y = symbols('x y', real=True)
    n = Symbol('n')
    run('R2 intersection', lambda: Intersection(Interval(0, 2*pi), ImageSet(Lambda(n, 2*n*pi - x), Integers)))
    def g():
        r = Integral(Abs(cos(x + y)), y).doit()
        return r, type(r).__name__
    run('R2 integral', g, 90)

if '3' in sec:
    from itertools import islice
    u = Union(Range(0, 5), Range(3, 8))
    run('R3 list', lambda: (list(u), sum(u)))
    run('R3 inf', lambda: list(islice(Union(Range(0, oo, 2), Range(0, oo, 3)), 8)))

if '4' in sec:
    x = symbols('x')
    f = 1/(x*sqrt(1 - log(x)**2))
    run('R4 definite', lambda: integrate(f, (x, 1, E)))
    run('R4 indefinite', lambda: integrate(f, x))
    xp = Symbol('x', positive=True)
    fp = 1/(xp*sqrt(1 - log(xp)**2))
    run('R4 definite x>0', lambda: integrate(fp, (xp, 1, E)))
    run('R4 indefinite x>0', lambda: integrate(fp, xp))
    run('R4 manual', lambda: integrate(f, (x, 1, E), manual=True))
    run('R4 subs u', lambda: Integral(f, (x, 1, E)).transform(log(x), Symbol('u')).doit())
    run('R4 numeric', lambda: Integral(f, (x, 1, E)).evalf(15))

if '5' in sec:
    x = symbols('x')
    run('R5 25052 Abs', lambda: integrate(Abs(cos(x)), (x, -pi/2, 0)))
    run('R5 27379 sqrt', lambda: integrate(sqrt(cos(x)**2), (x, -pi/2, 0)))
    F = Piecewise((sin(x), cos(x) >= 0), (-sin(x), True))
    run('R5 25052 evalint', lambda: F._eval_interval(x, -pi/2, 0))
    a, k = symbols('a k', positive=True)
    run('R5 25052 c2 sin^2 to 0', lambda: integrate(sin(k*(x+a))**2, (x, -a, 0)))
    run('R5 25052 c2 sin^2 to x', lambda: integrate(sin(k*(x+a))**2, (x, -a, x)).subs(x, 0))

if '6' in sec:
    x = symbols('x')
    th = Symbol('theta', real=True)
    ph = Symbol('phi', real=True)
    run('R6 23223 cos', lambda: Integral(Abs(cos(th)), (th, -pi/2, pi/2)).doit())
    run('R6 23223 sin k*pi', lambda: [Integral(Abs(sin(th)), (th, 0, k*pi)).doit() for k in (1, 2, 3, 4)])
    run('R6 23223 sin*cos 0..2pi', lambda: Integral(Abs(sin(th)*cos(th)), (th, 0, 2*pi)).doit())
    run('R6 23223 abs cos(th-phi)', lambda: Integral(Abs(cos(th - ph)), (th, 0, pi)).doit(), 60)
    run('R6 15402', lambda: Integral(abs(sin(x)), (x, 0, 7*pi)).doit())
    p = Symbol('phi', real=True)
    run('R6 18384', lambda: Integral(abs(sin(p)*cos(p)), (p, pi, 2*pi)).doit())
    run('R6 18384 c1', lambda: [integrate(abs(sin(p)*cos(p)), (p, a, b)) for a, b in [(0, pi/2), (pi/2, pi), (pi, 3*pi/2), (3*pi/2, 2*pi)]])
    t = symbols('t')
    r = Piecewise((-cos(t), (t > -pi) & (t < -pi/2)), (cos(t), (t > -pi/2) & (t < pi/2)), (-cos(t), (t > pi/2) & (t < pi)))
    run('R6 21387', lambda: (integrate(abs(cos(t))*sin(t), (t, -pi, pi)), integrate(r*sin(t), (t, -pi, pi))))
    tau = Symbol('tau')
    s = Matrix([[cos(tau)], [sin(tau)]])
    d = s.diff(tau)
    v = simplify(sqrt(Abs(d[0]**2 - d[1]**2)))
    def g():
        I1 = integrate(v, (tau, 0, 2*pi))
        I2 = 8*integrate(v, (tau, 0, pi/4))
        return v, I1, I1.evalf(6), I2.evalf(6), Integral(v, (tau, 0, 2*pi)).evalf(6)
    run('R6 26068', g, 90)
    run('R6 26068 c1', lambda: (integrate(sqrt(abs(cos(2*x))), (x, -10, 10)).evalf(6), Integral(sqrt(abs(cos(2*x))), (x, -10, 10)).evalf(6)), 90)

if '7' in sec:
    x = symbols('x')
    run('R7 10140', lambda: solveset(cos(x) < 0, domain=S.Reals))
    run('R7 13290', lambda: solveset(cos(x) < S.Half, x, S.Reals))
    run('R7 13290 as_set', lambda: ((x > 0) | Eq(cos(x), 0)).as_set())
    run('R7 18346', lambda: solveset(Gt(sin(x), 0), x, S.Reals))
    run('R7 27573', lambda: solveset(sin(x) > 0, x, domain=S.Reals))
    run('R7 10033 a', lambda: solve_univariate_inequality(sin(x) > 0.709, x))
    run('R7 10033 b', lambda: solve_univariate_inequality(sin(x) + sin(3*x) + sin(2*x) < 0, x))
    run('R7 10033 b rel=False', lambda: solve_univariate_inequality(sin(x) + sin(3*x) + sin(2*x) < 0, x, relational=False))
    run('R7 10033 c', lambda: solveset(sin(x) <= 0, x, S.Reals))
    run('R7 10033 eq', lambda: solveset(sin(x), x, S.Reals))
    run('R7 15402 solveset', lambda: solveset(sin(x) >= 0, domain=S.Reals))
