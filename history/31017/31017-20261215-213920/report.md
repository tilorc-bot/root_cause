# SymPy #31017 — multiple independent failures

The failures span SymPy's solvers, integration, series, assumptions and polynomial arithmetic. Some answers violate the original equation or take the wrong branch. Other checks measure incomplete evaluation, exceptions or elapsed time. In particular, the two three-second performance failures eventually give correct values.

I used master `3de2294ddc` with the Python arithmetic backend. The clean run had 62 failing comparisons out of 133. I repeated individual calls with Python line monitoring to record locals, captured exception stacks, and sampled the slow calls with a profiling timer. Paths below are relative to `sympy/` at that revision. Check prefixes refer to `repro.py`. The two regression comparisons used a separate checkout of 1.14.0.

## Differential equations

### W2 — missing initial coefficient equations

In `solvers/ode/ode.py`, `ode_2nd_power_series_ordinary` shifts the sums to a common index. At 2480–2497 the inner loop repeats the term at `val` for **every** index and accumulates all powers into one equation.

```python
for i in range(val, maxval):
    teq += term.subs(n, val)
```

The routine solves just once for the highest indexed unknown in that sum. At 2513–2520 it starts the main recurrence at `startiter` and uses `nrhs = check.subs(finaldict)`. There is no equation left for an intervening missing coefficient.

* For the polynomial example I recorded `maxval=3`, `teq=6*r(0) + 6*r(2)` and `startiter=3`. The dictionary had keys `r(2), r(5), r(6)`. The first main step produced `-r(0)/20 - 11*r(3)/20`. This accounts for the internal function and the failures at powers 3, 4 and 5. Equating coefficients independently gives `(j+1)(j+2)c[j+2] + (j**2+2)c[j] + c[j-3] = 0` with negative subscripts zero. The equations at 1 and 2 are missing. The check at power 2 passes.
* With the rational coefficients and explicit order four, the cleared equation produced `maxval=4` and `teq=497*r(0) + 16*r(1) + 64*r(2)`. The dictionary contained only `r(2)`. That explains both the erroneous quadratic coefficient and absent cubic term. In the original equation the constant term requires `2*c[2] + c[1]/2 + 17*c[0]/4 = 0`.
* The default rational case has **another failure**. Via `factorable` the polynomial presented to the series routine has a different common factor removed. I observed `maxval=3` and `teq=123*r(0) + 6*r(1) + 24*r(2)`. The loop `for _ in range(tcounter, terms - 3):` counts nonzero initial entries rather than the index already reached. It runs through `r(6)` at order six. At 2529, `collect(expand_mul(series), [C0, C1]) + Order(x**terms)` leaves powers of six nested in both constant multiples. There was still a polynomial at entry to `odesimp`.

The default result becomes `O(1)` in `constantsimp` (2112, `commons, rexpr = cse(expr)`). In `simplify/cse_main.py`, `tree_cse._rebuild` at 830–832 does `new_args = list(map(_rebuild, args))` and `new_expr = expr.func(*new_args)`. The repeated `x**6` is replaced **inside the Order** by a temporary independent of x. Rebuilding the Order makes it `O(1)`, which absorbs the sum before back-substitution. I saw `x1 = x**6` and `rexpr = [Eq(f(x), O(1))]` immediately after CSE. Independently, `cse(C*(x**6+1) + D*(x+x**6) + O(x**6))` rebuilt the Order with arguments `[x0, (x, 0)]` and returned `([(x0, x**6)], [O(1)])`.

### W3 — incorrect scaling of a sparse cubic

All four failing solver calls return the same arbitrary line. I recorded the equations in `solvers/ode/ode.py`, `odesimp`, before `eqsol = solve(eq, func, force=True, rational=False if floats else None)` at 1731. For the dependent-variable substitution this was `log(x) = C1 + log(y/x) - log(1+y**3/x**3)`. The reciprocal substitution gave `log(y) = C1 + log(x/y) - log(1+x**3/y**3)`. Both imply `y**3 - K*x*y + x**3 = 0` with `K=exp(C1)`. The invariant check independently differentiates `(x**3+y**3)/(x*y)` along the ODE and gives zero.

`solvers/solvers.py`, `_solve` at 1661, calls `soln = roots(poly, **solvers)`. I observed the cubic times `x**2` there for the first form. The loss occurs in `polys/polyroots.py`, `preprocess_roots`, 794–825. It compares the y exponent column with the **reversed** x column.

```python
if strip[0] < strip[-1]:
    strip = reversed(strip)
    reverse = True
```

On matching integer ratios it does `poly = poly.eval(gen, 1)` and `coeff *= gen**(-ratio)`. With `K=1` the columns are `(3,1,0)` and `(0,1,3)`. Reversal gives a perfect match, although the termwise sums are 3, 2, 3. I got `(x, Poly(y**3 - y + 1, y, domain='ZZ'))` directly. Substituting `y=x*u` actually leaves `u**3 - K*u/x + 1` after division by `x**3`. At `x=2,K=1` the real branch from `roots` was about −2.64944, whereas `roots_cubic` on the original polynomial gave −2.33075. Already at 1732 every branch was x times a function of the constant alone. `eq[i] = constantsimp(eqi, constants)` at 1763 absorbs those factors. The returned line requires `C1**4+C1=0`, so the constant cannot be arbitrary.

### C2 — nonreal parameters ordered during classification

In `solvers/ode/single.py`, `Factorable._matches` now uses `is_reduced = sum(ms) > 1 or den.has(f(x))`. There is one numerator factor and the denominator involves only x. My 1.14.0 trace entered a recursive solve through `factorable` on a rearranged equation and returned a series. Master went from the factorable test to `SecondHypergeometric._matches` on the original equation. Both versions can recognize the original coefficients as a 2F1 candidate when tested directly.

In `solvers/ode/hypergeometric.py`, `match_2nd_2F1_hypergeometric` at 201 evaluates `_c = min(list(roots(eqs[2], c)))`. I logged `Eq(-4, c_*(c_ - 2))` and roots `1 ± sqrt(3)*I`. The comparison raises in `core/relational.py` before another hint is tried. The exposure through default classification changed. The minimum operation was already present in 1.14.0.

### C7 — a reciprocal substitution cycles

`HomogeneousCoeffBest._get_general_solution` in `solvers/ode/single.py` at 1729 passes the independent-over-dependent solution to `odesimp`. I observed `log(y)=C1-log(x/y)-asinh(y/x)/a` at the solve step. In `solvers/solvers.py`, `_tsolve` at 2874–2884 takes the minimum symbol exponent inside logs and makes a change of variable.

```python
p = sym**spow
u = Dummy('bivariate-cov')
ueq = eq.subs(p, u)
if not ueq.has_free(sym):
    sol = _vsolve(ueq, u, **flags)
```

In four consecutive calls `spow` was −1. The log pair alternated between `log(y)+log(x/y)` and `log(1/u)+log(u*x)`, and the inverse hyperbolic term between `asinh(y/x)` and `asinh(1/(u*x))`. Two steps reproduce the input up to a fresh dummy. The full traceback repeats `_tsolve → _vsolve → _solve` until recursion depth is exhausted. With coefficient one I got `x*sinh(C1-log(x))`.

### Riccati rational solver and Riccati dsolve

In `solvers/ode/riccati.py`, `solve_riccati` at 820–834 computes `poles = roots(den, x)`. The block headed `if len(poles):` contains `d = construct_d(num, den, x, val_inf)` and the entire auxiliary polynomial search. For `x**2-5` the denominator is one, so the search at infinity is skipped as well. I ran those functions separately. `construct_d` gave `[[0,1,-3],[0,-1,2]]`, `compute_m_ybar` gave `(-3,x)` and `(2,-x)`, and `solve_aux_eq` for the latter gave the monic polynomial `x**2-1/2`. Its logarithmic derivative added to `-x` gives the witness whose ODE residual cancels to zero.

The exception has a second cause. `get_gen_sol_from_part_sol` at 759–760 returns `[]` on empty input. With `gensol=True`, line 896 does `sols = [get_gen_sol_from_part_sol(part_sols, a, x)]`. I traced `part_sols=[]` and `sols=[[]]`. Line 901 sends the inner list to `riccati_inverse_normal` at 247, `return -y/b2 + bp`. Negating the list raises even in cases where the absence of a rational solution is legitimate.

## Definite integration and transforms

### W5 — endpoint values, jumps and a logarithm rewrite

I recorded the actual primitives and endpoint values at `core/expr.py`, `Expr._eval_interval`, 1009–1066. `_eval_endpoint` starts with `C = self.subs(x, c)`. Only a result containing an exceptional value such as infinity, NaN or an accumulation bound triggers the directional limit. The interval logic starts with

```python
value = B - A
if a.is_comparable and b.is_comparable:
```

For comparable endpoints it searches `solveset(self.cancel().as_numer_denom()[1], x, domain=domain)` and `solveset(logterm.args[0], x, domain=domain)` for each explicit logarithm. Thus even when the jump adjustment at 1060 runs, it only sees points in those sets.

* **Log lower segment.** The primitive was `-(log(z)+1)/z`. Direct substitution at −1 gave `1+I*pi`, while continuation from the lower half-plane gives `1-I*pi`. The finite value bypasses the limit. The upper path agrees with substitution.
* **Cosecant vertical segment.** The primitive was `(log(cos(z)-1)-log(cos(z)+1))/2`. As the path crosses 1 upwards, `cos(z)-1` crosses the negative real axis from above. The first log contributes a jump of `-2*pi*I` before division by two. The complex bounds skip the interior scan. Straight-segment quadrature gave `1.89879495374555*I` versus `-1.24279769984425*I`. Quadrature also confirmed the lower log path.
* **acoth integral.** The primitive was `(z-1)*acoth(z)+log(z+1)`. I obtained `acoth(0) = I*pi/2` from `functions/elementary/hyperbolic.py`, `acoth.eval` at 1826, `return pi*I / 2`. The right limit was `-I*pi/2`. The recorded lower primitive value was therefore `-I*pi/2` instead of `I*pi/2`. The upper value was `log(2)` and the candidate set empty.
* **Nested powers.** `integrals/manualintegrate.py`, `nested_pow_rule._get_base_exp` at 1598–1603, uses `return base_, sub_exp * e`. `integral_steps` reported a `NestedPowRule` with base z and exponent −1/2. Its `eval` at 259–262 uses `m = self.base * self.integrand` and `m / (self.exp + 1)`. I saw the resulting local primitive `2*z*(z**(I/2))**I`, endpoint values 0 and 2 and `singularities=EmptySet`. The inner power crosses the outer power's cut at `z=exp(-2*(2*k+1)*pi)`. Neither the denominator nor an explicit log marks those jumps.
* **Squared log.** Here the error precedes endpoint evaluation. `integrals/risch.py`, `DifferentialExtension._rewrite_logs` at 413–432, selects noninteger exponents and does `new = i.args[0].exp*lbase` then `self.newf = self.newf.xreplace({i: new})`. I recorded `log(z**I) → I*log(z)`, a transformed integrand `-t0**2` and a back-substitution for `I*log(z)`. That product no longer occurs in the primitive `-z*log(z)**2+2*z*log(z)-2*z` returned by Risch. The interval scan found only zero. The principal argument wraps below `exp(-pi)`.

For the last two I integrated in `t=-log(z)`, splitting at successive odd multiples of `2*pi` and `pi` respectively. With weight `exp(-t)` the integrands use the wrapped angles `t/2` and `t`. The results 1.913733261666 and −1.455941890036 agree with the geometric sums in the script. The squared log check confined to `[exp(-1),1]` passes.

### C1 — the singularity iterator never produces a candidate

This period integral reaches the same interval routine with a **different** problem. I recorded the expected endpoint difference before line 1053, `for s in singularities:`. The denominator was `9*cos(T)*tan(T/2)**2 + 27*cos(T) + 18*tan(T/2)**2 + 54` on both 1.14.0 and master. On 1.14.0 the scan received `EmptySet`. On master I ran `solveset` on just that denominator. Over `S.Reals` it gave the empty set, but over `Interval(0,2*pi)` it gave four unevaluated intersections. The two factors `cos(T)+2` and `tan(T/2)**2+3` separately gave empty sets.

`solvers/solveset.py`, `_solve_trig1` at 936 and 955, generates inverse images and returns `ConditionSet(symbol, cond, Intersection(result, domain))`. The four integer progressions have nonreal offsets with imaginary parts `-log(2 ± sqrt(3))`. In `sets/handlers/intersection.py`, the `(ImageSet, Interval)` handler at 380 only narrows the linear index range `if all(v.is_comparable for v in [a, b, c, d]):`. For one progression I measured coefficients `[4*pi, pi-I*log(2-sqrt(3))]` with comparability `[True,False]`. Intersecting just that image with the interval stayed unevaluated. `sets/sets.py`, `Intersection.__iter__` at 1639–1642, executes `for x in s:` then `if x in other: yield x`. It enumerates an infinite image with no real member. In a 44-second sample run, 842 samples were at the interval loop through `roundrobin`, with stacks inside intersection iteration and membership. The integrator cannot reach the next loop body or exhaust that image.

### W14 — closed form restricted by a sufficient condition

In `integrals/meijerint.py`, `_meijerint_definite_4` at 2064 collects `cond = And(cond, _check_antecedents(f1_, f2_, x))`. At 2071 it unpolarifies this condition. In `_check_antecedents` I recorded `sigma=polar_lift(b)**2/4`, `bstar=0`, `omega=a**2*exp_polar(0)/4` and `cstar=1`. The phase test at 1037 is `c11 = Eq(Abs(unbranched_argument(sigma)), bstar*pi)`. The only surviving alternative at `r = Or(*conds)` (1221) was `Eq(2*Abs(arg(b)),0)`, also the value of `c11`. At 1222–1223 `if _eval_cond(r) != False: return r` accepts the symbolic condition. It simplifies to `Eq(Abs(arg(b)),0)`.

At frequency 1 the result evaluates. At −1 and 0 the fallback is an Integral. This is incomplete evaluation. The frequency sign is irrelevant to cosine and the exponential bounds the integral for all real frequencies.

### C9 — numerical evaluation of a G function at complex infinity

In `functions/special/hyper.py`, `meijerg._eval_evalf`, 713–714,

```python
znum = self.argument._eval_evalf(prec)
if znum.has(exp_polar):
```

I recorded `argument=zoo` and `znum=None`. Direct `evalf` reaches that line, and `is_finite` reaches it through the assumptions engine's numerical sign probe. The finite argument 1 works. In the divergent integral, `Integral.doit` at `integrals/integrals.py` 954 evaluates the primitive at the limits. The lower substitution rebuilds a product at zero. `Mul.flatten` asks about zero factors, and I captured a different G function, again with argument `zoo` and the same `None`. The exception interrupts endpoint processing before it can identify the positive logarithmic divergence.

### C11 — sorting symbolic convergence strips

The cached relational control now preserves the original exception. For the reported integral, `_rewrite_single` in `integrals/meijerint.py` at 1573–1574 makes this call.

```python
F, strip, _ = mellin_transform(f, x, s, integrator=my_integrator,
                               simplify=False, needeval=True)
```

I traced the shifted exponential term `(x-a/b)**(m+1)*exp(b*x)/2` to `integrals/transforms.py`, `_mellin_transform` at 323.

```python
conds.sort(key=lambda x: (x[0] - x[1], count_ops(x[2])))
```

The three strips had bounds `(0,oo)`, `(0,-re(m))` and `(0,oo)`. The first sort keys therefore include `-oo` and `re(m)`. Python requests the truth value of an undecided relation. This is the TypeError in the derivative check, before differentiation. The old cache-wrapper AttributeError is gone.

### C12 — an unresolved exact integer in the floor calculation

Both tracebacks end in `core/evalf.py`, `get_integer_part.calc_part` at 449–455. It forms `re_im = Add(re_im, -nint, evaluate=False)` and tests the precision of the residual. On insufficient precision it executes

```python
if not re_im.equals(0):
    raise PrecisionExhausted
```

For both inputs I recorded `nint=2`, `is_int=False`, `x_acc=-1` and `re(1/2 - 3*exp_polar(I*pi)/2) - 2`. I tested `.equals(0)` separately and got `None`. The projected value is exactly zero, and the ordinary exponential control succeeds. For the radical integral the path was Meijer integration, `hyperexpand`, power substitution, `Pow._eval_power` and an assumptions query on a floor in the branch factor. The floor is evaluated internally, without an explicit numerical request from the caller.

### Mellin transform of atan

In `integrals/transforms.py`, `_mellin_transform` at 269–275, `F = integrator(x**(s - 1) * f, x)` returned the unevaluated integral itself. `if not F.is_Piecewise:` then raises `IntegralTransformError`. The public transform falls back to an unevaluated transform. With `needeval=True` I observed the exception.

I traced the integration limitation to the G-function paths in `integrals/meijerint.py`. The single-function attempt at 2028 uses `gs = _rewrite1(f, x, recursive=False)`. The two-function attempt at 1633–1634 exits on `if any(_rewrite_single(expr, x, False) is None for expr in _mul_args(g)):`. I called the nonrecursive rewrite on `atan(x)` and both paths on the weighted integrand. All three returned `None`. There is no successful direct rewrite here. In contrast, transforming `x/(1+x**2)` returned `pi/(2*cos(pi*s/2))` on `(-1,1)`. Integration by parts gives the additional factor `-1/s` with vanishing boundary terms only on `(-1,0)`.

## Series, limits and simplification

### W6 — the upper lip of the Ei cut

In `functions/special/error_functions.py`, `expint._eval_nseries` at 1446–1451 uses `f = self._eval_rewrite_as_Si(*self.args)` for order one and `f = self._eval_rewrite_as_Ei(*self.args)` for higher positive integers. For order two I got `exp(-x) - x*(-Ei(x*exp_polar(I*pi)) + I*pi)`. At zero `Ei._eval_nseries` at 1264 itself rewrites to Si. `Ei._eval_rewrite_as_Si` at 1233–1236 contains

```python
if z.is_negative:
    return Shi(z) + Chi(z) - I*pi
```

I logged the positive series dummy times `exp_polar(I*pi)`. Its negative predicate was true and the sum **before subtraction** was `I*pi + Chi(_x) - Shi(_x)`. Removing that imaginary part yields the real-axis value for an argument carrying an upper-lip phase. The standalone Si rewrite lost exactly `I*pi` at positive argument magnitude 1. The order-two coefficient picks up `-I*pi*x`, the order-three coefficient `I*pi*x**2/2`. The first explains the imaginary part −0.314159… in the truncated numerical check. Order one and direct numerical evaluation pass.

### W7 — a dependent exponential treated as a coefficient

`series/gruntz.py`, `mrv_leadterm` at 518–535, changes variables with `f, logw = rewrite(exps, Omega, x, w)`. When the leading power cannot be selected it falls back to

```python
_series = f._eval_nseries(w, n=n0+incr, logx=logw, cdir=0)
```

It then takes `series.leadterm(w, logx=logw)`. In the recursive limit of `log(exp(a*n)+exp(b*n))/n` I saw `logw=-b*n` and `f=log((w+w**(a/b))/(w*w**(a/b)))/n`. The orders of `w` and `w**(a/b)` cannot be compared generally. In `core/power.py`, `Pow._eval_nseries` at 1550–1555, `res = exp(e*log(b))._eval_nseries(x, n=n, logx=logx, cdir=cdir)` turned `w**(-a/b)` into `exp(a*n)`. The fallback series became `b + w*exp(a*n)/n`. I recorded `O(1)` versus `O(w)` in `core/add.py`, `Add._eval_as_leading_term`, 1090–1096, where `order = Order(term, x)` sees n as independent of w. The selected leading term was `(b,0)`.

In fact `w*exp(a*n)=exp((a-b)*n)` can grow. At `a=3,b=2` the symbolic result gives 2 but taking the numerical powers first gives 3. The opposite ordering and equality controls agree with b.

### C5 — tuple parameters reach scalar operations

The arguments of `hyper([x],[2],1)` are `((x,), (2,), 1)`. I obtained `(x,)` again from the first parameter tuple's `as_leading_term(x)`. This is the componentwise return at `functions/special/hyper.py` 39–40, `return TupleArg(*[f.as_leading_term(*x, logx=logx, cdir=cdir) for f in self.args])`.

* `hyper._eval_as_leading_term` at 260–268 checks the third argument for a zero limit. Here it is 1, so the call goes to `Function._eval_as_leading_term` in `core/function.py` at 849, `if any(x in a.free_symbols and o.contains(a) for a in args):`. The tuple depends on x. `Order.__new__` in `series/order.py` at 270 calls `expr.as_independent(*args, as_Add=False)` on it and raises.
* `Limit.doit` first tests meromorphicity. In `core/function.py`, `Function._eval_is_meromorphic` at 673–677, the trailing arguments have no x, so `arg = self.args[0]` is followed by `if not arg._eval_is_meromorphic(x, a):`. The parameter tuple lacks that method too. These were separate tracebacks. Setting x to zero before expansion gave 1.

### gammasimp shift half

`simplify/gammasimp.py`, `_rf.eval` at 481–488, takes `c, _b = b.as_coeff_Add()` and splits a shift only under `if c.is_Integer:`. I traced the two calls with `a=1` and `b=n-1/2,n+1/2`. Their constants are −1/2 and 1/2. Neither separates, despite their difference being one. No later cancellation occurred. For a shift of pi the two constants were −1 and 0, leaving a common symbolic part and giving `n+pi`.

### hyperexpand repeated parameters

In `simplify/hyperexpand.py`, `_meijergexpand.do_slater` at 2268–2271 uses `if not can_do(pbm, pap): return S.Zero, False`. The local `can_do` test at 2261 rejects a congruence class `if l + 1 < len(pbm[i]):`, where l counts compensating upper parameters. I logged `pbm={0:[0,0]}` and `pap={}`. This double pole fails the test. The inverted expansion fails its degree condition at 2273–2277. The fallback at 2446 therefore leaves the G function. With parameters 0 and 1/2 I saw two singleton buckets and obtained the elementary hyperbolic expression. The missing repeated-parameter evaluation is the Bessel K case.

## Equations and assumptions

### W8 — solving a changed logarithmic equation

In `solvers/solveset.py`, `_solve_logarithm` at 2032–2035 does

```python
new_lhs = logcombine(lhs, force=True)
new_f = new_lhs - rhs
return _solveset(new_f, symbol, domain)
```

I recorded `new_f=log(_R*(_R-1))-log(2)`. This has both roots. The finite result filter in `_solveset` at 1422–1424 uses `or domain_check(fx, symbol, s)`. Both original logs are finite at −1. Their principal arguments add to `2*pi` whereas the combined log has argument zero. Substituting into the original equation returned `2*pi*I`. The product-log control genuinely has both roots.

### W9 — lost roots and lost constraints

The two completeness checks for `solve_poly_system` and `solve` take the same polynomial route. For the latter, `_solve_system` in `solvers/solvers.py` at 1926 executes `result = solve_poly_system(polys, *symbols)`. In `solvers/polysys.py`, `solve_generic._solve_reduced_system` at 323, `zeros = list(roots(f.ltrim(gen), strict=strict).keys())` gives the two choices for y. At 291–292 it uses

```python
zeros = list(roots(system[0], gens[-1], strict=strict).keys())
return [(zero,) for zero in zeros]
```

In both calls I saw the remaining equations `x**5-x-1 ± sqrt(2)`. Neither yields roots by this method. Non-strict solving gives zero tuples. With `strict=True` I obtained `UnsolvableFactorError`. This is the documented incompleteness of the radical solver. Elimination gives the square-free degree-ten polynomial `(x**5-x-1)**2-2` with y uniquely determined.

The **two nonlinsolve checks** expose a separate error. In `solvers/solveset.py`, `_handle_poly` at 3880–3885 catches the strict error and passes `poly_eqs = list(basis)` for substitution. I saw each unsolved quintic come back as a ConditionSet with its equation intact, over both Reals and Complexes. `substitution._solve_using_known_values` at 3610–3616 sets `soln = S.EmptySet` and `not_solvable = True` on these full base sets. The partial bindings for y survive. At 3679 `if total_conditionset == total_solveset_call and total_solveset_call != -1:` failed with counters 3 and 5. Finally at 3710 `res[unsolved_sym] = unsolved_sym` inserted `x:x` into each dictionary. This turns an unresolved constraint into an unrestricted coordinate. With `y-1` I got five actual CRootOf tuples.

### W10 — numerical sign inference after cancellation

The two radicands are zero by squaring `sqrt(2)+sqrt(3)` and expanding `(sqrt(2)-2)**2` respectively. I cleared caches and varied the SymPy random seed. `core/assumptions.py`, `_ask` at 596, uses `shuffle(new_facts_to_check)`. Different orders can establish different facts first.

In `core/evalf.py`, `evalf_pow` at 867–884 unpacks `xre, xim, re_acc, im_acc = result`. For a negative real approximation it returns `None, mpf_sqrt(mpf_neg(xre), prec), None, prec`. For the first radicand I captured a negative residual of magnitude `2**-68` with real accuracy **zero bits**. The square root was assigned **24 bits**. The sign of the residual varies with precision. The square root alone evaluated to a tiny imaginary value at two digits and a tiny real value at 30.

`core/expr.py`, `Expr._eval_is_extended_positive_negative` at 961–972, uses `f = self.evalf(2)` followed by

```python
if r._prec != 1 and i._prec != 1:
    return bool(not i and ((r > 0) if positive else (r < 0)))
```

* **q positive, q negative, principal square root.** In one run the negative test saw `-2.0 + 5.8e-11*I` and returned false. With reality and nonzero facts this yielded a positive q. `Mul._eval_power` in `core/mul.py` at 782 calls `p._eval_expand_power_base()`. In `core/power.py` at 931 and 996–1008, `return fuzzy_bool(x.is_extended_nonnegative)` classifies factors which can be taken out separately. I observed `(-2)**(1/6)*sqrt(q)`, on the opposite branch from the original product. In an isolated run I supplied the exact sign for the outer sum in that numerical predicate. Seeds 0, 1 and 4 then gave the correct root, about `0.793701-1.374730*I`.
* **p negative and the three log checks.** The analogous values were `2.8 + 1.0e-12*I` and its negative. I observed a run with both p and −p classified negative. In `functions/elementary/exponential.py`, `log.eval` at 792–793, `if arg.is_negative: return pi * I + cls(-arg)` alternated between the two expressions until RecursionError. In another seed I captured the argument −p at line 800, `return S.ComplexInfinity`, under `if arg.is_zero:`. This explains the alternative `zoo` result. The checks need not all expose the same outcome across processes.

### W11 — parity of imaginary factors ignores zero

The Mul handler for `ImaginaryPredicate` in `assumptions/handlers/sets.py` at 590–598 toggles `result = result ^ True` for each imaginary factor. Otherwise it tests `elif not _ask_recursive(Q.real(arg), assumptions): break`. A real zero passes that test. There is no zero test before `return result`. I obtained True with the real factor unspecified, zero, or nonzero. In the zero case `Q.zero(x*y)` was also true, although `ask(Q.imaginary(0))` was false. Only the nonzero case justifies True.

### C10 — a constant becomes an LRA variable

`logic/algorithms/lra_theory.py`, `LRASolver.from_encoded_cnf` at 302–312, first performs `vars, const = _sep_const_terms(expr)` and then `vars, var_coeff = _sep_const_coeff(vars)`. The loop over `terms = Add.make_args(vars)` asserts `assert len(term.free_symbols) > 0`. I logged `-pi*(x+1)`, `const=0`, `var_coeff=-pi` and `terms=(1,x)`. Removing the outside coefficient exposes an addition **after** constant separation. The assertion fails on 1. The square-root multiplier followed the same path. With 2, the expression arrived as `-2*x-2` and the variable list contained only x.

## Polynomial and product failures

### C3 — a polynomial object becomes the product term

`concrete/products.py`, `Product._eval_product` at 320–335, enters the polynomial branch with `elif term.is_polynomial(k):` and counts the roots it can express. For each such root it does `Q *= (n - r)**m`, where n is the upper bound. It then executes

```python
if M < poly.degree():
    arg = quo(poly, Q.as_poly(k))
    B = self.func(arg, (k, a, n)).doit()
```

The quintic has no returned roots. Dividing by one leaves the same polynomial as a Poly. In the mixed example I recorded `Q=n` and a degree-six Poly over `ZZ(n)`, because n is constant in k. Both tracebacks re-enter line 320 with a Poly which has no `is_polynomial` method. Thus the immediate type failure occurs before the lack of degree reduction could cause further recursion. The linear control never enters this fallback.

### C8 — the projection in a product ordering is unhashable

`polys/orderings.py`, `build_product_order` at 327, constructs projections with `return _ItemGetter(gens2idx[g] for g in var)`. `_ItemGetter` at 284–296 implements equality by `return self.seq == other.seq` and has no hash. I inspected the two order arguments and found both projection objects had class `__hash__ = None`. `ProductOrder.__hash__` at 137 does `return hash((self.__class__, self.args))`. This raises while `PolyRing.__new__` in `polys/rings.py` at 364 executes `obj._hash = hash(obj._hash_tuple)`, before any basis calculation. Lex order on the same generators gave `[x-y**2,y**3-z]`.

### C15 — zero in the divisor prefix

`polys/groebnertools.py`, `_buchberger` at 200–205, evaluates `r = p.rem(f[:i])` before `if r: f1.append(r.monic())`. The filtered output is accumulated separately. A preceding zero remains in f for this whole pass. `PolyElement.rem` at `polys/rings.py` 2322–2323 executes `if not all(G): raise ZeroDivisionError("polynomial division")`. I saw that exact stack for one and two leading zeros. A trailing zero left `[x]`. The higher-level `GroebnerBasis.__new__` in `polys/polytools.py` at 8073 filters with `for poly in polys if poly`, and `groebner([0,x],x,y)` succeeded.

## Performance checks

I sampled Python stacks at 30 ms of CPU time and logged the requested precision for root refinement. These two checks have a three-second budget in the reproduction. The sample counts below come from separate, longer runs. Times depend on the machine and backend.

* **CRootOf exact cancellation.** `core/evalf.py`, `evalf_add` at 600 and 612–622, computes `terms = [evalf(arg, prec + 10, options) for arg in v.args]` and, when the relative accuracy is insufficient, retries with `prec = prec + max(10 + 2**i, target_prec - acc)` until the precision limit. For this root `c**5-c-1` is the positive square root of two. The addition cannot obtain the requested relative accuracy from cancellation at exact zero. The conjugate expression returned `2.82842712474619` with requests at 21 digits. The cancelling one reached requests at 21, 39, 56, 74 and 92 digits before I stopped the sample. In `polys/rootoftools.py`, `ComplexRootOf._eval_evalf` at 1008 uses `self.eval_rational(n=prec_to_dps(prec))`. At 1079 `interval = interval.refine_size(dx, dy)` was on all 497 samples in that run, with repeated bisection and real-root isolation. An unrestricted run took about 99 seconds and gave components of order `0.e-128`.
* **Degree 48 field conversion.** I checked that the primitive element has degree 48. In `polys/domains/algebraicfield.py`, `AlgebraicField.from_sympy` at 395, `return self(to_number_field(a, self.ext).native_coeffs())` searches for an embedding even for this original generator. In `polys/numberfields/subfield.py`, `field_isomorphism_pslq` at 84–85 rejects `if not a.root.is_real or not b.root.is_real:`. The primitive element is complex. `field_isomorphism` falls through to `return field_isomorphism_factor(a, b)` at 240. Its `_, factors = factor_list(a.minpoly, extension=b)` at 141 was present in all 597 samples. Of these, 577 included `h, _, g = dup_inner_gcd(h, g, K)` in `polys/factortools.py`, `dup_ext_factor` at 1365, and 574 included polynomial inversion. The expensive step was arithmetic over the extension during factorization of a quadratic. Building the field took about 0.2 seconds in the longer run. Conversion took about 41 seconds and the resulting element squared to the field element 2.

## Related issues

I searched the offline SymPy issue index by titles involving the operations, exceptions and mathematical forms, then searched bodies and comments for function names, traceback lines, exception text, expressions and references to #31017. I read the linked reports and their relevant comments. The commonality below is local to the stated examples. I found no duplicate of the entire collection.

### Matches

| Issue and part | Evidence for the shared cause |
| --- | --- |
| #6774, the two G terms | I passed the displayed terms with upper list `[1]` and lower lists `[1,0,0]` and `[2,-1,0]` separately to `hyperexpand`. Both stayed unevaluated. After order reduction the `do_slater` buckets were `{0:[0,0]}` and `{0:[-1,0]}` with no compensating upper entries. Both fail the same multiplicity test as the repeated-parameter check. |
| #8033, March 2019 member comment | I ran the corrected three polynomials with lex on t and grevlex on x,y,z. The construction failed at `ProductOrder.__hash__` on `_ItemGetter`, exactly as in C8. I exclude the original pretty-printing IndexError. |
| #11179, empty polynomial solution list | I ran `solve_poly_system([3*x**3*y+5*x*y**6+2,x**5+y**5-1],x,y)`. The elimination polynomial at `solve_generic` line 323 has degree 35. I got `[]` by default and `UnsolvableFactorError` with strict solving. This is the W9 non-strict `roots` limitation at an earlier elimination step. |
| #12114, historical Buchberger exception | The original traceback shows `p.rem(f[:i])` and the zero divisor check, and the member discussion identifies zeros in the prefix. I ran the seven-variable solve on master and it returned a list. I also compared high-level `groebner([0,x],x,y)` with the ring-level call. Only the latter still exposes the same prefix failure as C15, since the public constructor filters zero inputs. |
| #13298, sign of the LambertW expression | I ran `((cbrt(3)+3**(S(5)/6)*I)**6*LambertW(1)+1).is_positive`. The sixth power is 576. I saw False and logged `3.3e+2 + 4.4e-12*I` at the two-digit sign test. As in W10, the imaginary residue vetoes the correct sign. I did not require the later inconsistent-facts exception. |
| #15743, December 2021 comment | I evaluated the difference between root 2 of `x**4+x**3+x**2+x+1` and `-1-sum(exp(2*j*I*pi/5) for j in (1,2,3))` with caches cleared, then compared the unit-shifted expression. The difference drove `eval_rational` through 19, 37, 56, 73, 91, 109 and 128 digits in about 9.7 seconds. With one added, it used 19 digits and about 0.3 seconds. This is the cancelling CRootOf refinement path. |
| #17587, CSE on a series at 1 | I ran `cse(exp(x).series(x,1,n=5))`. The same `tree_cse` rebuild as W2 replaced `x-1` by `x0` inside the Order. I recorded `[x0**5,(x,1)]` as its new arguments and `O(1,(x,1))` as the entire reduced expression. |
| #19183, polynomial Riccati example | I ran `dsolve(f.diff(x)+f**2-x*f-1,f)`. Here `f=x` is already a particular solution. The trace showed no finite poles, valuation −2, no particular solutions returned, then `sols=[[]]` and the same unary minus exception in `riccati_inverse_normal`. |
| #22893, unexpanded positive-rate expression | For `(a*exp(-a*x)+b*exp(-b*x))*exp(b*x)` I got infinity. The W7 fallback rewrote `w**(a/b)` to `exp(-a*x)` with `logw=-b*x`. I recorded the fallback sum `b+a*exp(-a*x)/w` and leading exponent −1. This again compares w powers after hiding one rate in a coefficient. |
| #23637, rationalized opening system | I transcribed the two decimal equations with exact coefficients 1/10000, 13/10 and 299/100. The degree-18 elimination step returned just enough roots for `(-11,8),(-3,2),(-2,-1),(5,-4)`. Strict solving raised `UnsolvableFactorError` at that step. As in W9 the non-strict polynomial solver retains only the roots it obtains. I exclude the separate floating-point and nonlinsolve claims. |
| #23874, reduced number in the comments | I reconstructed the reduced radical sum from its integer coefficients. At two digits I got `1.0 - 6.7e+148*I` and `_eval_is_extended_negative()` returned False. At 12 digits it gave `-1.16197776984e+51`. The same numerical sign test as W10 trusts the spurious imaginary part. I did not reproduce the entire polynomial conversion stack. |
| #26510, opening integral | I ran the same symbolic cosh integral independently and got the same `-oo < re(m)` TypeError at `_mellin_transform` line 323. This is C11's underlying strip sort. |
| #27443, member comment | I ran `ask(Q.imaginary(x*y),Q.real(x) & Q.imaginary(y))` and got True. I also invoked the registered Mul handler directly with real, zero and nonzero hypotheses. It returned True for each. This is W11. The opening question there concerns a separate real predicate. |
| #29904, Riccati subsection | I ran `dsolve(f.diff(x)-x**2+f**2,f)`. The empty particular-solution list became `[[]]` at line 896 and failed at line 247. This establishes the shared empty-list exception independently of whether a rational particular solution exists. |
| #31254, logarithm equations | For real x, `2*log(x)-log(x**2)` reached `_solve_logarithm` with `new_f=0` and returned Reals. I also got both signs of `sqrt(10)` for the comment's `log(x-3)+log(x+3)`. As in W8 the forced combination loses a full turn of phase. |
| #31275, V23 | I ran the stated `_ask_recursive(Q.imaginary(x*y),Q.imaginary(x) & Q.real(y))`, obtaining True. Interchanging the factors preserves W11's parity test and its missing zero check. The link concerns the behavior asserted by that test. |
| #31282, P12 | I ran `fps((1+x)**5*exp(x))` and the direct quintic product. In the series path I recorded a degree-five Poly at line 335 of `_eval_product`. Both raised on `term.is_polynomial(k)` at line 320, like C3. |
| #31288, P11 | For `product((k+2)*(k**5-k+1),(k,1,n))` I observed `Q=n+2` and a degree-six Poly over `ZZ(n)` at line 335, then the identical AttributeError. This link covers the unmodified behavior only. |
| #31760, opening integral | I traced `integrate(exp(-1/x**2)/x**2,(x,-1,1))`. `_eval_interval` received `-sqrt(pi)*erf(1/x)/2` and found `EmptySet`. The jump at zero is inside a function argument and absent from the outer denominator and explicit log tests, just as the nested-power jumps are in W5. The common fault is the limited interior jump scan. |

### Candidates excluded

* **#22525 and #31286 O1.** I reran the floating-coefficient example of #22525. `teq` was zero, the dictionary included indices 2, 3 and 4, and the returned series had no stray coefficient function. That report involved floating indices. O1 concerns nonpolynomial coefficients admitted to a polynomial method. The W2 inputs have polynomial coefficients after clearing denominators.
* **#25882.** Running its `(x-1)*f''-f'` classification reached `sing_point[1]` at line 162 and raised IndexError. C2 reaches the comparison of two nonreal roots later in the matcher.
* **#8241 and #9252.** The #8241 limit with positive integer n exceeded my 20-second process budget. With n assumed positive alone I saw the leading exponent `1/a-1` retained and the limit left unevaluated. The positive-base #9252 limit raised a sign-dependent NotImplementedError. Neither trace established W7's conversion of one competing power into a coefficient.
* **#16648, #31283 S7 and #30114.** I got `{-2,0,2}` for `(x**2-4)*sqrt(x)`. The value at −2 is zero even using the complex square root. There is no log combination. S7 tests `logcombine` on arguments known negative, while W8 passes arguments of unknown sign and accepts the transformed equation as equivalent. #30114 concerns the inverse range of atan.
* **#12385, #12345 and #12594.** The proposed missing point (0,1) in #12385 violates `y=x`. #12345 is about radical coefficients in a biquadratic system. I found no evidence of the W9 quintic fallback or a discarded ConditionSet there. #12594 is a documentation and warning request citing #11179, which I tested directly.
* **#18193 and #24879.** Their constant parameter tuples lacked leading-term methods in the historical traces. The #24879 integral now returned an expression containing hypergeometric functions in my run. C5 gets through the componentwise leading-term call, then fails because a variable-dependent tuple reaches Order or a meromorphicity test.
* **#6725 and #31281 Z3/Z8.** The half-integer #6725 series now gave `-x**4/84`. I saw the unwanted imaginary term in Z3 at infinity without entry into `Ei._eval_rewrite_as_Si`. In Z8, `Ei(x**2-x)` retains an extra `I*pi` because the ordinary argument's global sign is unknown. W6 takes the subtraction branch on an explicitly polar argument whose negative predicate is true. These are different triggers.
* **#30150 and #31291 L2.** The `Q.ne` satisfiability example hit `assert prop.function in ALLOWED_PRED` at 279. L2 concerns the treatment of nonlinear terms as independent variables. Neither fails on the constant exposed at 312 in C10.
* **#12677, #15285, #30677, #30869 and #31287 I11/I12.** The historical #12677 scan enumerated an unrestricted periodic set. Its integral now gave 1/6 and the bounded denominator set was empty. #15285 involved a noniterable ConditionSet. The stack for the log-cosine integral in #30677 is inside manual integration. Its follow-up #30869 reports a hang on the same integral without a trace tying it to interval evaluation. I11 fails while solving for log zeros. I12 enumerates unrestricted poles in `principal_value`. C1 already has a primitive and interval restrictions, and iterates an empty intersection with an infinite source.
* **#4849 and #11877.** The acoth example in #4849 concerns the indefinite primitive. W5 concerns the finite endpoint value. I ran the floating log integral in #11877 and got the real result −0.84657359028 with a detected endpoint singularity.
* **#8813, #17990 and #29080.** #8813 asks for a different representation of quadratic roots. The recurrence traceback in #17990 goes through polynomial preprocessing and division, without the W3 sparse rescaling evidence or the C15 divisor prefix. #29080 concerns what `is_polynomial` returns for dependent expressions. In C3 the method is absent altogether.

### Limits of the investigation

I investigated the failing checks from the recorded master run. I did not trace the historical causes of passing examples or the items explicitly left out of #31017. I compared the two reported regressions against 1.14.0 without bisecting the intervening commits. I did not exhaust hash seeds, precision settings, arithmetic backends, alternative integration contours or solver hints. The timing data describe this container. My searches covered the local SymPy issue index, selected full-text patterns and related discussions in the issue and pull-request threads. I did not systematically search standalone discussions, external references or the mpmath tracker, or replay every example from the large umbrella issues. I found the decisive operations in SymPy itself.
