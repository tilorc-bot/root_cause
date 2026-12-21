# SymPy 31017

The failures have several independent causes. For example, a polynomial rescaling drops a factor of the independent variable in W3, and a forced logarithm combination admits extraneous roots in W8. Several exceptions occur while evaluating intermediate expressions, well before the requested operation produces a result.

I investigated the 65 failing comparisons in the 140-check run on `3de2294ddc`. Headings below refer to groups in `repro.py`. Unless subdivided, a heading covers every failing comparison in that group. Paths are relative to `sympy/` at this commit. I recorded local variables at the indicated lines with Python line monitoring, inspected exception frames and ran reduced examples. The performance measurements include separate runs beyond the script's time limits. The coverage checks also flag missing evaluations, including documented limitations.

## Series and differential equations

### W2 — Missing initial equations and a separate loss of order

**Polynomial and short series.** In `solvers/ode/ode.py`, `ode_2nd_power_series_ordinary` builds summands indexed by their first valid power. Lines 2480–2497 attempt to handle powers below the latest start.

```python
maxval = max(suminit)
for term in seriesdict:
    val = seriesdict[term]
    if val != maxval:
        for i in range(val, maxval):
            teq += term.subs(n, val)
...
sol = solve(teq, maxf)
```

The loop repeatedly evaluates at `val` regardless of `i` and adds contributions for different powers into a single equation. Only one coefficient is determined. The later loop starts at the shift needed for the full recurrence and uses `for _ in range(tcounter, terms - 3):` (2515). Its count takes no account of gaps in the initial coefficients.

* For the polynomial example I saw starts 0 and 3, `teq = 6*r(0) + 6*r(2)` and `startiter = 3`. The dictionary keys progressed from 2 to 2,5 to 2,5,6. No equations for 3 or 4 were solved. The fifth coefficient still contained `-11*r(3)/20`. Equating the missing powers separately gives `6*r(3)+3*r(1)=0` and `12*r(4)+6*r(2)=0`.
* For the rational equation with `n=4`, the cleared leading polynomial had constant 8. Its actual constant equation is `16*r(2)+4*r(1)+34*r(0)=0`. I recorded `teq = 497*r(0)+16*r(1)+64*r(2)`, `startiter=4`, `tcounter=1`. The second loop has range(1,1), explaining both the factor 497/64 and the missing cubic.

**Default rational equation, both checks.** The recurrence also misbehaves here, but it still returned two constants and `O(x**6)` to `odesimp`. The dictionary again included the out-of-range coefficient 6. Collection put terms in `x**6` inside both constant multiples. At `constantsimp` (same file, 2112–2123), `commons, rexpr = cse(expr)` extracted `x**5`, `x**6` and `x**2`. I saw `rexpr = [Eq(f(x), O(1))]` immediately, before restoring the replacements.

In `simplify/cse_main.py`, `tree_cse._rebuild` (830–832) does `new_args = list(map(_rebuild, args))` and `new_expr = expr.func(*new_args)`. This also rebuilds the Order with a temporary independent of x. In `series/order.py`, `Order.__new__` (308–309) does `if not expr.has(*variables) and not expr.is_zero:` followed by `expr = S.One`. Thus `Order(z,(x,0))` gave `O(1)`. Independently, `cse(a*(1+x**6)+b*(2+x**6)+O(x**6))` gave `([(x0,x**6)], [O(1)])`. All regular terms have already been absorbed when the temporary is restored.

### W3 — All five solver selections

I followed both homogeneous substitutions through `odesimp` in `solvers/ode/ode.py` (1731, 1763). Before `eqsol = solve(eq, func, force=True, rational=False if floats else None)`, one form was `log(x) = C1 + log(y/x) - log(1+y**3/x**3)`. Both versions lead to the cubic `y**3 - A*x*y + x**3` with `A=exp(C1)`, up to factors cleared from denominators. The returned radicals were already x times quantities independent of x. Then `eq[i] = constantsimp(eqi, constants)` absorbed those quantities. The default, factorable and best selections also returned the line with residual numerator `C1**4+C1`.

The loss occurs in `polys/polyroots.py`, `preprocess_roots` (794–825), called by `roots` at 1156.

```python
if strip[0] < strip[-1]:
    strip = reversed(strip)
    reverse = True
...
for a, b in zip(base, strip):
    ...
    _ratio = b // a
...
poly = poly.eval(gen, 1)
coeff *= gen**(-ratio)
```

The y exponents are (3,1,0) and the x exponents (0,1,3). Reversing the latter gives an exact match, although the total degrees are 3,2,3. The scaling `y=x*z` leaves `z**3 - A*z/x + 1` after division by `x**3`. Calling the preprocessor directly returned multiplier x and `Poly(y**3 - A*y + 1, y)`. I ran `roots` on the symbolic cubic and evaluated the original polynomial at each root with x=2, A=1. Absolute residuals were about 5.30, 3.48 and 3.48. In a separate process I bypassed just this preprocessing with the identity pair `(1, poly)`. All three residuals were zero to eight decimal places.

### C2 — A nonreal comparison in classification

In `solvers/ode/hypergeometric.py`, `match_2nd_2F1_hypergeometric` (199–201) uses

```python
_c = 1 - factor(sqrt(1+eqs[2].lhs))
if not _c.has(Symbol):
    _c = min(list(roots(eqs[2], c)))
```

Being symbol-free does not imply orderability. I captured singular points `[-1,-2]`, transformed invariant `-(x**2+4)/(4*x**2*(x-1)**2)` and `Eq(-4,c*(c-2))`. The two roots are `1 ± sqrt(3)*I`. The traceback ends at `StrictLessThan` during `min`.

I also called the matcher directly on the original ODE on 1.14.0. It raised the same exception. What changed is reachability. In `solvers/ode/single.py`, `Factorable._matches` (866–875) uses `is_reduced = sum(ms) > 1 or den.has(f(x))`. I measured False on master and True on 1.14.0. The older default selected `factorable` and rearranged the equation around the first derivative. A wrapper on `match_2nd_hypergeometric` recorded an empty match on that rearrangement. On master, `SecondHypergeometric._matches` reaches line 2076 on the original equation.

### C7 — Reciprocals alternate indefinitely

I traced `dsolve` into `odesimp` via `solvers/ode/single.py:1729`. The implicit equation was `log(y) = C1 - log(x/y) - asinh(y/x)/a`. In `solvers/solvers.py`, `_tsolve` (2710–2715, 2874–2884) tests `if eq in flags['tsolve_saw']:` and later performs a change of variable using the minimum exponent of the unknown in powers inside logs.

```python
if spow != 1:
    p = sym**spow
    u = Dummy('bivariate-cov')
    ueq = eq.subs(p, u)
    if not ueq.has_free(sym):
        sol = _vsolve(ueq, u, **flags)
```

For six consecutive calls I recorded `spow=-1`. The logs alternate between `log(y)+log(x/y)` and `log(1/u)+log(u*x)`, with the asinh argument changing accordingly. Each trip creates a distinct dummy, defeating the equality test. The exception stack repeated `_tsolve → _vsolve → _solve`. With a=1 the solver returned `x*sinh(C1-log(x))` and the residual check passed.

### Riccati — Missed solution and exception

In `solvers/ode/riccati.py`, `solve_riccati` (824–842) places the search including `d = construct_d(num, den, x)` under `if len(poles):`. With numerator `x**2-5` and denominator 1 I saw `poles=[]` and `presol=[]`. The search at infinity never ran. The rational function in the check gave zero residual by cancellation. With `2/x**2` in place of the polynomial the search returned two solutions including `-1/x`.

For `dsolve`, `gensol=True` exposes a second defect. In `get_gen_sol_from_part_sol` (759–760) the empty case does `return []`. Line 896 does `sols = [get_gen_sol_from_part_sol(part_sols, a, x)]`. I observed `sols=[[]]` at 901 and `y=[]` at `riccati_inverse_normal` (247), where `return -y/b2 + bp` negates a list.

## Integrals and transforms

### W5 — Five errors in handling branches

I recorded the primitive passed by `Integral.doit` (`integrals/integrals.py:954`, `evalued = Add(*others)._eval_interval(x, a, b)`), the endpoint values and the candidate singularities. Four failures concern evaluation of locally valid primitives. In `core/expr.py`, `Expr._eval_interval` (1009–1066), the nested `_eval_endpoint` starts with

```python
C = self.subs(x, c)
if C.has(S.NaN, S.Infinity, S.NegativeInfinity,
         S.ComplexInfinity, AccumBounds):
```

Only those exceptional substitutions trigger endpoint limits. The interval computation starts with `value = B - A`. Its correction loop is gated by `if a.is_comparable and b.is_comparable:` and searches zeros of `self.cancel().as_numer_denom()[1]` and `logterm.args[0]`.

* **Log from below.** For `-(log(z)+1)/z`, B was `1+I*pi` at -1. The path approaches argument −π, so the limiting B is `1-I*pi`. The finite substitution selects the other bank. The upper path agreed with the substituted value.
* **Cosecant.** The primitive was `(log(cos(z)-1)-log(cos(z)+1))/2`. Along `z=1+it`, the first log argument crosses the negative real axis from above to below at t=0. The primitive jumps by −iπ. Neither complex path entered the real interval scan. Endpoint subtraction gave −1.242798i instead of 1.898795i.
* **Acoth.** I got `(z-1)*acoth(z)+log(z+1)`, A=−iπ/2, B=log(2) and an empty scan. In `functions/elementary/hyperbolic.py`, `acoth.eval` (1825–1826) has `elif arg.is_zero:` then `return pi*I / 2`. In contrast, `acoth(1/100000).n()` gave about `0.00001-1.570796i`. The right limit of the primitive at zero is +iπ/2.
* **Nested powers.** I got `2*z*(z**(I/2))**I`, A=0, B=2 and an empty scan. The phase of the inner power crosses the cut at `z=exp(-2*pi*(2*k+1))` for k≥0. These are neither denominator zeros nor logarithm zeros. Summing over the phase intervals with `t=-log(z)` gives `2-1/cosh(pi)`.

**Squared principal log.** Here the integrand has already changed in `integrals/risch.py`, `DifferentialExtension._rewrite_logs` (428–432).

```python
lbase = log(i.args[0].base)
logs.append(lbase)
new = i.args[0].exp*lbase
self.newf = self.newf.xreplace({i: new})
```

I saw `i=log(z**I)` and `new=I*log(z)` with the integration dummy in place of z. The primitive reaching interval evaluation was `-z*log(z)**2+2*z*log(z)-2*z`. Its derivative uses the unwrapped phase even below `exp(-pi)`. The only detected point was 0. Integration of the wrapped square gives `-2+2*pi/sinh(pi)`.

### C1 — The singularity iterator never produces a first point

In the same `Expr._eval_interval` (1047–1053), `singularities = solveset(self.cancel().as_numer_denom()[1], x, domain=domain)` leads to `for s in singularities:`. I recorded the correct endpoint difference `-8*sqrt(3)*pi*cos(w)/9` before the stall. The set was a union of four unevaluated intersections of integer images with `[0,2*pi]`. The images had the form

```text
-2*i*(log(sqrt(2 ± sqrt(3))) + i*(2*n*pi ± pi/2)).
```

Each has constant nonzero imaginary part. In `sets/handlers/intersection.py` the ImageSet–Interval handler (360–396) restricts a linear image to an interval only under `if all(v.is_comparable for v in [a, b, c, d]):`. The intercept fails that test. In `sets/sets.py`, `Intersection.__iter__` (1635–1642) runs `for x in s:` then `if x in other: yield x`. The iterable source is the infinite image. Every point is rejected. Even the round-robin union waits for the first iterator.

I isolated one image. Its first eight values all failed membership and `next(iter(image & interval))` exceeded two seconds. The identical intersection simplified to EmptySet on 1.14.0. The full call finished there in about 18 seconds and exceeded 90 seconds on master outside the check script.

### W14 — Closed form coverage at 0 and −2

In `integrals/meijerint.py`, `_meijerint_definite_4` (2064, 2071) combines the two-G convergence test with `cond = And(cond, _check_antecedents(f1_, f2_, x))` and then calls `_my_unpolarify`. In `_check_antecedents` (1036–1037, 1221–1223) the boundary test is `c11 = Eq(Abs(unbranched_argument(sigma)), bstar*pi)` and the alternatives are combined with `r = Or(*conds)`.

I recorded `sigma=polar_lift(b)**2/4`, `bstar=0`, `cstar=1` and `r=Eq(2*Abs(arg(b)),0)`. This became `Eq(Abs(arg(b)),0)`. The sufficient phase condition survives in the Piecewise even though the original cosine is even and at zero becomes 1. Substitution at +2 chose the closed form, at −2 and 0 the unevaluated integral. These branches leave work undone.

### C9 — Evaluating a Meijer G at complex infinity

In `functions/special/hyper.py`, `meijerg._eval_evalf` (713–714) does

```python
znum = self.argument._eval_evalf(prec)
if znum.has(exp_polar):
```

I got None directly from `zoo._eval_evalf(57)`. The method assumes an expression. Direct evalf reached this line with precision 57, and a sign query while determining finiteness reached it with precision 2. For the divergent integral, `_eval_endpoint` substituted 0 into the primitive. During multiplication, zero testing of a different G with argument zoo reached this same line at precision 2. The finite argument 1 gave the correct exponential value. The crash precedes any numerical G evaluation in mpmath.

### C11 — Comparing symbolic strip widths

The cache check passed. In the integral, I traced the shifted exponential rewrite of cosh through `integrals/meijerint.py:_rewrite_single` (1573) to `integrals/transforms.py:_mellin_transform` (321–323).

```python
conds = [process_conds(c) for c in disjuncts(cond)]
conds = [x for x in conds if x[2] != False]
conds.sort(key=lambda x: (x[0] - x[1], count_ops(x[2])))
```

The three surviving strips had endpoints (0,∞), (0,∞), (0,−re(m)). Sorting compares −∞ with re(m). The resulting relational has no Python truth value. I reproduced the TypeError at the sort. On 1.14.0 the cache also raised an AttributeError while handling that exception.

### Mellin — Arctangent

In `integrals/transforms.py:_mellin_transform` (269–275), `F = integrator(x**(s - 1) * f, x)` yielded the original Integral with a fresh s. It hits `if not F.is_Piecewise:` and raises `IntegralTransformError`. The default `IntegralTransform.doit` fallback (206) returns `coeff*self.__class__(*([Mul(*rest)] + list(self.args[1:])))`.

I tested the underlying Meijer integration path separately. In `integrals/meijerint.py:_rewrite_single` (1502, 1542–1543), `if t in _lookup_table:` provides no direct atan representation and `if not recursive: return None` ends the nonrecursive lookup. I obtained None for both `_rewrite_single(atan(x),x,False)` and `meijerint_definite(x**(s-1)*atan(x),x,0,oo)`. Recursive lookup also returned None. I traced its attempted Mellin transforms of atan and scaled atan to unevaluated integrals. The fallback at 1573–1593 catches `IntegralTransformError` and sets `g = None`. With `needeval=True` the public call raised IntegralTransformError. The transform of the derivative at s+1 evaluated to `pi/(2*cos(pi*s/2))`, giving the check's value by integration by parts on −1 < Re(s) < 0.

## Limits, special functions and assumptions

### W6 — A polar boundary value loses iπ

In `functions/special/error_functions.py`, `expint._eval_nseries` (1444–1451) uses `f = self._eval_rewrite_as_Ei(*self.args)` for integers greater than one. At zero `Ei._eval_nseries` (1263–1265) calls `self._eval_rewrite_as_Si(*self.args)`. That method (1232–1236) uses

```python
if z.is_negative:
    return Shi(z) + Chi(z) - I*pi
else:
    return Shi(z) + Chi(z)
```

I traced both series to the subtraction with `z = _x*exp_polar(I*pi)`. For positive u, I measured `z.is_negative=True`, `Shi(z)=-Shi(u)` and `Chi(z)=Chi(u)+I*pi`. The subtraction converts the upper polar value to the real-axis value. The explicit Si rewrite loses exactly this term. In the Ei forms of orders 2 and 3 the multipliers of Ei were x and −x²/2, respectively, explaining both unwanted coefficients and the −0.314159i at x=0.1. Order 1 went directly through its own Si rewrite.

### W7 — A power depending on the scale becomes a coefficient

In `series/gruntz.py:mrv_leadterm` (525–535) the leading-term attempt failed and the fallback used

```python
_series = f._eval_nseries(w, n=n0+incr, logx=logw, cdir=0)
...
series = _series.expand().removeO()
lt = series.leadterm(w, logx=logw)
```

I recorded the first leading coefficient `log(exp(a*n)+exp(b*n))/n`. The next pass used `logw=-b*n` and `f=log((w+w**(a/b))/(w*w**(a/b)))/n`. In `core/power.py:Pow._eval_nseries` (1550–1555) a symbolic exponent on this base goes through `res = exp(e*log(b))._eval_nseries(x, n=n, logx=logx, cdir=cdir)`. I called the method directly on `x**(a/b)` with logx=−b*n and got `exp(-a*n)`, independent of the formal x.

In `functions/elementary/exponential.py:log._eval_nseries` (1048–1059) the fallback calls `a, b = s.removeO().leadterm(t, cdir=1)`. The observed s was `exp(a*n)+1/t`. It chose (1,−1) and treated `t*exp(a*n)` as a small correction. In fact this is `exp((a-b)*n)`. Gruntz then took the constant b from `b+w*exp(a*n)/n`. This explains the symbolic answer and why specializing it at (3,2) fails while specializing first gives 3.

### W10 — Sign decisions from an inaccurate imaginary component

I replayed the script's hash and assumptions seeds in fresh interpreters, recording the numerical tuples and predicate results before printing expressions. Both inner radicands are exactly zero, by squaring `sqrt(2)+sqrt(3)` and expanding `(sqrt(2)-2)**2`, respectively.

1. In `core/evalf.py:evalf_pow` (858–884) the square-root branch takes `xre, xim, re_acc, im_acc = result`. For a real input it uses `if mpf_lt(xre, fzero): return None, mpf_sqrt(mpf_neg(xre), prec), None, prec`. The returned imaginary accuracy is the requested precision even when the real input has no reliable sign. For seeds (2,4) I saw the first zero represented at 24 bits as −2⁻⁶⁸ with accuracy 0, and at 56 bits as +2⁻¹⁹³ with accuracy −1. The second zero appeared as −5·2⁻⁸⁴ with accuracy −1.
2. In `core/expr.py:Expr._eval_is_extended_positive_negative` (961–972), `f = self.evalf(2)` is followed by `if r._prec != 1 and i._prec != 1:` and `return bool(not i and ((r > 0) if positive else (r < 0)))`. I observed `-2.0 + 5.8e-11*I` for q and `2.8 + 1.0e-12*I` for p. The imaginary components pass the precision check and veto either sign. In `core/assumptions.py:_ask` (574–596), `assumptions.deduce_all_facts(((fact_i, fact_i_value),))` propagates results and `shuffle(new_facts_to_check)` varies the traversal. In the failing q run the extended-negative test returned False. Together with real and nonzero this implied positive. Similarly p's extended-positive test returned False and p was inferred negative. The control seeds (1,0) gave q the correct sign.
3. **Principal square root.** `core/mul.py:Mul._eval_power` (782) calls `p._eval_expand_power_base()`. In `core/power.py` (931–933, 995–1008) `return fuzzy_bool(x.is_extended_nonnegative)` puts q in the nonnegative group. I recorded the constructed expression as `(-2)**(1/6)*sqrt(q)` for (2,4), versus the unsplit `sqrt((-2)**(1/3)*q)` for (1,0). The two numerical results have opposite signs.
4. **Logarithms.** In `functions/elementary/exponential.py:log.eval` (791–800), `if arg.is_negative: return pi * I + cls(-arg)` precedes `if arg.is_zero: return S.ComplexInfinity`. For (2,4) the real −p got False for both strict signs, implying zero. Seeds (1,0) also gave zoo. With (1,4) I recorded repeated visits to line 793 with alternating arguments −p and p, until RecursionError. This last run queried a newly negated expression inside the recursion. The initial standalone test of p had returned False.

### W11 — Parity ignores a possible zero factor

In `assumptions/handlers/sets.py` the `ImaginaryPredicate` handler registered for Mul (580–598) has

```python
for arg in expr.args:
    if _ask_recursive(Q.imaginary(arg), assumptions):
        result = result ^ True
    elif not _ask_recursive(Q.real(arg), assumptions):
        break
else:
    if reals == len(expr.args):
        return False
    return result
```

I traced x and y under each hypothesis. Both real x and zero x pass the real test, y toggles the parity, and `reals` stays at its initial 0. There is no nonzero test. The handler returns True in both cases even though `Q.imaginary` excludes zero. A separate zero query proved the product zero under the second hypothesis.

### C5 — Hypergeometric parameter tuples reach scalar methods

In `functions/special/hyper.py`, `TupleArg` subclasses Tuple (31) and provides elementwise leading terms. The scalar argument of `hyper([x],[2],1)` tends to 1, so `hyper._eval_as_leading_term` (265–268) falls through to `return super()._eval_as_leading_term(x, logx=logx, cdir=cdir)`.

* In `core/function.py:Function._eval_as_leading_term` (847–849), `if any(x in a.free_symbols and o.contains(a) for a in args):` sends the tuple containing x into `Order.contains`. My stack ended in `series/order.py:Order.__new__` (270) at `expr = expr.as_independent(*args, as_Add=False)[1]`.
* The limit instead reached `Function._eval_is_meromorphic` (673–677). Only the first argument contains x, so it passes the early test on `self.args[1:]`, then runs `arg = self.args[0]` and `if not arg._eval_is_meromorphic(x, a):`. That method is also absent on TupleArg.

With x in the scalar argument of `hyper([1],[2],x)`, both checks returned 1.

### C10 — A constant becomes an LRA variable

In `logic/algorithms/lra_theory.py:LRASolver.from_encoded_cnf` (302–312) the sequence is

```python
vars, const = _sep_const_terms(expr)
vars, var_coeff = _sep_const_coeff(vars)
const = const / var_coeff
terms = Add.make_args(vars)
for term in terms:
    term, _ = _sep_const_coeff(term)
    assert len(term.free_symbols) > 0
```

I logged `expr=-pi*(x+1)`, `const=0`, `var_coeff=-pi`, `vars=x+1`, `terms=(1,x)`. Removing the factor exposes an additive constant after constant extraction. The assertion sees 1. With 2 the input was distributed to `-2*x-2`, giving normalized constant 1 and only x in terms.

### C12 — Both calls hit the same undecidable floor

In `core/evalf.py:get_integer_part.calc_part` (405–410, 449–455) `is_int = exponent == 0` was False for the normalized binary tuple (0,1,1,1) representing 2. The subsequent boundary test uses

```python
re_im = Add(re_im, -nint, evaluate=False)
x, _, x_acc, _ = evalf(re_im, 10, options)
...
except PrecisionExhausted:
    if not re_im.equals(0):
        raise PrecisionExhausted
```

I saw the difference `re(1/2-3*exp_polar(I*pi)/2)-2`, accuracy −1 and `.equals(0)` returning None. The Boolean test treats the undecided identity as a failed equality. With ordinary exp the check gave 2.

The integral's traceback passed through `integrals/meijerint.py:_meijerint_indefinite_1` (1736), `r = hyperexpand(r.subs(t, a*x**b), place=place)`. During a power substitution the assumptions engine called evalf on exactly the same floor. The nearest integer, low-accuracy difference and final frame were identical to the direct example.

### Gamma and Meijer G expansion coverage

**Gamma.** In `simplify/gammasimp.py:_gammasimp` (98–99) gamma arguments become `_rf(1, (n - 1).expand())`. In `_rf.eval` (481–488), `c, _b = b.as_coeff_Add()` is followed by `if c.is_Integer:`. I recorded c=±1/2 and unevaluated `_rf(1,n+1/2)` and `_rf(1,n-1/2)`. No common rising factorial emerged even though the arguments differ by one. The controls extracted −1 and 0 with remaining part n or n+π and cancelled.

**Meijer G.** In `simplify/hyperexpand.py:_meijergexpand` (2230, 2254–2277, 2369–2379), `f = _meijercollection.lookup_origin(func)` returned None. The inner `can_do` tests `if l + 1 < len(pbm[i]): return False`. The observed bucket was `{0:[0,0]}` with no matching upper parameters, so l=0. For the reciprocal expansion `cond = len(an) + len(ap) < len(bm) + len(bq)` failed with 2 versus 0. Both Slater conditions were False. Changing one parameter to 1/2 created two singleton buckets and the first expansion succeeded.

## Equations, products and polynomial operations

### W8 — Both real logarithm equations

In `solvers/solveset.py:_solve_logarithm` (2032–2035) the transformed equation replaces the original.

```python
new_lhs = logcombine(lhs, force=True)
new_f = new_lhs - rhs
return _solveset(new_f, symbol, domain)
```

I recorded `log(x*(x-1))-log(2)`. At −1 this is zero while the original residual is 2πi. The unrestricted real domain permits two negative arguments, whose phases disappear on multiplication. The shifted example also returned −1 and the positive-interval control returned only 2.

### W9 — Incompleteness and loss of a constraint

**solve_poly_system and solve.** Both calls reached `solvers/polysys.py:solve_generic._solve_reduced_system`. Line 323 obtains the last variable via `zeros = list(roots(f.ltrim(gen), strict=strict).keys())`. In the one-variable recursion (291–292) it uses

```python
zeros = list(roots(system[0], gens[-1], strict=strict).keys())
return [(zero,) for zero in zeros]
```

I recorded y=±√2 then `zeros=[]` for both quintics `x**5-x-1∓sqrt(2)`. I called roots directly on the minus-√2 quintic and, separately, on C3's bare quintic. In `polys/polyroots.py:roots._try_heuristics` (1139–1142) I observed n=5, `quintics=False` and an empty result in both runs. The branch `elif n == 5 and quintics:` was skipped. Neither call produced RootOf representations. The default documented allowance for incomplete radical solutions explains the two empty lists. Strict mode raised UnsolvableFactorError. The square-free eliminant has degree ten, with y uniquely determined.

**nonlinsolve.** In `solvers/solveset.py:_handle_poly` (3880–3885) the strict exception leads to `poly_eqs = list(basis)`. I saw both real and complex substitution passes obtain y and then receive ConditionSets for x. In `substitution._solve_using_known_values` (3610–3616) a ConditionSet over Reals or Complexes becomes `soln = S.EmptySet` with `not_solvable = True`. At 3664–3665, `if newresult: result = newresult` retained the previous y-only dictionaries because newresult was empty. The all-ConditionSet test at 3679 failed because the y equation succeeded. At 3705–3711, `res[unsolved_sym] = unsolved_sym` turned that missing information into a free x. This accounts for both the free symbol and the count of two. With y=1 the substitution produced five actual CRootOf values.

### C3 — Both quintic products

In `concrete/products.py:Product._eval_product` (320–335) the polynomial path starts at `elif term.is_polynomial(k):`. After counting roots it does

```python
    Q *= (n - r)**m
if M < poly.degree():
    arg = quo(poly, Q.as_poly(k))
    B = self.func(arg, (k, a, n)).doit()
```

The recursive term is a Poly, which lacks the Expr method `is_polynomial`. For the bare quintic my exception frames showed M=0, Q=1 and the unchanged polynomial. For the extra linear factor I got M=1, Q=n+1 and a degree-six Poly over ZZ(n). The upper limit n in Q explains why that division also leaves the degree unchanged. Both recursive calls failed at 320. The linear control had no unsolved part.

### C8 — Product order hashing

In `polys/orderings.py`, `build_product_order` creates selectors with `return _ItemGetter(gens2idx[g] for g in var)`. The class (284–294) defines `def __eq__(self, other):` without a hash. I measured `__hash__ = None` on the selector. `ProductOrder.__hash__` (137) uses `return hash((self.__class__, self.args))`. Direct `hash(order)` failed just like `polys/rings.py:PolyRing.__new__` (364), `obj._hash = hash(obj._hash_tuple)`. No basis computation had begun. Using a hashable callable delegating the ordering to the same object yielded the list `[x-y**2,y**3-z]`.

### C15 — Leading zero in the ring interface

In `polys/groebnertools.py:_buchberger` (196–205) the first reduction does `p = f[i]`, `r = p.rem(f[:i])` and only appends nonzero remainders to a separate list f1. Thus the original zero is still a divisor for x. My stack showed `f=[0,x]` at 202 and the check `if not all(G): raise ZeroDivisionError("polynomial division")` in `polys/rings.py:PolyElement.rem` (2322–2323). With zero last, no subsequent polynomial uses it as a divisor and the result was [x].

## The two performance timeouts

I let each computation finish separately, and sampled Python stacks every 10 ms of process CPU time in a second run. Both timeouts measure costs under the script's four-second budgets. Both longer runs returned correct values.

**Root evaluation, cancellation.** In `core/evalf.py:evalf_add` (596–622) the loop evaluates `terms = [evalf(arg, prec + 10, options) for arg in v.args]`. If the resulting accuracy is insufficient it uses `prec = prec + max(10 + 2**i, target_prec - acc)` until limited by the precision budget. Here the polynomial is `(x**5-x-1)**2-2` and index 8 gives the positive square root before subtraction. Relative accuracy cannot be established by comparing successively smaller residuals with zero.

I monitored the outer addition at eight digits and maxn=18. The nonzero sum needed one pass at 34 bits. The cancellation took passes at 34, 71 and 108 bits. In `polys/rootoftools.py:ComplexRootOf._eval_evalf` (1008), `return self.eval_rational(n=prec_to_dps(prec))._evalf(prec)` led to repeated `interval = interval.refine_size(dx, dy)` (1079). In `polys/rootisolation.py:ComplexInterval.refine_size` (2179–2180) each iteration does `expr = expr._inner_refine()`. Both bisections call `dup_isolate_real_roots_list` (1363, 1469), which runs `for f, k in dup_factor_list(p, K)[1]:` (667).

At 15 digits I got `-0.e-128 + 0.e-128*I` after about 68 seconds, versus about 1.5 seconds for the nonzero expression. In the sampled cancellation run 7,611 of 7,631 samples included refine_size, and 4,686 included factorization at `polys/factortools.py:1500`.

**Field conversion, degree 48.** Even for an original generator, `polys/domains/algebraicfield.py:AlgebraicField.from_sympy` (385–395) tries the ground domain, then `return self(to_number_field(a, self.ext).native_coeffs())`. The target primitive element was `2**(1/3)+sqrt(2)+exp(I*pi/5)+I` of degree 48. In `polys/numberfields/subfield.py:field_isomorphism_pslq` (84–85) the guard `if not a.root.is_real or not b.root.is_real:` raised NotImplementedError in my direct call. The target's real predicate was None. The fallback in `field_isomorphism` (231–240) goes to `field_isomorphism_factor` (141), which does `_, factors = factor_list(a.minpoly, extension=b)`.

The factorization of the quadratic over this extension took nearly all the time. In `polys/factortools.py:dup_ext_factor` (1365), `h, _, g = dup_inner_gcd(h, g, K)` accounted for 4,608 of 4,750 samples. Of those, 3,925 included monic normalization at `polys/euclidtools.py:dup_ff_prs_gcd` (1157), `h = dup_monic(h, K)`, involving costly extension-field inversion. The unprofiled conversion took about 41 seconds after field construction. The converted element squared to the field's 2.

## Related issues

I searched the local SymPy index by title, then searched issue bodies and comments for method names, exception text, expressions and cross-references. Examples of search terms include `preprocess_roots`, `_solve_logarithm`, `_vsolve(ueq`, `TupleArg`, `conds.sort`, `term.is_polynomial(k)`, `PrecisionExhausted`, `ask(Q.imaginary`, `build_product_order` and `31017`. I checked the shape of the inputs and the failing operation. The classifications below apply only to the indicated parts.

### Duplicates

* **#31254, W8.** I ran `solveset(2*log(x)-log(x**2),x,S.Reals)`. The same forced combination at 2032 produced 0 and thus Reals. The lost 2πi at −1 is the same spurious-root problem, here admitting a whole interval.
* **#27443, W11.** The member's multiplication example in the comments is exactly `ask(Q.imaginary(x*y),Q.real(x)&Q.imaginary(y))`. I got True and traced the parity-only Mul handler as above. This match concerns that example, separate from the original real predicate.
* **#29480, W11.** I ran the zero-factor imaginary query with `I*x`. The same handler toggled for I, accepted x as real under `Q.zero(x)` and returned True. The issue describes that answer as correct, but the predicate's own documentation excludes zero. Only this query overlaps.
* **#31282 P12, C3.** I ran `fps((1+x)**5*exp(x))`. Its product recursion passed a Poly with a quintic residual from line 335 to 320, producing the same AttributeError. P12 also gives the bare quintic in C3 explicitly.
* **#31288 P11, C3.** `Product((k+2)*(k**5-k+1),(k,1,n)).doit()` raised at the same recursive test. I observed Q=n+2 and a degree-six Poly. This duplicates the partial-root example, including the unchanged degree. I tested the master behavior only.
* **#26510, C11.** Its integrand and symbols coincide with C11. I got the same undecidable comparison in the strip sort, with the widths recorded above. This match is limited to the integration TypeError.
* **#29904, Riccati exception.** I ran `dsolve(f(x).diff(x)-x**2+f(x)**2,f(x))`. I saw `sols=[[]]` followed by the same unary minus on a list. This duplicates the empty-result handling error regardless of whether a particular solution exists.
* **#15743, root cancellation.** I reconstructed the expanded sum of `exp(r)*(r**5+11*r-2)` over the five CRootOf roots of the quintic. At eight digits and maxn=18 its outer addition retried at 34, 69 and 104 bits with 60 visits to the complex refinement line. The same exact-zero cancellation drives repeated high-precision root evaluations. I did not reproduce the historical hour-long wait.

### Shared causes with different scope or symptoms

* **#17587, W2 default.** `cse(exp(x).series(x,1,n=5))` returned a temporary for `x-1` and `O(1,(x,1))`. The same Order reconstruction destroys the dependent expression. That issue concerns direct CSE away from zero. W2 involves a repeated power at zero in ODE postprocessing and also has independent recurrence errors.
* **#31760, W5 nested powers.** I recorded an empty singularity set for the primitive `-sqrt(pi)*erf(1/x)/2` in the reported Gaussian integral over [−1,1] and for direct interval evaluation of `atan(1/x)`. The same denominator and log-only scan in `Expr._eval_interval` fails to see jumps inside a function and uses the endpoint difference. The other issue has isolated inner poles, while W5 has repeated branch crossings without poles. This link concerns the missing jump scan only.
* **#22893, W7.** For `(a*exp(-a*x)+b*exp(-b*x))*exp(b*x)` I observed the same `w**(a/b)` reaching `Pow._eval_nseries` with logw=−b times the positive dummy. The result was `exp(-a*dummy)`. The series became `b+a*exp(-a*dummy)/w` and the limit was ∞. It loses dependence on the same exponent comparison outside a logarithm, producing a different leading power.
* **#11179 and #23637, W9 coverage.** I ran `solve_poly_system` in default and strict modes on #11179's pair and on #23637's exact pair after clearing denominators. For #11179 the degree-35 eliminant had 35 distinct roots and `roots` gave none, so the result was empty. For #23637 the eliminant had ten distinct roots, `roots` found four distinct rational ones and only four pairs returned. Both strict runs raised UnsolvableFactorError from `_solve_reduced_system` at 323. These lose roots at the first elimination stage through the same reliance on radical roots. W9 loses them in recursive back-substitution at 291 over algebraic coefficients. Neither comparison establishes the separate free-x failure.
* **#13298, W10.** For the sixth power times LambertW(1) plus 1 I measured `evalf(2) = 3.3e+2 + 4.4e-12*I`. Both calls to `_eval_is_extended_positive_negative` gave False even though the sixth power is exactly 576. The same test rejects a real sign on spurious imaginary noise. The earlier report concerns inconsistent facts for a complex power, with no zero under a square root.
* **#23874, W10.** I reconstructed the expanded scalar e isolated in the comments from the integer coefficients and nested square roots. I got `1.0 - 6.7e+148*I` at two digits, about −1.162·10⁵¹ at 20 digits and False from `_eval_is_extended_negative()`. Factoring the shared radical before evaluation gave the correct sign. The same low-precision nonreal veto affects polynomial construction there. I did not observe the full intermittent Poly exception.
* **#6774, repeated-parameter Meijer G.** I applied hyperexpand separately to the two displayed G terms for the integral of the Bessel derivative. After order reduction the first was precisely the (0,0) case, the second had (−1,0) in one residue class. Both had no direct origin, no upper bucket to offset the repetition and two False Slater conditions. The other report involves a sum with shifted parameters and the current integral already simplifies partly.
* **#28486, root refinement.** I isolated the degree-12 root with index 11 in its timing example. At 12 digits I counted 100 executions of `refine_size`'s bisection line and 642 visits to the factorization loop at 667, versus 100 and 757 for index 8 here. It shares the cost of repeated factorization during complex refinement. The other report also covers trigonometric range finding and filtering roots lifted from Gaussian coefficients.

### Candidates excluded

* **#22525** had a floating index `r(2.0)` instead of `r(2)`. Its Float example ran without that leak here. W2 skips entire integer indices. **#31286 O1 and O2** concern acceptance of non-polynomial coefficients such as sin(x) and a homogeneity test on multi-argument functions, respectively. W3 reaches a valid cubic before the error.
* **#3386** has a constant-coefficient cubic, without the symbolic exponent strips involved in W3. **#16589** loses a zero root and **#31620** applies a predicate to temporary symbols. Neither reports the erroneous scaling. **#23253** discusses recognizing a Lambert W substitution, without reporting a cycle of reciprocal substitutions.
* **#25882** raised IndexError at hypergeometric.py:162 with a missing second singular point. C2 has both points. **#30150** raised at lra_theory.py:279 on the predicate whitelist for Q.ne, before coefficient separation.
* **#24879, #10802, #11465 and #18193** describe tuple handling on fixed-parameter examples or older missing methods. TupleArg now implements `as_leading_term`. I ran the antiderivative limit from #24879 and the reciprocal limit from #11465. Neither reached C5's two missing methods. I only inspected the other traces. **#2711** concerns pattern matching with find on a Meijer G.
* **#8033** concerns a printing IndexError. I could compute and list C8's basis through a hashable delegating order, then reproduce an indexing failure when formatting the basis. The hashing error precedes printing. **#7133** takes a nonpolynomial trigonometric product down a recursive product path, without the C3 polynomial quotient.
* **#31287 I11 and I12** concern a failure during solveset itself and a principal-value comprehension over unrestricted singularities. C1 instead waits in an already formed interval intersection. **#12677** converted the unrestricted periodic solution set to a list, before restricting the domain. **#15285** concerns a noniterable ConditionSet. **#16362** concerns yielding Boolean objects from finite intersections. **#14226** concerns simplifying an intersection with Reals where one point really is real.
* **#6725** is an order-dependent half-integer series error. I obtained the correct −1/84 fourth coefficient. **#23596** concerns an improper endpoint limit and gave ∞ here. **#31281** distinguishes its large-argument and direction cases from W6's zero expansion. **#4849** discusses indefinite inverse-trig primitives, without W5's endpoint substitutions.
* **#8241 and #9252** also involve parameter-dependent limits. The #8241 nested-log example exceeded a 12-second bound with the integer assumption, and I found no evidence of W7's specific power conversion. The #9252 probe explicitly declined to decide the sign of a logarithm. **#16648** contains a square root and no logarithm combination. Its −2 gives zero even using the complex square root.
* **#12594** concerns documentation of incomplete answers. **#12345** concerns biquadratics with a radical coefficient and **#5957** misses solutions of a low-degree system. Neither gives evidence of losing an unsolved high-degree factor. **#12385** proposes a point that fails the equations. **#28742** now raises NotImplementedError for Abs in the complex domain. **#26787** concerns the coefficient-domain sign rule, separate from Expr's numerical decision.
* **#31279 P14** reached the same raise at evalf.py:455, but I saw `re(exp(x))-7` with an unapplied substitution x=log(7). C12 has no substitutions. **#6939** gave 3 for the old ceiling example. **#19752** concerns gamma reflection at integers. **#22736** discusses field-isomorphism verification and candidate selection, whereas the time here went into the factorization before candidate testing.
* **#5555** establishes the intended W15 convention. **#27902, #16982, #18874 and #30692** were leads attached to passing groups W1, C4, C13 and C14. I did not infer a common cause from those references.

## Scope and limits

I examined failing comparisons on the specified master and made targeted version comparisons. I did not bisect the history. I did not investigate the former causes of every passing check, test every hint or seed, prove that no other algorithms can evaluate the coverage examples, or benchmark across machines and arithmetic backends. Times are local observations. I searched the supplied SymPy issue and comment snapshot. I did not check the live tracker, omitted pull requests, the mpmath tracker or external packages' histories. The searches were selective and may miss equivalent examples expressed differently. The positive matches above have executable evidence. The rejected candidates include both reruns and comparisons based on the archived descriptions.
