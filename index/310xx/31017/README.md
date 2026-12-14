# 31017: Solvers, integrals, assumptions, polys, series: 30 verified defects found while building a downstream package (wrong results, exceptions, two regressions)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31017](https://github.com/sympy/sympy/issues/31017) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-09 |
| **Updated** | 2026-11-10 |

## Body

> **AI disclosure.** This issue text and the underlying checks were produced by an AI agent (Claude Code, model Claude Fable 5.2) at the request of the account owner. The defects were met while building a downstream package on SymPy 1.14.0 (list kept in Upabjojr/sympy-extras#25); each one was then re-run by a separate, skeptical pass on master `1eb7878357` (2026-11-09) and on 1.14.0, the expected values were re-derived independently (quadrature, substitution into the equation), and sympy/sympy was searched for existing reports. Items of the original list that turned out to be fixed, already reported, or not defects are left out (see the end). Searches may have missed a duplicate.

One umbrella issue so the items can be triaged together; any of them can be split out. Every snippet starts from `from sympy import *` and states its symbols; outputs are from master. Unless marked *regression*, 1.14.0 behaves the same.

## 1. Wrong results

**W1. `rsolve` returns `0` for first-order hypergeometric recurrences, ignoring the initial condition**
```python
>>> n = Symbol('n', integer=True); y = Function('y')
>>> rsolve((n + 1)**2*y(n + 1) - y(n), y(n), {y(0): 1})        # 1/factorial(n)**2
0
>>> rsolve(y(n + 1) - (n + 1)*(n + 2)*y(n), y(n), {y(0): 1})   # factorial(n)*factorial(n + 1)
0
>>> rsolve((n + 1)*y(n + 1) - y(n), y(n), {y(0): 1})
1/factorial(n)
```
Cause: `rsolve_hyper` (`solvers/recurr.py:592-602`) takes `roots(p, n).keys()`, dropping multiplicities, and tries only single linear factors as `A`, `B`; Petkovšek's algorithm needs all monic divisors. Related: #27902 (also `0`, for higher order, attributed to a different cause).

**W2. `dsolve(..., hint='2nd_power_series_ordinary')` returns a wrong series with a leaked internal function `r(3)`**
```python
>>> x = Symbol('x'); f = Function('f')
>>> eq = (x**2 + 1)*f(x).diff(x, 2) + x*f(x).diff(x) + (x**3 + 2)*f(x)
>>> dsolve(eq, f(x), hint='2nd_power_series_ordinary')
Eq(f(x), -11*x**5*r(3)/20 + C2*(-x**5/20 - x**2 + 1) + C1*x*(1 - x**5/30) + O(x**6))
```
Substituting a polynomial ansatz gives `C2*(1 - x**2 + x**4/2 - x**5/20) + C1*(x - x**3/2 + 11*x**5/40) + O(x**6)`: the `x**4/2` and `-x**3/2` terms are missing. For `f'' + f'/(x + 2) + q*f` with `q = (3*x**3 + 16*x**2 + 28*x + 17)/((x + 1)**2*(x + 2)**2)` the default `dsolve` returns `Eq(f(x), O(1))`, and the explicit hint with `n=4` gives an `x**2` coefficient of `-497/64` instead of `-17/8`. Location: `ode_2nd_power_series_ordinary` in `solvers/ode/ode.py`. Closed #22525 showed the same `r(...)` symptom for Floats.

**W3. `dsolve` returns `y = C1*x` for a homogeneous first-order equation**
```python
>>> x = Symbol('x'); y = Function('y')
>>> eq = y(x).diff(x) - (2*x**3*y(x) - y(x)**4)/(x**4 - 2*x*y(x)**3)
>>> sol = dsolve(eq, y(x)); sol
Eq(y(x), C1*x)
>>> checkodesol(eq, sol, y(x))
(False, C1**4 + C1)
```
The general solution is `x**3 + y**3 = C*x*y`; `C1*x` is a solution only for `C1 = 0, -1`. The `factorable` and both `1st_homogeneous_coeff` hints return it.

**W4. `integrate(y**x, (x, 0, 2))` returns `2` for every `y <= 0`**
```python
>>> x, y = symbols('x y')
>>> r = integrate(y**x, (x, 0, 2)); r
Piecewise((y**2/log(y) - 1/log(y), (y > 0) & Ne(y, 1)), (2, True))
>>> r.subs(y, -2), N(((y**2 - 1)/log(y)).subs(y, -2))     # quadrature agrees with the second
(2, 0.200911111726264 - 0.910601514838311*I)
```
The antiderivative carries `Ne(log(y), 0)`; `Piecewise._handle_irel` (`functions/elementary/piecewise.py`) solves this x-independent condition over the reals and narrows it to `(y > 0) & Ne(y, 1)`, so the value at `y = 1` is used for all other `y`.

**W5. Definite integrals evaluated across a branch cut or a jump of the antiderivative**
```python
>>> z = Symbol('z')
>>> integrate(log(z)/z**2, (z, -I, -1))               # quadrature: 1 + pi/2 + I - I*pi
1 + pi/2 + I + I*pi
>>> N(integrate(csc(z), (z, 1 - I, 1 + I)))           # quadrature: +1.89879495*I
0.e-21 - 1.24279769984425*I
>>> integrate(acoth(z), (z, 0, 1)), N(acoth(S.Half))  # with SymPy's own acoth: log(2) - I*pi/2
(log(2) + I*pi/2, 0.549306144334055 - 1.5707963267949*I)
>>> integrate((z**(I/2))**I, (z, 0, 1)), integrate(log(z**I)**2, (z, 0, 1))   # quadrature: 1.91373, -1.45594
(2, -2)
```
The first three are off by `2*I*pi`, `I*pi`, `I*pi`. In the last two the antiderivatives (`2*z*(z**(I/2))**I`; `log(z**I)` replaced by `I*log(z)`) are valid only piecewise in `z`, with jumps at `z = exp(-(2*k + 1)*2*pi)` resp. for `z < exp(-pi)`.

**W6. `expint(2, x).series(x)` has a spurious `-I*pi*x`**
```python
>>> x = Symbol('x')
>>> s = expint(2, x).series(x, 0, 3); s
1 + x*(log(x) - 1 + EulerGamma - I*pi) - x**2/2 + O(x**3)
>>> s.removeO().subs(x, S(1)/10).n(), expint(2, S(1)/10).n()
(0.722463057190749 - 0.314159265358979*I, 0.722545022194021)
```
Cause: `Ei._eval_rewrite_as_Si` (`functions/special/error_functions.py:1232`) subtracts `I*pi` when `z.is_negative`; inside `series` the argument is `xp*exp_polar(I*pi)` with a positive dummy, which `is_negative`, although `Chi` of it has already produced the `I*pi`. `expint(3, x)` is affected in the `x**2` coefficient, and `Ei(xp*exp_polar(I*pi)).rewrite(Si)` loses `I*pi` for positive `xp`.

**W7. `limit(log(n**a + n**b)/log(n), n, oo)` returns `b`**
```python
>>> n, a, b = symbols('n a b', positive=True)
>>> L = limit(log(n**a + n**b)/log(n), n, oo); L
b
>>> L.subs({a: 3, b: 2}), limit(log(n**3 + n**2)/log(n), n, oo)
(2, 3)
```
Expected `Max(a, b)` or the `NotImplementedError: Result depends on the sign of sign(a - b)` that `limit((n**a + n**b)/n**b, n, oo)` raises. Same family as #22893, #8241.

**W8. `solveset` over the reals returns a point where the equation does not hold**
```python
>>> x = Symbol('x'); eq = log(x) + log(x - 1) - log(2)
>>> solveset(eq, x, S.Reals), eq.subs(x, -1)
({-1, 2}, 2*I*pi)
```
Same family as #16648 (`sqrt`).

**W9. `nonlinsolve` leaves an unknown free and `solve_poly_system`/`solve` return `[]` for a system with ten solutions**
```python
>>> x, y = symbols('x y'); eqs = [x**5 - x - 1 - y, y**2 - 2]
>>> nonlinsolve(eqs, [x, y])
{(x, -sqrt(2)), (x, sqrt(2))}
>>> solve_poly_system(eqs, x, y), solve(eqs, [x, y])
([], [])
```
`(x**5 - x - 1)**2 - 2` has ten roots; with `y - 1` in place of `y**2 - 2` the five `CRootOf` solutions are returned. Related: #23637.

**W10. Sign queries on a number containing an unrecognised zero vary from run to run and can be wrong**
```python
>>> z = -sqrt(3) - sqrt(2) + sqrt(2*sqrt(6) + 5)       # exactly 0
>>> q = sqrt(z) - 2                                    # so q == -2
>>> q.is_positive, q.is_negative
(True, False)
>>> N(sqrt((-2)**Rational(1, 3)*q), 8), N(sqrt(-2*(-2)**Rational(1, 3)), 8)
(-0.79370053 + 1.3747296*I, 0.79370053 - 1.3747296*I)
```
The outcome depends on the hash seed (in ten fresh processes `q.is_positive` was `True` in six, and the power was split wrongly at construction in seven). Likewise for `p = 2*sqrt(-6 + (-2 + sqrt(2))**2 + 4*sqrt(2)) + 2*sqrt(2)` (equal to `2*sqrt(2)`): `p.is_negative` is sometimes `True` and `log(-p)` is then `zoo`, or `log` raises `RecursionError`. Mechanism: `Expr._eval_is_extended_positive_negative` decides from `evalf(2)`, and `sqrt(z)` evaluates to rounding noise whose sign and realness depend on the precision. Related: #13298, #23874 (`InconsistentAssumptions` from such numbers).

**W11. `ask(Q.imaginary(x*y))` is `True` for real `x` and imaginary `y`, although `x` may be zero** (remainder of closed #27443)
```python
>>> x, y = symbols('x y')
>>> ask(Q.imaginary(x*y), Q.real(x) & Q.imaginary(y))
True
>>> ask(Q.imaginary(x*y), Q.zero(x) & Q.imaginary(y)), ask(Q.zero(x*y), Q.zero(x) & Q.imaginary(y))
(True, True)
```
#29939 fixed the `Q.real` handler only; the `Mul` handler of `ImaginaryPredicate` (`assumptions/handlers/sets.py`) still never asks whether the real factors are nonzero. The old assumptions answer `None`.

**W12. `hyperexpand` assigns a value at `z = 1` to a Meijer G function that is discontinuous there**
```python
>>> z = Symbol('z'); G = meijerg([[], [S(1)/2]], [[0], []], z)
>>> hyperexpand(G)
Piecewise((1/(sqrt(pi)*sqrt(1 - z)), Abs(z) < 1), (0, 1/Abs(z) < 1), (meijerg(((), (1/2,)), ((0,), ()), z), True))
>>> hyperexpand(G.subs(z, 1))
0
```
Cause: `simplify/hyperexpand.py:2387` tests `(re(m.nu) < -1) is not False`; the relational is a SymPy Boolean, never Python `False`, so the continuity condition is never applied.

**W13. `SingularityFunction._eval_nseries` uses the exponent as the series order**
```python
>>> x = Symbol('x')
>>> (x**2 + SingularityFunction(x, -1, 2)).nseries(x, n=6)      # (x + 1)**2 near 0
1 + 2*x + O(x**2)
```
`z, a, n = self.args` rebinds `n` (`functions/special/singularity_functions.py:225`). Not false, but truncated below the requested order.

**W14. `integrate(exp(-a*x)*cos(b*x), (x, 0, oo))` for `a > 0`, real `b` is conditional on `b > 0`**
```python
>>> a = symbols('a', positive=True); b = symbols('b', real=True); x = symbols('x')
>>> integrate(exp(-a*x)*cos(b*x), (x, 0, oo))
Piecewise((1/(a*(1 + b**2/a**2)), Eq(Abs(arg(b)), 0)), (Integral(exp(-a*x)*cos(b*x), (x, 0, oo)), True))
```
The integral is `a/(a**2 + b**2)` for every real `b`.

**W15. `groebner(F, domain=ZZ)` returns the basis over QQ labelled `domain='ZZ'`** (low priority; documentation or feature request)
```python
>>> x, y = symbols('x y'); G = groebner([2*x, 3*y], x, y, domain=ZZ)
>>> G, G.contains(x)
(GroebnerBasis([x, y], x, y, domain='ZZ', order='lex'), True)
```
`x` is not in the ideal `<2*x, 3*y>` of `ZZ[x, y]`.

## 2. Exceptions and hangs

**C1. *Regression*: `integrate` over a period does not return**
```python
>>> T, w = symbols('T w')
>>> integrate(cos(T + w)/(cos(T)/2 + 1)**2, (T, 0, 2*pi))    # 1.14.0: -8*sqrt(3)*pi*cos(w)/9
(no result after 150 s)
```
`Expr._eval_interval` (`core/expr.py`) iterates `for s in singularities` over the `solveset` result, which on master is a `Union` of `Intersection(ImageSet(...), Interval(0, 2*pi))` with non-real image points; iterating it never yields and never stops.

**C2. *Regression*: `dsolve` raises `TypeError` from the 2F1 matcher**
```python
>>> x = Symbol('x'); f = Function('f')
>>> dsolve(f(x).diff(x, 2) + f(x).diff(x)/(x + 2) + f(x)/(x + 1)**2, f(x))    # 1.14.0: a power series
TypeError: Invalid comparison of non-real 1 + sqrt(3)*I
```
`min(list(roots(eqs[2], c)))` at `solvers/ode/hypergeometric.py:201`. Same matcher as #25882.

**C3. `product` of a polynomial with a factor that `roots` cannot solve**
```python
>>> k, n = symbols('k n')
>>> product(k**5 - k + 1, (k, 1, n))
AttributeError: 'Poly' object has no attribute 'is_polynomial'
```
`concrete/products.py:331-335`: `quo(poly, Q.as_poly(k))` returns a `Poly` that is passed to `Product`; `Q` is also built from the upper limit `n` instead of `k`.

**C4. `Union` of an open interval with a `FiniteSet` containing a symbol**
```python
>>> x = Symbol('x')
>>> Union(Interval.open(-1, 1), FiniteSet(x, 1))
TypeError: did not evaluate to a bool: Eq(x, -1)
```
`sets/handlers/union.py:128` uses `a.start not in b`. Related: #16982.

**C5. `as_leading_term` and `limit` of `hyper` with a parameter depending on the variable**
```python
>>> x = Symbol('x')
>>> hyper([x], [2], 1).as_leading_term(x)
AttributeError: 'TupleArg' object has no attribute 'as_independent'
>>> limit(hyper([x], [2], 1), x, 0)
AttributeError: 'TupleArg' object has no attribute '_eval_is_meromorphic'
```
Related: #24879.

**C6. `ask(Q.real(r))` / `ask(Q.positive(r))` for a quartic radical root**
```python
>>> y = Symbol('y'); r = roots(y**4 + y + 1, y, multiple=True)[0]
>>> r.is_real
>>> ask(Q.real(r))
AttributeError: 'Add' object has no attribute '_prec'
```
`assumptions/handlers/sets.py:244` and `handlers/order.py:258` assume that `evalf(2)` returns a `Float`.

**C7. `dsolve` recursion (Kamke 1.113)**
```python
>>> x, a, y = Symbol('x'), Symbol('a'), Function('y')
>>> dsolve(a*sqrt(x**2 + y(x)**2) + x*y(x).diff(x) - y(x), y(x))     # a = 1 works
RecursionError: maximum recursion depth exceeded
```

**C8. `groebner` with a product order**
```python
>>> from sympy.polys.orderings import build_product_order
>>> x, y, z = symbols('x y z')
>>> O = build_product_order((("lex", x), ("grlex", y, z)), [x, y, z])
>>> groebner([x*y - z, y**2 - x], x, y, z, order=O)
TypeError: unhashable type: '_ItemGetter'
```
`ProductOrder.__hash__` hashes `_ItemGetter` objects, which define `__eq__` without `__hash__`. Related: #8033.

**C9. `meijerg(..., zoo)`: `evalf` and the assumptions raise; a divergent integral reaches it**
```python
>>> meijerg([], [], [0], [], zoo).is_finite
AttributeError: 'NoneType' object has no attribute 'has'
>>> x = Symbol('x'); integrate(exp(-x)*sin(x)/x**2, (x, 0, oo))
AttributeError: 'NoneType' object has no attribute 'has'
```
`functions/special/hyper.py:713`: `self.argument._eval_evalf(prec)` is `None` for `zoo`.

**C10. `AssertionError` in the LRA solver**
```python
>>> x = Symbol('x', real=True)
>>> ask(Q.positive(x), Q.gt(2*(x + 1), 0))
>>> ask(Q.positive(x), Q.gt(pi*(x + 1), 0))
AssertionError
```
`logic/algorithms/lra_theory.py:305-312`: the coefficient `pi` of the undistributed product is stripped after the constant terms were separated, so `1` is taken as a variable. Related: #30150.

**C11. The cache wrapper turns a `TypeError` into an `AttributeError`**
```python
>>> x, m, b, a = symbols('x m b a')
>>> integrate(x**(1 + m)*cosh(b*x + a), x)
AttributeError: 'LazyExceptionMessage' object has no attribute 'startswith'
```
`core/cache.py:74` calls `e.args[0].startswith('unhashable type:')`, but `Relational.__bool__` raises `TypeError(LazyExceptionMessage(...))`. Any `@cacheit` function that uses a relational as a bool is affected. The underlying `TypeError` is #26510.

**C12. `PrecisionExhausted` escapes from `floor(...).evalf()` and from `integrate`**
```python
>>> floor(S.Half - 3*exp_polar(I*pi)/2).evalf()          # the argument is exactly 2
PrecisionExhausted
>>> x = Symbol('x'); integrate(-sqrt(-x)*sqrt(-x**3 - 2)/x, (x, -3, -1))
PrecisionExhausted
```

**C13. Algebraic fields generated by `(-1)**(1/3)` reject rational multiples of the generator**
```python
>>> w = (-1)**Rational(1, 3); K = QQ.algebraic_field(w)
>>> K.from_sympy(2*w)                    # K.from_sympy(w) and 2*K.from_sympy(w) work
CoercionFailed: 2*(-1)**(1/3) is not a valid algebraic number in QQ<(-1)**(1/3)>
>>> QQ.algebraic_field(I, 2*w)           # QQ.algebraic_field(I, w) works
NotInvertible: zero divisor
```
Related: #18874.

**C14. `ConditionSet.subs` substitutes into the base set before looking at the condition**
```python
>>> x, a = symbols('x a')
>>> ConditionSet(x, a >= 0, Interval(-sqrt(a), sqrt(a))).subs(a, -1)      # expected EmptySet
ValueError: Non-real intervals are not supported
```
`sets/conditionset.py:233`. Neighbour of #30692.

**C15. Ring-level `groebner` with a leading zero polynomial** (minor)
```python
>>> from sympy.polys.rings import ring
>>> from sympy.polys.groebnertools import groebner
>>> R, x, y = ring('x y', QQ)
>>> groebner([R.zero, x], R)             # groebner([x, R.zero], R) gives [x]
ZeroDivisionError: polynomial division
```

## 3. Missed results (limitations)

- `solve_riccati(f(x), x, x**2 - 5, S.Zero, S(-1))` returns `[]` although `-x + 4*x/(2*x**2 - 1)` solves `f' = x**2 - 5 - f**2`: `solvers/ode/riccati.py:824` (`if len(poles):`) skips the whole search, including the expansion at infinity, when there are no finite poles. `dsolve` then fails with the `TypeError` of #29904.
- `gammasimp(gamma(n + Rational(3, 2))/gamma(n + Rational(1, 2)))` is returned unchanged (expected `n + 1/2`), while the shifts `1` and `pi + 1` vs `pi` reduce: `_rf` in `simplify/gammasimp.py` peels only `Integer` constants.
- `hyperexpand(meijerg([], [], [0, 0], [], z))` stays unevaluated (it is `2*besselk(0, 2*sqrt(z))`; distinct parameters work), and `mellin_transform(atan(x), x, s)` stays unevaluated (`-pi/(2*s*cos(pi*s/2))` on `-1 < re(s) < 0`).
- Speed: with `c = CRootOf(x**10 - 2*x**6 - 2*x**5 + x**2 + 2*x - 1, 8)`, `N(c**5 - c - 1 - sqrt(2), 15)` (exactly zero) takes about a minute while the nonzero conjugate expression takes a second (cf. #15743); `K.from_sympy(sqrt(2))` in `K = QQ.algebraic_field(sqrt(2), I, 2**Rational(1, 3), exp(I*pi/5))` (degree 48) takes about 30 s.

## 4. Left out of this issue

Already reported, with the same defect: `resultant` sign (#10666), `FracElement` negative powers (#30159), `rsolve` returning `0` in steps of two (#27902), `Sum(sin(n)/n).is_convergent()` (#22590), `solveset(Eq(atan(x), 2), x, S.Reals)` (#30114), the Riccati `TypeError` (#29904), `ConditionSet.subs` not substituting in the condition (#30692), `simplify` on `hyper` residuals (#17702). Fixed on master since 1.14.0: 14 items of the original list (among them #28142, #27443 for `Q.real`, the wrong cached hash of `PolyElement.exquo`, `Piecewise` dropping an unevaluated `Eq`). Dropped as not defects or not reproducible after the recheck: 30 items.

