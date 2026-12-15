"""Independent checks for #31017, including the requested evaluation goals.

A failed completeness check (e.g. a missing closed form) measures a limitation.
It need not mean that the returned expression is mathematically false.
"""
import cmath
from functools import cache
import multiprocessing
import operator
import os
import signal
from time import monotonic

deadline = monotonic() + 55
# Keep repeated ODE computations in cache across the different solver hints.
os.environ.setdefault("SYMPY_CACHE_SIZE", "20000")

import mpmath as mp
from sympy import (
    CRootOf, ConditionSet, Ei, Eq, EulerGamma, FiniteSet, Function, I, Integral,
    Interval, N, Q, QQ, Rational, S, SingularityFunction, Symbol,
    Union, ZZ, acoth, ask, atan, besselk, cancel, checkodesol, cos, cosh, csc,
    diff, dsolve, exp, exp_polar, expint, factorial, floor, gamma, gammasimp,
    groebner, hyper, hyperexpand, integrate, limit, log, meijerg, mellin_transform,
    nonlinsolve, oo, pi, product, roots, rsolve, simplify, sin, sinh, solve,
    solve_poly_system, solveset, sqrt, symbols, zoo,
)
from sympy.core.cache import cacheit, clear_cache
from sympy.core.function import AppliedUndef
from sympy.core.random import seed
from sympy.polys.groebnertools import groebner as ring_groebner
from sympy.polys.orderings import build_product_order
from sympy.polys.rings import ring
from sympy.solvers.ode.riccati import solve_riccati

x, y, z, k, n, a, b, m, s = symbols('x y z k n a b m s')
f = Function('f')(x)
Y = Function('y')
lines = []


class Expired(BaseException):
    pass


def expire(*args):
    raise Expired


def short(value, size=225):
    text = ' '.join(str(value).split())
    return text if len(text) <= size else text[:size-3] + '...'


def check(name, compute, expected, equal=operator.eq, seconds=4):
    budget = min(seconds, max(0.01, deadline - monotonic()))
    signal.setitimer(signal.ITIMER_REAL, budget)
    try:
        actual = compute()
        if equal(actual, expected):
            lines.append(f'OK [{name}]')
            return
        error = f'wrong-result: gave {short(actual)}, expected {short(expected)}'
    except Expired:
        error = f'timeout: exceeded {budget:.2f} s'
    except Exception as exc:
        error = f'exception: {type(exc).__name__}: {short(exc, 430)}'.rstrip(': ')
    finally:
        signal.setitimer(signal.ITIMER_REAL, 0)
    lines.append(f'BUG [{name}] {error}')


def same(u, v):
    return u == v or simplify(u - v) == 0


def close(u, v, tol=1e-9):
    return abs(complex(u) - complex(v)) < tol


def recurrences():
    j = Symbol('n', integer=True)
    # Successive quotients are B/A, with the constant fixed at j=0.
    for label, A, B, answer in [
        ('squared leading factor', (j+1)**2, 1, 1/factorial(j)**2),
        ('two trailing factors', 1, (j+1)*(j+2), factorial(j)*factorial(j+1)),
        ('one leading factor', j+1, 1, 1/factorial(j)),
        ('squared trailing factor', 1, (j+1)**2, factorial(j)**2),
    ]:
        check('W1 ' + label, lambda: rsolve(A*Y(j+1)-B*Y(j), Y(j), {Y(0): 1}),
              answer, same)


def ordinary_series():
    hint = '2nd_power_series_ordinary'
    eq = (x**2+1)*f.diff(x, 2) + x*f.diff(x) + (x**3+2)*f

    @cache
    def series():
        return dsolve(eq, f, hint=hint).rhs.removeO().expand()

    # At x^j the ODE gives (j+1)(j+2)c[j+2]+(j^2+2)c[j]+c[j-3]=0.
    check('W2 no internal functions', lambda: series().atoms(AppliedUndef), set())
    for j in (2, 3, 4, 5):
        def residual():
            p = series()
            return (j*(j-1)*p.coeff(x, j) + ((j-2)**2+2)*p.coeff(x, j-2)
                    + (p.coeff(x, j-5) if j >= 5 else 0)).expand()
        check(f'W2 coefficient of x^{j}', residual, 0)
    q = (3*x**3+16*x**2+28*x+17)/((x+1)**2*(x+2)**2)
    eq2 = f.diff(x, 2) + f.diff(x)/(x+2) + q*f

    def initial_data(sol, _):
        p = sol.rhs.removeO().expand()
        c0, c1 = p.coeff(x, 0), p.coeff(x, 1)
        constants = (c0.free_symbols | c1.free_symbols) - {x}
        if len(constants) != 2:
            return False
        u, v = constants
        return simplify(c0.diff(u)*c1.diff(v) - c0.diff(v)*c1.diff(u)) != 0

    check('W2 rational coefficients default', lambda: dsolve(eq2, f),
          'two arbitrary initial data at x=0', initial_data, seconds=6)

    @cache
    def four():
        return dsolve(eq2, f, hint=hint, n=4).rhs.removeO().expand()

    # q(0)=17/4 and q'(0)=-23/4. Match constant and linear terms.
    check('W2 rational coefficients quadratic',
          lambda: (four().coeff(x, 2) + four().coeff(x, 1)/4
                   + 17*four().coeff(x, 0)/8).expand(), 0)
    check('W2 rational coefficients cubic',
          lambda: (6*four().coeff(x, 3) + four().coeff(x, 2)
                   + 4*four().coeff(x, 1) - 23*four().coeff(x, 0)/4).expand(), 0)

    eq3 = f.diff(x, 2) + f.diff(x)/(x+2) + f/(x+1)**2
    check('C2 ordinary point with complex exponents', lambda: dsolve(eq3, f),
          'general solution with two constants', initial_data, seconds=6)


def first_order():
    u = Y(x)
    eq = u.diff(x) - (2*x**3*u-u**4)/(x**4-2*x*u**3)
    # Differentiating x^3+y^3=C*x*y gives this equation. A line y=C*x
    # instead has numerator proportional to C^4+C, nonzero for generic C.
    def solves(sol, equation):
        answers = sol if isinstance(sol, (list, tuple)) else [sol]
        return bool(answers) and all(checkodesol(equation, ans, u)[0] for ans in answers)

    for hint in ('default', '1st_homogeneous_coeff_subs_dep_div_indep',
                 '1st_homogeneous_coeff_subs_indep_div_dep', 'factorable'):
        check('W3 ' + hint, lambda: dsolve(eq, u, hint=hint),
              'a solution with zero ODE residual', lambda sol, _: solves(sol, eq),
              seconds=21)

    C = Symbol('C1')
    check('W3 checkodesol rejects arbitrary slope',
          lambda: checkodesol(eq, Eq(u, C*x), u)[0], False)
    invariant = (x**3+u**3)/(x*u)
    check('W3 implicit family',
          lambda: cancel(invariant.diff(x).subs(u.diff(x), u.diff(x)-eq)), 0)

    # For x>0, v=y/x gives x*v'=-a*sqrt(1+v^2), hence v=sinh(C-a*log(x)).
    def kamke(alpha):
        return dsolve(alpha*sqrt(x**2+u**2) + x*u.diff(x)-u, u)

    def kamke_ok(sol, alpha):
        if sol.rhs == x*sinh(C-alpha*log(x)):
            return True
        return solves(sol, alpha*sqrt(x**2+u**2) + x*u.diff(x)-u)

    for alpha, label in [(S.One, 'unit'), (a, 'symbolic')]:
        check(f'C7 {label} coefficient', lambda: kamke(alpha),
              'a solution with zero ODE residual', lambda sol, _: kamke_ok(sol, alpha),
              seconds=20)


def integrals():
    @cache
    def powers():
        return integrate(y**x, (x, 0, 2))

    # y**x = exp(x*log(y)) for nonzero y. At zero the integrand vanishes a.e.
    for base, answer in [(-2, 3/(log(2)+I*pi)), (-1, 0), (0, 0), (1, 2),
                         (2, 3/log(2)), (I, 4*I/pi)]:
        check(f'W4 base {base}', lambda: powers().subs(y, base), answer, same)

    # Approach -1 from below on the segment, so log(z) tends to -i*pi.
    # A primitive is -(log(z)+1)/z. On the vertical segment use log(tan(z/2)).
    check('W5 log lower segment', lambda: integrate(log(z)/z**2, (z, -I, -1)),
          1+pi/2+I-I*pi, close)
    check('W5 log upper segment', lambda: integrate(log(z)/z**2, (z, I, -1)),
          1+pi/2-I+I*pi, close)
    check('W5 cosecant vertical segment', lambda: N(integrate(csc(z), (z, 1-I, 1+I))),
          2*I*atan(sinh(1)/sin(1)), close)
    # On (0,1), acoth(t)=atanh(t)-i*pi/2.
    check('W5 acoth midpoint', lambda: N(acoth(S.Half)), log(3)/2-I*pi/2, close)
    check('W5 acoth integral', lambda: integrate(acoth(z), (z, 0, 1)), log(2)-I*pi/2, close)
    # t=-log(z) gives weight exp(-t). Wrap t/2 or t modulo 2*pi to
    # (-pi,pi), then sum the intervals as a geometric series.
    check('W5 nested powers', lambda: integrate((z**(I/2))**I, (z, 0, 1)),
          2-1/cosh(pi), close)
    check('W5 squared log', lambda: integrate(log(z**I)**2, (z, 0, 1)),
          -2+2*pi/sinh(pi), close)
    check('W5 squared log before first jump',
          lambda: integrate(log(z**I)**2, (z, exp(-1), 1)), 5/exp(1)-2, close)


def exponential_integrals():
    # E1=-gamma-log(x)+x-x^2/4+... and j E_(j+1)=exp(-x)-x E_j.
    @cache
    def expansion(j):
        return expint(j, x).series(x, 0, 3).removeO().expand()

    L = log(x)+EulerGamma
    for j, answer in [(1, -L+x-x**2/4), (2, 1+x*(L-1)-x**2/2),
                      (3, S.Half-x+x**2*(Rational(3, 4)-L/2))]:
        check(f'W6 expint order {j}', lambda: expansion(j), answer.expand(), same)
    point = Rational(1, 10)
    ref = mp.quad(lambda t: mp.exp(-t/10)/t**2, [1, mp.inf])
    check('W6 expint numerical value', lambda: expint(2, point).n(), ref, close)
    # The first omitted term is x^3/12, with alternating smaller terms.
    check('W6 truncated series at one tenth', lambda: expansion(2).subs(x, point).n(),
          ref, lambda u, v: close(u, v, 0.000084))
    from sympy import Si
    xp = Symbol('xp', positive=True)
    check('W6 Ei upper lip rewritten with Si',
          lambda: Ei(xp*exp_polar(I*pi)).rewrite(Si).subs(xp, 1).n(),
          mp.ei(-1)+mp.j*mp.pi, close)


def limits_and_roots():
    t, A, B = symbols('n a b', positive=True)

    @cache
    def general():
        try:
            return limit(log(t**A+t**B)/log(t), t, oo)
        except NotImplementedError:
            return None  # Explicitly declining the parameter-dependent limit is safe.

    # The sum lies between t^max(A,B) and twice that for t>1.
    for i, j in [(3, 2), (2, 3), (2, 2)]:
        check(f'W7 symbolic limit at {i},{j}',
              lambda: general().subs({A: i, B: j}) if general() is not None else None,
              max(i, j), lambda u, v: u is None or u == v)
    check('W7 fix powers before limit', lambda: limit(log(t**3+t**2)/log(t), t, oo), 3)

    def quotient():
        try:
            result = limit((t**A+t**B)/t**B, t, oo)
        except NotImplementedError:
            return None
        return result.subs({A: 3, B: 2})

    check('W7 quotient limit at 3,2', quotient, oo, lambda u, v: u is None or u == v)
    eq = log(x)+log(x-1)-log(2)
    check('W8 sum of principal logs', lambda: solveset(eq, x, S.Reals), FiniteSet(2))
    check('W8 residual at negative candidate', lambda: eq.subs(x, -1), 2*I*pi)
    check('W8 log of the product',
          lambda: solveset(log(x*(x-1))-log(2), x, S.Reals), FiniteSet(-1, 2))

    eqs = [x**5-x-1-y, y**2-2]
    # Eliminating y gives degree ten with no repeated roots (gcd with its
    # derivative is 1). Each root has exactly one corresponding y.
    @cache
    def nonlinear():
        return nonlinsolve(eqs, [x, y])

    check('W9 nonlinsolve keeps x constrained',
          lambda: nonlinear().has_free(x), False)
    check('W9 nonlinsolve solution count', lambda: len(nonlinear()), 10)
    # Both legacy solvers may return incomplete lists (see solve_generic).
    for solver in (solve_poly_system, solve):
        check(f'W9 {solver.__name__} completeness',
              lambda: len(solver(eqs, x, y) if solver is solve_poly_system
                          else solver(eqs, [x, y])), 10)
    check('W9 linear y constraint', lambda: nonlinsolve([eqs[0], y-1], [x, y]),
          FiniteSet(*[(CRootOf(x**5-x-2, j), 1) for j in range(5)]))


def radical_signs():
    # Both inner radicands vanish by expanding the square. Exercise different
    # assumption query orders with fresh caches, stopping at the first error.
    def q():
        return sqrt(-sqrt(3)-sqrt(2)+sqrt(2*sqrt(6)+5))-2

    def p():
        return 2*sqrt(-6+(-2+sqrt(2))**2+4*sqrt(2))+2*sqrt(2)

    def sample(name, operation, expected, equal):
        def run():
            for i in range(12):
                clear_cache()
                seed(i)
                value = operation()
                if not equal(value, expected):
                    return value
            return value
        check('W10 ' + name, run, expected, equal)

    def consistent(value, expected):
        return value is None or value is expected

    sample('q positive', lambda: q().is_positive, False, consistent)
    sample('q negative', lambda: q().is_negative, True, consistent)
    # The argument of -2 * cbrt(-2) on the principal branch is -2*pi/3.
    answer = 2**(2/3)*cmath.exp(-1j*mp.pi/3)
    w = (-2)**Rational(1, 3)
    sample('principal square root', lambda: N(sqrt(w*q()), 8),
           answer, lambda u, v: close(u, v, 1e-7))
    check('W10 simplified radicand', lambda: N(sqrt(-2*w), 8),
          answer, lambda u, v: close(u, v, 1e-7))
    sample('p negative', lambda: p().is_negative, False, consistent)
    # Probe construction independently of the value. Some assumption orders
    # recurse, while others produce a number with the wrong value.
    sample('log of negative p constructs a number', lambda: log(-p()).is_number,
           True, operator.eq)
    sample('log of negative p is finite', lambda: log(-p()).is_finite, True, consistent)
    sample('log of negative p', lambda: log(-p()).n(), 1.5*mp.log(2)+mp.j*mp.pi, close)
    clear_cache()


def assumptions_and_expansion():
    # Zero is real and is excluded from Q.imaginary.
    for label, given, expected in [('real', Q.real(x), None), ('zero', Q.zero(x), False),
                                   ('nonzero real', Q.nonzero(x), True)]:
        check('W11 imaginary product with ' + label,
              lambda: ask(Q.imaginary(x*y), given & Q.imaginary(y)), expected)
    check('W11 zero product', lambda: ask(Q.zero(x*y), Q.zero(x) & Q.imaginary(y)), True)
    check('W11 zero itself', lambda: ask(Q.imaginary(0)), False)
    check('W11 old assumptions',
          lambda: (Symbol('r', real=True)*Symbol('j', imaginary=True)).is_imaginary, None)

    # Inside the unit disk the beta density is (1-z)^(-1/2)/Gamma(1/2).
    # Outside it vanishes. Neither formula extends through the boundary.
    G = meijerg([[], [S.Half]], [[0], []], z)
    check('W12 expand then substitute one', lambda: hyperexpand(G).subs(z, 1), G.subs(z, 1))
    for point, expected in [(S.Half, sqrt(2/pi)), (1, G.subs(z, 1)), (2, S.Zero)]:
        check('W12 at ' + {S.Half: 'half', 1: 'one', 2: 'two'}[point],
              lambda: hyperexpand(G.subs(z, point)), expected, same)

    for degree in (2, 3):
        check(f'W13 singularity exponent {degree}',
              lambda: (x**2+SingularityFunction(x, -1, degree)).nseries(x, n=6),
              (x**2+(1+x)**degree).expand(),
              lambda u, v: (u.getO() is None or u.getn() >= 6) and same(u.removeO(), v))

    A = Symbol('a', positive=True)
    B = Symbol('b', real=True)
    # Real part of 1/(a-i*b). The fallback Integral is valid but incomplete.
    @cache
    def cosine():
        return integrate(exp(-A*x)*cos(B*x), (x, 0, oo))

    for freq in (1, -1, 0):
        check(f'W14 closed form at frequency {freq}', lambda: cosine().subs(B, freq),
              A/(A**2+freq**2), lambda u, v: not u.has(Integral) and same(u, v))

    # As explained in #5555, the computation is over the associated field.
    # Over ZZ itself the x coefficient of every ideal member would be even.
    for domain in (ZZ, QQ):
        Gbasis = groebner([2*x, 3*y], x, y, domain=domain)
        check(f'W15 {domain} basis', lambda: list(Gbasis), [x, y])
        check(f'W15 {domain} field membership', lambda: Gbasis.contains(x), True)


def period():
    T, w = symbols('T w')
    # Differentiate the period integral 2*pi/sqrt(1-b^2) of 1/(1+b*cos(T))
    # in b and negate. The sin(T) component integrates to zero.
    check('C1 constant denominator', lambda: integrate(cos(T+w), (T, 0, 2*pi)), 0)
    check('C1 full period',
          lambda: integrate(cos(T+w)/(cos(T)/2+1)**2, (T, 0, 2*pi)),
          -8*sqrt(3)*pi*cos(w)/9, same, seconds=22)


def exceptions():
    # An unevaluated Product is fine provided finite specialization works.
    for label, expr, value in [('quintic', k**5-k+1, 31*241),
                               ('mixed factors', k*(k**5-k+1), 6*31*241),
                               ('linear', k+1, 24)]:
        check('C3 ' + label, lambda: product(expr, (k, 1, n)).subs(n, 3).doit(), value)

    for endpoint in (1, -1):
        interval = Interval.Lopen(-1, 1) if endpoint == 1 else Interval.Ropen(-1, 1)
        check(f'C4 symbolic union endpoint {endpoint}',
              lambda: Union(Interval.open(-1, 1), FiniteSet(x, endpoint)),
              Union(interval, FiniteSet(x)))

    # All nonconstant terms in the defining 1F1 series contain (x)_j.
    H = hyper([x], [2], 1)
    check('C5 leading term', lambda: H.as_leading_term(x), 1, same)
    check('C5 limit', lambda: limit(H, x, 0), 1, same)
    check('C5 parameter set to zero', lambda: hyperexpand(H.subs(x, 0)), 1)

    # y^4+y+1 is positive for y<=-1 and for y>-1. All roots are nonreal.
    # Unknown is a valid assumptions answer (see #31147).
    @cache
    def root():
        return roots(y**4+y+1, y, multiple=True)[0]
    for label, query in [('is_real', lambda: root().is_real),
                         ('ask real', lambda: ask(Q.real(root()))),
                         ('ask positive', lambda: ask(Q.positive(root())))]:
        check('C6 ' + label, query, 'False or None', lambda u, _: u is False or u is None)

    # Eliminate x first, substituting x=y^2 into x*y=z.
    def ordered_basis():
        order = build_product_order((('lex', x), ('grlex', y, z)), [x, y, z])
        return list(groebner([x*y-z, y**2-x], x, y, z, order=order))

    check('C8 product order', ordered_basis, [x-y**2, y**3-z])
    check('C8 lex order', lambda: list(groebner([x*y-z, y**2-x], x, y, z)),
          [x-y**2, y**3-z])

    # G is exp(-z), which has no direction-independent value at complex infinity.
    M = meijerg([], [], [0], [], zoo)
    check('C9 complex infinity finiteness', lambda: M.is_finite, None)
    check('C9 complex infinity evalf', lambda: M.evalf(), M)
    check('C9 finite argument', lambda: meijerg([], [], [0], [], 1).evalf(),
          mp.exp(-1), close)
    # Near zero the positive 1/x term diverges logarithmically.
    check('C9 divergent integral',
          lambda: integrate(exp(-x)*sin(x)/x**2, (x, 0, oo)), oo, seconds=7)

    # Each hypothesis only says x>-1.
    r = Symbol('x', real=True)
    for scale in (2, pi, sqrt(2)):
        check(f'C10 multiplier {scale}', lambda: ask(Q.positive(r), Q.gt(scale*(r+1), 0)),
              None)

    @cacheit
    def truth(expr):
        return bool(expr)

    def wrapper():
        try:
            truth(x > 0)
        except TypeError as exc:
            return 'truth value' in str(exc)
        return False

    check('C11 cached relational retains TypeError', wrapper, True)
    integrand = x**(1+m)*cosh(b*x+a)
    check('C11 derivative of cosh integral', lambda: diff(integrate(integrand, x), x),
          integrand, same, seconds=6)

    check('C12 polar floor', lambda: floor(S.Half-3*exp_polar(I*pi)/2).evalf(), 2, close)
    check('C12 ordinary floor', lambda: floor(S.Half-3*exp(I*pi)/2).evalf(), 2, close)
    # t=-x gives sqrt(t^3-2)/sqrt(t). Split at the branch point.
    v = mp.root(2, 3)
    ref = mp.quad(lambda t: mp.sqrt(t**3-2)/mp.sqrt(t), [1, v, 3])
    check('C12 radical integral',
          lambda: integrate(-sqrt(-x)*sqrt(-x**3-2)/x, (x, -3, -1)), ref, close)

    w = (-1)**Rational(1, 3)
    K = QQ.algebraic_field(w)
    check('C13 field generator', lambda: K.from_sympy(w), K.unit)
    check('C13 multiply after conversion', lambda: 2*K.from_sympy(w), 2*K.unit)
    for factor in (S(2), S.Half):
        check('C13 convert ' + ('double' if factor == 2 else 'half'),
              lambda: K.from_sympy(factor*w), K.from_sympy(factor)*K.unit)
    # Both composita are Q(i,sqrt(3)), of degree four.
    for factor in (1, 2):
        check(f'C13 field with I and {factor} times generator',
              lambda: QQ.algebraic_field(I, factor*w).mod.degree(), 4)

    domain = ConditionSet(x, a >= 0, Interval(-sqrt(a), sqrt(a)))
    for value, answer in [(-1, S.EmptySet), (0, FiniteSet(0)), (4, Interval(-2, 2))]:
        check(f'C14 parameter {value}', lambda: domain.subs(a, value), answer)

    R, X, _ = ring('x y', QQ)
    for label, generators in [('leading zero', [R.zero, X]), ('trailing zero', [X, R.zero]),
                              ('two leading zeros', [R.zero, R.zero, X])]:
        check('C15 ' + label, lambda: ring_groebner(generators, R), [X])


def missed_results():
    # Substitution verifies this rational particular solution.
    particular = -x + 4*x/(2*x**2-1)
    eq = f.diff(x) - x**2 + 5 + f**2
    check('Riccati rational witness',
          lambda: cancel(particular.diff(x) - x**2 + 5 + particular**2), 0)
    check('Riccati rational solver', lambda: solve_riccati(f, x, x**2-5, S.Zero, S(-1)),
          particular, lambda sols, p: any(cancel(sol.rhs-p) == 0 for sol in sols))
    check('Riccati dsolve', lambda: dsolve(eq, f), 'solution of the Riccati equation',
          lambda sol, _: checkodesol(eq, sol, f)[0])

    # Gamma(t+1)=t*Gamma(t). Compare the actual simplification, without
    # running an additional simplifier on the returned ratio.
    for label, shift in [('half', S.Half), ('zero', 0), ('one', 1), ('pi', pi)]:
        check('gammasimp shift ' + label,
              lambda: gammasimp(gamma(n+shift+1)/gamma(n+shift)), n+shift)

    # Mellin convolution of exp(-t) with t^b exp(-t) gives
    # 2*z^(b/2)*K_b(2*sqrt(z)). For b=1/2 the Bessel K is elementary.
    for label, param, expected in [('repeated', 0, 2*besselk(0, 2*sqrt(z))),
                                   ('distinct', S.Half, sqrt(pi)*exp(-2*sqrt(z)))]:
        check('hyperexpand ' + label + ' parameters',
              lambda: hyperexpand(meijerg([], [], [0, param], [], z)), expected,
              lambda u, v: not u.has(meijerg) and same(u.rewrite(exp), v))


def mellin():
    # Integration by parts reduces this to the beta integral of x^s/(1+x^2).
    check('Mellin transform of atan', lambda: mellin_transform(atan(x), x, s),
          (-pi/(2*s*cos(pi*s/2)), (-1, 0), True),
          lambda u, v: isinstance(u, tuple) and u[1:] == v[1:] and same(u[0], v[0]),
          seconds=9)


def performance():
    # Root 8 lies on the +sqrt(2) branch of (c^5-c-1)^2=2.
    c = CRootOf(x**10-2*x**6-2*x**5+x**2+2*x-1, 8)
    check('CRootOf nonzero conjugate', lambda: N(c**5-c-1+sqrt(2), 15),
          2*sqrt(2), close, seconds=7)
    check('CRootOf exact cancellation', lambda: N(c**5-c-1-sqrt(2), 15),
          0, close, seconds=3)

    def convert():
        field = QQ.algebraic_field(sqrt(2), I, 2**Rational(1, 3), exp(I*pi/5))
        return field.from_sympy(sqrt(2))**2 == field(2)
    check('degree 48 field conversion', convert, True, seconds=3)


def ode_worker(output):
    first_order()
    output.send(lines)
    output.close()


if __name__ == '__main__':
    signal.signal(signal.SIGALRM, expire)
    seed(0)
    # Run the expensive first-order ODEs alongside the unrelated checks.
    # The fork inherits the deadline and signal handler, with separate caches.
    ctx = multiprocessing.get_context('fork')
    reader, writer = ctx.Pipe(duplex=False)
    worker = ctx.Process(target=ode_worker, args=(writer,))
    worker.start()
    writer.close()
    recurrences()
    ordinary_series()
    integrals()
    exponential_integrals()
    limits_and_roots()
    assumptions_and_expansion()
    exceptions()
    missed_results()
    mellin()
    radical_signs()
    performance()
    period()
    lines.extend(reader.recv())
    worker.join()
    for line in lines:
        print(line)
    raise SystemExit(int(any(line.startswith('BUG') for line in lines)))
