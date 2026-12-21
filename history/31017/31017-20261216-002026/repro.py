"""Checks for 31017. Coverage checks measure missed results, not unsound identities."""
import json
import multiprocessing as mp
import operator
import os
import signal
import subprocess
import sys
import time
from functools import cache

from sympy import (
    CRootOf, Chi, ConditionSet, Ei, Eq, EulerGamma, FiniteSet, Function,
    I, Integral, Interval, Limit, Max, N, O, Poly, Q, QQ, Rational,
    S, Shi, Si, SingularityFunction, Symbol, Union, ZZ, acoth, ask, atan,
    besselk, cancel, checkodesol, cos, cosh, csc, dsolve, exp,
    exp_polar, expand, expint, factorial, floor, gamma, gammasimp, groebner,
    hyper, hyperexpand, integrate, limit, log, meijerg, mellin_transform,
    nonlinsolve, oo, pi, product, roots, rsolve, simplify, sin, sinh, solve,
    solve_poly_system, solveset, sqrt, symbols, zoo,
)
from sympy.core.cache import cacheit
from sympy.core.function import AppliedUndef
from sympy.polys.groebnertools import groebner as ring_groebner
from sympy.polys.orderings import build_product_order
from sympy.polys.polyerrors import UnsolvableFactorError
from sympy.polys.rings import ring
from sympy.solvers.ode.riccati import solve_riccati


cases = {}


def add(name, compute, expected, compare=operator.eq, seconds=5):
    cases.setdefault(name.split(':')[0], []).append(
        (name, compute, expected, compare, seconds))


def equal(got, expected):
    return got == expected or simplify(got - expected) == 0


def close(got, expected, tol=1e-10):
    return abs(complex(N(got, 16)) - complex(N(expected, 16))) < tol


x, y, z, a, b, k, n, m, s, T, w = symbols('x y z a b k n m s T w')
f = Function('f')(x)
Y = Function('y')
u = Y(x)
j = Symbol('n', integer=True)

# W1. Iterate the ratio y(j+1)/y(j) starting with 1.
for label, left, right, ans in [
    ('repeated denominator', (j+1)**2, 1, 1/factorial(j)**2),
    ('distinct numerator factors', 1, (j+1)*(j+2), factorial(j)*factorial(j+1)),
    ('linear denominator', j+1, 1, 1/factorial(j)),
    ('repeated numerator', 1, (j+1)**2, factorial(j)**2),
]:
    add('W1: ' + label, lambda eq=left*Y(j+1)-right*Y(j):
        rsolve(eq, Y(j), {Y(0): 1}), ans, equal)

# W2. Use the first two coefficients as arbitrary initial data A, B.
# This avoids relying on the ordering of integration constants.
ordinary = '2nd_power_series_ordinary'
q = (3*x**3 + 16*x**2 + 28*x + 17)/((x+1)**2*(x+2)**2)
poly_ode = (1+x**2)*f.diff(x, 2) + x*f.diff(x) + (x**3+2)*f
rat_ode = f.diff(x, 2) + f.diff(x)/(x+2) + q*f


@cache
def series_solution(which):
    if which == 'poly':
        return dsolve(poly_ode, f, hint=ordinary).rhs
    if which == 'short':
        return dsolve(rat_ode, f, hint=ordinary, n=4).rhs
    return dsolve(rat_ode, f).rhs


def coefficient_error(which, degree):
    p = series_solution(which).removeO().expand()
    A, B = p.coeff(x, 0), p.coeff(x, 1)
    # Match coefficients of x**(degree-2) in the differential equation.
    if which == 'poly':
        target = {2: -A, 3: -B/2, 4: A/2, 5: (11*B-2*A)/40}
    else:
        # q = 17/4 - 23*x/4 + ... and 1/(x+2) = 1/2 - x/4 + ...
        target = {2: -17*A/8 - B/4, 3: (63*A-30*B)/48}
    return expand(p.coeff(x, degree) - target[degree])


add('W2: polynomial ODE no auxiliary functions',
    lambda: series_solution('poly').atoms(AppliedUndef), set())
for which, degrees in [('poly', (2, 3, 4, 5)), ('short', (2, 3))]:
    for d in degrees:
        add(f'W2: {which} coefficient of x**{d} minus target',
            lambda which=which, d=d: coefficient_error(which, d), 0)
add('W2: rational ODE default independent initial data',
    lambda: len(series_solution('default').removeO().free_symbols - {x}), 2)
add('W2: rational ODE default order',
    lambda: series_solution('default').getO(), O(x**6))

# W3. For example H=(x**3+y**3)/(x*y) has H_x + H_y*y' = 0.
slope = (2*x**3*y - y**4)/(x**4 - 2*x*y**3)
H = (x**3+y**3)/(x*y)
ode = u.diff(x) - slope.subs(y, u)
add('W3: first integral along the ODE',
    lambda: cancel(H.diff(x) + slope*H.diff(y)), 0)
# The report's restriction to 0 and -1 applies to real slopes only.
c = Symbol('c')
line_residual = cancel(c-slope.subs(y, c*x))
add('W3: real slopes of straight line solutions',
    lambda: solveset(line_residual, c, S.Reals), FiniteSet(-1, 0))
add('W3: complex slopes of straight line solutions',
    lambda: solveset(line_residual, c, S.Complexes),
    FiniteSet(-1, 0, (1+I*sqrt(3))/2, (1-I*sqrt(3))/2))


def checked_solution(hint):
    sol = dsolve(ode, u, hint=hint)
    # Check implicit solutions directly, without solving a cubic for y.
    return checkodesol(ode, sol, u, solve_for_func=False)


for hint in ('default', 'factorable', '1st_homogeneous_coeff_subs_indep_div_dep',
             '1st_homogeneous_coeff_subs_dep_div_indep', '1st_homogeneous_coeff_best'):
    add('W3: ' + hint, lambda h=hint: checked_solution(h), (True, 0),
        lambda got, want: all(r == want for r in got) if isinstance(got, list) else got == want,
        seconds=13)

# W4. y**x = exp(x*log(y)) for y != 0. At zero the integrand
# vanishes almost everywhere, and at one it is identically one.
@cache
def power_integral():
    return integrate(y**x, (x, 0, 2))


for base, val in [(-2, 3/log(-2)), (-1, 0), (0, 0), (1, 2), (2, 3/log(2))]:
    add(f'W4: base {base}', lambda t=base: power_integral().subs(y, t), val, equal)

# W5. F=-(1+log(z))/z, with arg(-1) tending to -pi from below the cut.
# The phase of tan((1+i)/2) is atan(sinh(1)/sin(1)).
# On (0,1), acoth(z) = atanh(z)-i*pi/2.
# For the last two, set t=-log(z) and integrate with weight exp(-t).
# Wrap -t/2 or -t to (-pi,pi] and sum the geometric tail of full periods.
for label, integrand, lo, hi, val in [
    ('log from lower half plane', log(z)/z**2, -I, -1, 1+pi/2+I-I*pi),
    ('log from upper half plane', log(z)/z**2, I, -1, 1+pi/2-I+I*pi),
    ('cosecant across real axis', csc(z), 1-I, 1+I, 2*I*atan(sinh(1)/sin(1))),
    ('inverse hyperbolic cotangent', acoth(z), 0, 1, log(2)-I*pi/2),
    ('nested powers', (z**(I/2))**I, 0, 1, 2-1/cosh(pi)),
    ('squared principal log', log(z**I)**2, 0, 1, -2+2*pi/sinh(pi)),
    ('ordinary log squared', log(z)**2, 0, 1, 2),
]:
    add('W5: ' + label, lambda g=integrand, l=lo, h=hi:
        N(integrate(g, (z, l, h)), 15), N(val, 15), close)
add('W5: acoth midpoint branch', lambda: N(acoth(S.Half)), (log(3)-I*pi)/2, close)

# W6. E1 starts with -gamma-log(x). Use k E_(k+1) = exp(-x) - x E_k.
E1 = -EulerGamma-log(x)+x-x**2/4
E2 = 1+x*(log(x)+EulerGamma-1)-x**2/2
E3 = S.Half-x+x**2*(3-2*EulerGamma-2*log(x))/4
for i, spec in enumerate([E1, E2, E3], 1):
    add(f'W6: expint order {i}', lambda i=i: expint(i, x).series(x, 0, 3).removeO(),
        spec, equal)
tenth = Rational(1, 10)
add('W6: truncated E2 at one tenth',
    lambda: N(expint(2, x).series(x, 0, 3).removeO().subs(x, tenth)),
    N(E2.subs(x, tenth)), close)
# The omitted alternating tail starts with x**3/12.
add('W6: direct E2 within first omitted term', lambda: N(expint(2, tenth)),
    N(E2.subs(x, tenth)), lambda v, target: close(v, target, 1e-3/12))
xp = Symbol('xp', positive=True)
add('W6: Ei on upper polar bank rewritten with Si',
    lambda: Ei(xp*exp_polar(I*pi)).rewrite(Si).subs(xp, 1),
    Chi(1)-Shi(1)+I*pi, close)

# W7. After factoring out n**Max(a,b) the residual logarithm is bounded.
nn, aa, bb = symbols('n a b', positive=True)
ratio = log(nn**aa + nn**bb)/log(nn)


def at_infinity(expr):
    try:
        return limit(expr, nn, oo)
    except NotImplementedError:
        return Limit(expr, nn, oo)


def valid_limit(result, target):
    # Declining to decide the sign is legitimate.
    return isinstance(result, Limit) or equal(result, target)


add('W7: symbolic exponents', lambda: at_infinity(ratio), Max(aa, bb), valid_limit)
for av, bv in [(3, 2), (2, 3), (2, 2)]:
    add(f'W7: specialize symbolic limit to {av} and {bv}',
        lambda av=av, bv=bv: at_infinity(ratio).subs({aa: av, bb: bv}),
        max(av, bv), valid_limit)
add('W7: specialize before limit', lambda: limit(log(nn**3+nn**2)/log(nn), nn, oo), 3)
add('W7: ratio depends on exponent order',
    lambda: at_infinity((nn**aa+nn**bb)/nn**bb),
    'undecided or conditional', lambda v, _: isinstance(v, Limit) or v.has(aa, bb))

# W8. The candidate roots of x*(x-1)=2 are 2 and -1, but the
# principal logarithms at -1 and -2 contribute i*pi each.
logs = log(x)+log(x-1)-log(2)
add('W8: solveset over reals', lambda: solveset(logs, x, S.Reals), FiniteSet(2))
add('W8: residual at minus one', lambda: expand(logs.subs(x, -1)), 2*pi*I, equal)
add('W8: residual at two', lambda: logs.subs(x, 2), 0)
add('W8: positive interval', lambda: solveset(logs, x, Interval.open(1, oo)), FiniteSet(2))
add('W8: shifted logarithms over reals',
    lambda: solveset(log(x)+log(x-2)-log(3), x, S.Reals), FiniteSet(3))

# W9. Each root of the square-free eliminant determines y uniquely.
# solve_poly_system documents potentially incomplete output at strict=False.
# The coverage checks distinguish omissions from a spurious free parameter.
g = x**5-x-1
elim = expand(g**2-2)
system = [g-y, y**2-2]
add('W9: distinct roots of eliminant', lambda: Poly(elim, x).sqf_part().degree(), 10)
add('W9: free symbols in nonlinsolve',
    lambda: nonlinsolve(system, [x, y]).free_symbols, set())
add('W9: nonlinsolve solution count', lambda: len(nonlinsolve(system, [x, y])), 10)
add('W9: solve_poly_system coverage', lambda: len(solve_poly_system(system, x, y)), 10)
add('W9: solve coverage', lambda: len(solve(system, [x, y])), 10)
add('W9: linear second equation', lambda: nonlinsolve([g-y, y-1], [x, y]),
    FiniteSet(*[(CRootOf(g-1, i), 1) for i in range(5)]))


def strict_system():
    try:
        return len(solve_poly_system(system, x, y, strict=True))
    except UnsolvableFactorError:
        return 'incomplete'


add('W9: strict mode reports incompleteness or all roots',
    strict_system, 'incomplete or 10', lambda v, _: v in ('incomplete', 10))

# W10. (sqrt(3)+sqrt(2))**2 = 5+2*sqrt(6), and expanding
# (sqrt(2)-2)**2 gives 6-4*sqrt(2). Thus q=-2 and p=2*sqrt(2).
# Control both the Python hash seed and the assumptions traversal seed.
trial = """
import json, sys
from sympy import I, N, Rational, log, sqrt
from sympy.core.cache import clear_cache
from sympy.core.random import seed
clear_cache()
seed(int(sys.argv[1]))
q = sqrt(-sqrt(3)-sqrt(2)+sqrt(2*sqrt(6)+5))-2
p = 2*sqrt(-6+(-2+sqrt(2))**2+4*sqrt(2))+2*sqrt(2)
results = []
for fn in (lambda: q.is_positive, lambda: q.is_negative,
           lambda: N(sqrt((-2)**Rational(1,3)*q), 8),
           lambda: p.is_negative, lambda: log(-p)):
    try:
        value = fn()
        if value is None or isinstance(value, bool):
            results.append(value)
        else:
            v = complex(value.evalf())
            results.append([v.real, v.imag, str(value)])
    except Exception as exc:
        results.append(type(exc).__name__ + ': ' + str(exc))
print(json.dumps(results))
"""


@cache
def sign_trial(hash_seed, rng_seed):
    data = subprocess.check_output(
        [sys.executable, '-P', '-c', trial, str(rng_seed)],
        env=dict(os.environ, PYTHONHASHSEED=str(hash_seed)), text=True, timeout=5)
    return json.loads(data)


class TrialError(Exception):
    pass


def sign_result(h, r, i):
    value = sign_trial(h, r)[i]
    if isinstance(value, str):
        raise TrialError(value)
    if isinstance(value, list):
        return value[2] if value[2] in ('zoo', 'nan') else complex(*value[:2])
    return value


def sign_matches(got, expected):
    # An inconclusive assumptions answer is safe.
    return got is None or got is expected


def near8(got, expected):
    return not isinstance(got, str) and close(got, expected, 1e-7)


# The radicand has argument -2*pi/3, so its principal root has angle -pi/3.
principal = 2**Rational(2, 3)*(1-I*sqrt(3))/2
for h, r in [(1, 0), (2, 4)]:
    for i, (label, target, matches) in enumerate([
        ('q positive', False, sign_matches), ('q negative', True, sign_matches),
        ('principal square root', principal, near8),
        ('p negative', False, sign_matches),
        ('log of negative p', 3*log(2)/2+I*pi, near8),
    ]):
        add(f'W10: {label} seeds {h} and {r}',
            lambda h=h, r=r, i=i: sign_result(h, r, i), target, matches, seconds=6)
add('W10: simplified radicand', lambda: N(sqrt(-2*(-2)**Rational(1, 3)), 8),
    principal, near8)
add('W10: log of negative p seeds 1 and 4', lambda: sign_result(1, 4, 4),
    3*log(2)/2+I*pi, near8, seconds=6)

# W11. Q.imaginary explicitly excludes zero.
for pred, answer in [(Q.real, None), (Q.zero, False), (Q.nonzero, True)]:
    add(f'W11: imaginary product with {pred.name} factor',
        lambda pred=pred: ask(Q.imaginary(x*y), pred(x) & Q.imaginary(y)), answer)
add('W11: product with zero is zero', lambda: ask(Q.zero(x*y), Q.zero(x) & Q.imaginary(y)), True)
add('W11: old assumptions with real factor',
    lambda: (Symbol('x', real=True)*Symbol('y', imaginary=True)).is_imaginary, None)

# W12. The inside branch diverges at 1. The exterior value cannot be
# extended there by continuity. Preserve the original G on the boundary.
G = meijerg([[], [S.Half]], [[0], []], z)
add('W12: direct boundary expansion', lambda: hyperexpand(G.subs(z, 1)), G.subs(z, 1))
for point, val in [(S.Half, sqrt(2/pi)), (1, G.subs(z, 1)), (2, 0)]:
    add('W12: symbolic expansion at ' + ('half' if point == S.Half else str(point)),
        lambda t=point: hyperexpand(G).subs(z, t), val, equal)

# W13. The singularity is strictly to the left of the expansion point.
for d in (2, 3):
    add(f'W13: exponent {d} order six',
        lambda d=d: (x**2+SingularityFunction(x, -1, d)).nseries(x, n=6),
        expand(x**2+(x+1)**d), equal)

# W14. Re(1/(a-i*b)) for real b. An unevaluated Integral in a branch
# is a gap in coverage, not a false value.
ar = Symbol('a', positive=True)
br = Symbol('b', real=True)


@cache
def laplace():
    return integrate(exp(-ar*x)*cos(br*x), (x, 0, oo))


for freq in (2, 0, -2):
    add(f'W14: closed form coverage at frequency {freq}',
        lambda v=freq: laplace().subs(br, v), ar/(ar**2+freq**2),
        lambda got, val: not got.has(Integral) and equal(got, val))

# W15. #5555 explains the intended field computation and retraction
# to ZZ. Over QQ the two generators can be divided by 2 and 3, while
# over ZZ the x coefficient would have to be even.
def basis(domain):
    return groebner([2*x, 3*y], x, y, domain=domain)


add('W15: retracted basis', lambda: list(basis(ZZ)), [x, y])
add('W15: coefficient domain', lambda: basis(ZZ).domain, ZZ)
add('W15: field membership with ZZ coefficients', lambda: basis(ZZ).contains(x), True)
add('W15: rational domain', lambda: basis(QQ).contains(x), True)

# C1. The sine term integrates to zero by reflection. Differentiate
# 2*pi/sqrt(1-r**2) with respect to r at r=1/2 and negate.
add('C1: full period with phase',
    lambda: integrate(cos(T+w)/(1+cos(T)/2)**2, (T, 0, 2*pi)),
    -8*sqrt(3)*pi*cos(w)/9, equal, seconds=23)
add('C1: sine component over a period',
    lambda: integrate(sin(T)/(1+cos(T)/2)**2, (T, 0, 2*pi)), 0, equal)

# C2. Zero is ordinary. At zero, 2*c2 + c1/2 + c0 must vanish.
def ordinary_solution():
    equation = f.diff(x, 2)+f.diff(x)/(x+2)+f/(x+1)**2
    sol = dsolve(equation, f)
    if not sol.rhs.has(O):
        return checkodesol(equation, sol, f)[0]
    p = sol.rhs.removeO().expand()
    return (len(p.free_symbols - {x}) == 2 and
            expand(2*p.coeff(x, 2)+p.coeff(x, 1)/2+p.coeff(x, 0)) == 0)


add('C2: dsolve at ordinary point', ordinary_solution, True)

# C3. An unevaluated product is fine if specialization still works.
for label, polynomial, val in [
    ('quintic', k**5-k+1, 31*241), ('linear times quintic', (k+1)*(k**5-k+1), 24*31*241),
    ('linear', k+1, 24),
]:
    add('C3: ' + label, lambda p=polynomial: product(p, (k, 1, n)).subs(n, 3).doit(), val)

for endpoint, interval in [(1, Interval.Lopen(-1, 1)), (-1, Interval.Ropen(-1, 1))]:
    add(f'C4: adjoin symbol and endpoint {endpoint}',
        lambda e=endpoint: Union(Interval.open(-1, 1), FiniteSet(x, e)),
        Union(FiniteSet(x), interval, evaluate=False))
add('C4: both numerical endpoints',
    lambda: Union(Interval.open(-1, 1), FiniteSet(-1, 1)), Interval(-1, 1))

# C5. The k=0 term is one and every (x)_k with k>0 vanishes at x=0.
for label, expr in [('parameter', hyper([x], [2], 1)), ('argument', hyper([1], [2], x))]:
    add(f'C5: leading term with variable {label}', lambda e=expr: e.as_leading_term(x), 1)
    add(f'C5: limit with variable {label}', lambda e=expr: limit(e, x, 0), 1)

# C6. t**4+t+1 = (t**2-1/2)**2+(t+1/2)**2+1/2 is positive on R.
@cache
def quartic_root():
    return roots(y**4+y+1, y, multiple=True)[0]


add('C6: old real predicate', lambda: quartic_root().is_real, False, sign_matches)
add('C6: ask real', lambda: ask(Q.real(quartic_root())), False, sign_matches)
add('C6: ask positive', lambda: ask(Q.positive(quartic_root())), False, sign_matches)

# C7. On x>0, v=y/x satisfies x*v'=-a*sqrt(1+v**2). Check the
# derivative before inserting a positive sample point and a real constant.
def kamke(param):
    equation = param*sqrt(x**2+u**2)+x*u.diff(x)-u
    sol = dsolve(equation, u)
    if sol.lhs != u:
        return checkodesol(equation, sol, u, solve_for_func=False)[1]
    rhs = sol.rhs
    residual = param*sqrt(x**2+rhs**2)+x*rhs.diff(x)-rhs
    return N(residual.subs({x: 2, a: 2, Symbol('C1'): 1}))


add('C7: symbolic parameter', lambda: kamke(a), 0, close, seconds=16)
add('C7: unit parameter', lambda: kamke(1), 0, close)

# C8. Eliminate x to obtain y**3=z. The leading monomials x and
# y**3 are relatively prime in either order.
order = build_product_order((('lex', x), ('grlex', y, z)), [x, y, z])
for label, spec in [('product order', order), ('lex order', 'lex')]:
    add('C8: ' + label,
        lambda o=spec: list(groebner([x*y-z, y**2-x], x, y, z, order=o)),
        [x-y**2, y**3-z])

# C9. This G is exp(-z), with no unique limit at complex infinity.
def exponential_G(t):
    return meijerg([], [], [0], [], t)


add('C9: finiteness at complex infinity', lambda: exponential_G(zoo).is_finite, None)
add('C9: evalf at complex infinity', lambda: exponential_G(zoo).evalf(),
    'unevaluated or nan', lambda v, _: v is S.NaN or v.has(meijerg))
add('C9: evalf at one', lambda: exponential_G(1).evalf(), exp(-1), close)
# exp(-x)*sin(x)/x**2 = 1/x + O(1) at 0+.
add('C9: logarithmically divergent integral',
    lambda: integrate(exp(-x)*sin(x)/x**2, (x, 0, oo)), oo,
    lambda v, target: v == target or isinstance(v, Integral), seconds=7)

# C10. Both hypotheses reduce to x>-1, allowing either sign.
xr = Symbol('x', real=True)
for factor in (2, pi):
    add(f'C10: positive query with coefficient {factor}',
        lambda c=factor: ask(Q.positive(xr), Q.gt(c*(xr+1), 0)), None)


@cacheit
def truth(rel):
    return bool(rel)


def cached_error():
    try:
        truth(x > 0)
    except TypeError as exc:
        return type(exc)


add('C11: cached truth test preserves TypeError', cached_error, TypeError)


def antiderivative():
    expr = x**(1+m)*cosh(b*x+a)
    result = integrate(expr, x)
    return result.diff(x)-expr


add('C11: derivative of returned integral minus integrand', antiderivative, 0,
    equal, seconds=8)

# C12. exp_polar(i*pi) projects to -1. For the second integral use
# t=-x and quadrature of sqrt((t**3-2)/t) split at the real cube root of 2.
add('C12: floor on polar branch',
    lambda: floor(S.Half-3*exp_polar(I*pi)/2).evalf(), 2, close)
add('C12: floor after projection', lambda: floor(S.Half-3*exp(I*pi)/2).evalf(), 2, close)
add('C12: integral across cube root',
    lambda: integrate(-sqrt(-x)*sqrt(-x**3-2)/x, (x, -3, -1)),
    complex(3.165541294617158, 0.17237388142190726), close)

# C13. The generator satisfies w**2-w+1=0 and Q(w)=Q(sqrt(-3)).
# Adjoining I doubles the degree, unchanged by scaling w.
omega = (-1)**Rational(1, 3)
K = QQ.algebraic_field(omega)
add('C13: generator', lambda: K.from_sympy(omega), K.unit)
add('C13: twice the generator', lambda: K.from_sympy(2*omega), 2*K.unit)
add('C13: rational multiple', lambda: K.from_sympy(omega/2), K.unit/2)
for scale in (1, 2):
    add(f'C13: field with I and scale {scale}',
        lambda d=scale: QQ.algebraic_field(I, d*omega).ext.minpoly.degree(), 4)

# C14. The false condition excludes all elements.
for val, target in [(-1, S.EmptySet), (1, Interval(-1, 1))]:
    add(f'C14: parameter {val}', lambda t=val:
        ConditionSet(x, a >= 0, Interval(-sqrt(a), sqrt(a))).subs(a, t), target)

R, X, Yring = ring('x y', QQ)
add('C15: leading zero', lambda: ring_groebner([R.zero, X], R), [X])
add('C15: trailing zero', lambda: ring_groebner([X, R.zero], R), [X])

# Section 3. These are checks for coverage and speed as well as correctness.
particular = -x + 4*x/(2*x**2-1)
riccati = f.diff(x)-x**2+5+f**2
add('Riccati: rational solution residual',
    lambda: cancel(particular.diff(x)-x**2+5+particular**2), 0)
add('Riccati: solve_riccati coverage',
    lambda: solve_riccati(f, x, x**2-5, S.Zero, -S.One),
    Eq(f, particular), lambda sols, target: any(equal(sol.rhs, target.rhs) for sol in sols))
add('Riccati: dsolve', lambda: checkodesol(riccati, dsolve(riccati, f), f), (True, 0))

# Gamma(z+1) = z Gamma(z).
for label, shift in [('half', S.Half), ('zero', 0), ('pi', pi)]:
    add('Gamma: simplification with shift ' + label,
        lambda t=shift: gammasimp(gamma(n+t+1)/gamma(n+t)), n+shift,
        lambda v, target: not v.has(gamma) and equal(v, target))

# The Mellin transform of 2*K0(2*sqrt(z)) is Gamma(s)**2.
add('Meijer G: repeated parameter expansion',
    lambda: hyperexpand(meijerg([], [], [0, 0], [], z)), 2*besselk(0, 2*sqrt(z)),
    lambda v, target: not v.has(meijerg) and equal(v, target))
add('Meijer G: distinct parameter expansion',
    lambda: hyperexpand(meijerg([], [], [0, S.Half], [], z)), sqrt(pi)*exp(-2*sqrt(z)),
    lambda v, target: not v.has(meijerg) and equal(v.rewrite(exp), target))
# Integrate by parts to obtain -1/s times the beta integral of x**s/(1+x**2).
add('Mellin: arctangent transform and strip', lambda: mellin_transform(atan(x), x, s),
    (-pi/(2*s*cos(pi*s/2)), (-1, 0), True), seconds=8)

# The isolating box of root 8 maps under g to the positive root of y**2=2.
# Compare both signs. The speed checks have shorter budgets than an
# unrestricted computation of these correct values.
def evaluate_root(sign):
    c = CRootOf(elim, 8)
    return N(c**5-c-1+sign*sqrt(2), 15)


add('Root evaluation: nonzero', lambda: evaluate_root(1), 2*sqrt(2), close, seconds=5)
add('Root evaluation: cancellation', lambda: evaluate_root(-1), 0, close, seconds=4)


def convert_root():
    field = QQ.algebraic_field(sqrt(2), I, 2**Rational(1, 3), exp(I*pi/5))
    return field.from_sympy(sqrt(2))**2 == field(2)


add('Field conversion: degree 48', convert_root, True, seconds=4)


class Expired(BaseException):
    pass


def expire(*_):
    raise Expired


def run_case(case):
    name, compute, target, matches, seconds = case
    budget = min(seconds, max(0.01, deadline-time.monotonic()))
    signal.setitimer(signal.ITIMER_REAL, budget)
    try:
        value = compute()
        if matches(value, target):
            return f'OK [{name}]'
        kind = 'wrong-result'
        detail = f'gave {value}, expected {target}'
    except (Expired, subprocess.TimeoutExpired):
        kind, detail = 'timeout', f'exceeded {budget:g} seconds'
    except TrialError as exc:
        kind, detail = 'exception', str(exc)
    except Exception as exc:
        kind = 'exception'
        detail = f'{type(exc).__name__}: {exc}' if str(exc) else type(exc).__name__
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    detail = ' '.join(detail.split())
    if len(detail) > 500:
        detail = detail[:497] + '...'
    return f'BUG [{name}] {kind}: {detail}'


def run_group(key):
    signal.signal(signal.SIGALRM, expire)
    return key, [run_case(case) for case in cases[key]]


if __name__ == '__main__':
    # Share the immutable inputs by fork. Keep related calls together to
    # reuse symbolic work, and overlap the period timeout with the slow ODEs.
    deadline = time.monotonic()+54
    first = ['W3', 'C1', 'C7']
    schedule = first + [key for key in cases if key not in first]
    with mp.get_context('fork').Pool(2) as pool:
        results = dict(pool.map(run_group, schedule, chunksize=1))
    failed = False
    for key in cases:
        for line in results[key]:
            print(line)
            failed |= line.startswith('BUG')
    sys.exit(int(failed))
