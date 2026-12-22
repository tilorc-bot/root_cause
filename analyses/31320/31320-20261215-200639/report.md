# Why scaled sums of point masses integrate to zero

All six wrong results on SymPy `3de2294ddc` follow the same path. The Meijer G integrator picks a shift from **inside a sum**. Substitution captures a symbol in the shift, making every delta have the same argument. The shifted variable also inherits the original variable's positivity, so that argument appears to be nonzero everywhere. SymPy has already lost the masses before it evaluates the antiderivative at the endpoints.

## How the shift changes the integrand

In `sympy/integrals/integrals.py`, `integrate` passes `'deep': False` to `Integral.doit` (1801–1813). This leaves a finite sum inside a product unevaluated. The special case in `Integral.doit` (695–702) applies only when the integrand itself is a sum. For finite, independent limits it integrates the summand first.

```python
if isinstance(self.function, Sum):
    ...
    return _sum.func(_i.func(_sum.function, *_i.limits).doit(), *_sum.limits).doit()
```

For the product, `Integral.doit` uses the bounds to choose a new variable (749–761).

```python
if all(i.is_nonnegative for i in l) and not x.is_nonnegative:
    d = Dummy(positive=True)
...
did = self.xreplace(reps).doit(**hints)
```

Only later does `Integral._eval_integral` separate the multiplier with `coeff, g = g.as_independent(x)` (1233). It calls `h = meijerint_indefinite(g, x)` (1342) on the sum alone. By then the test at line 695 has already been bypassed.

In `sympy/integrals/meijerint.py`, `_find_splitting_points` (420–424) visits the sum's arguments without tracking which symbols are bound.

```python
m = expr.match(p*x + q)
if m and m[p] != 0:
    res.add(-m[q]/m[p])
elif not expr.is_Atom:
    stack.extend(expr.args)
```

For `Sum(DiracDelta(d - y), (y, 1, 3))` this returns `{y}`, even though `y` is local to the sum. `meijerint_indefinite` (1668–1672) uses it to translate the whole expression.

```python
for a in sorted(_find_splitting_points(f, x) | {S.Zero}, key=default_sort_key):
    res = _meijerint_indefinite_1(f.subs(x, x + a), x)
    if not res:
        continue
    res = res.subs(x, x - a)
```

In `sympy/concrete/expr_with_limits.py`, `ExprWithLimits._eval_subs` checks for conflicts with the **old** symbol (404–406). The extra check involving `new` at 407–413 applies only to undefined functions. For the substitution of `d` it executes lines 414–415 and 431 with the original index.

```python
if sub_into_func:
    func = func.subs(old, new)
...
return self.func(func, *limits)
```

With a distinct index `k`, translating by a free `y` gives `DiracDelta(d + y - k)`. Instead the inserted `y` cancels the bound `y`, leaving `DiracDelta(d)`. The shift also reuses positive `d` for the translated coordinate. For example, shifting by 2 on [0, 5] gives a coordinate in [-2, 3], with zero exactly at the second mass. In `sympy/functions/special/delta_functions.py`, `DiracDelta.eval` (214–215) consequently executes `if arg.is_nonzero:` followed by `return S.Zero`.

## Evidence from the checks

I ran the recorded script under Python's line tracer, recording the shifts, substitutions and return values. Here `d` denotes the positive dummy and `z` the density variable.

| Checks | Delta argument before translation | Nonzero shift |
| --- | --- | --- |
| `half the sum`, `twice the sum`, `half the sum with two masses in range` | `d - y` | `y` |
| `half a geometrically weighted infinite sum` | `d - y` | `y` |
| `U - G <= -1` | `d - z - G + 1` | `z + G - 1` |
| `U - G <= 0` | `d - z - G` | `z + G` |

In all six traces the zero shift returned `None`. The second attempt passed `Sum(0, ...)` to `_meijerint_indefinite_1`. It returned `Piecewise((0, d < 1), (0, True))`, so the `if not res:` guard at 1670 did not skip the result. Substituting back at 1672 reduced it to literal zero. `Integral._eval_integral` accepts that value with `if h is not None:` and `parts.append(coeff * h)` (1345–1346).

For both probabilities, `IndependentProductPSpace.probability` in `sympy/stats/rv.py` (480–482) uses `expr = condition.lhs - condition.rhs` and `dens = self.compute_density(expr)`. Its `compute_density` (509–510) calls `self.compute_expectation(DiracDelta(expr - z), **kwargs)`. The discrete expectation in `sympy/stats/drv.py` (175–177) constructs `Sum(expr * self.pdf(var), (var, self.set.inf, self.set.sup), **kwargs)`. Then `UniformDistribution.expectation` in `sympy/stats/crv_types.py` (4416–4418) sets `kwargs['evaluate'] = True`. I observed the geometric weights `(1/2)**(G - 1)/2` inside the infinite sum and the uniform density `1/2` outside it, in the active branch of a piecewise integral over [0, 2]. The trace already showed `dens = Lambda(_z, 0)` at line 483. The final probability integral just integrated zero over `(-oo, 0)`.

The bare sum and the sum with the half inside both reached line 702 and produced Heaviside antiderivatives. Expanding the sum first also gave the correct three Heaviside terms. The geometric tail checks returned 1/2 and 1/4 without the mixed density calculation.

I repeated the script with three independent experiments in memory.

* I excluded candidate shifts containing the sum's bound index.
* I retained the shifts and called `as_dummy()` on the sum only at a conflicting substitution. Both runs left all six results unevaluated and preserved the five passing controls. In the second run the finite sum retained `DiracDelta(d + y - _0)`.
* I evaluated the nonzero shifts using a fresh coordinate `t`, undoing each shift with `t -> x - a`. Copying the original assumptions reproduced all six zeros. With only `real=True`, the capture still occurred, but `DiracDelta(t)` survived and the helper returned `None`. All six results again contained unevaluated integrals.

These experiments isolate the false zeros. They do not establish that SymPy can evaluate the remaining integrals. I tested this commit only and did not investigate other distributions, endpoint conventions or the general validity of exchanging an infinite sum and an integral.

## Related issues

I searched SymPy issue texts and comments for delta sums, Uniform with Geometric, `_find_splitting_points`, `meijerint_indefinite` with sign or shift terms, and substitution or capture involving bound variables. I followed references from those matches. I counted a shared erroneous step even when the other issue does not require both steps.

**#31287, I6.** I traced three examples to the same line 415 in `ExprWithLimits._eval_subs` with `old=y`, `new=x` and bound `x`. For `Sum(x*y, (x, 1, 3)).subs(y, x).doit()` I got 14, and for `Integral(cos(x+y), (x, 0, 1)).subs(y, x).doit()` I got `sin(2)/2`. Renaming with `as_dummy()` before substitution gave `6*x` and `sin(x+1) - sin(x)`, matching evaluation before substitution. For `Integral(x*y, (x, y, 1), (y, 0, x)).diff(x).doit()` the boundary substitution at `integrals.py:1038` gave `1/3 - x**3/3`. Renaming before differentiation gave `x/2 - x**3/2`, matching differentiation after evaluation.

**#29792.** I ran `integrate(sqrt(2-x)*sqrt(1/(2-x)), (x, 0, 1))`. At line 1669 the shift by 2 made the integrand simplify to -1 because the coordinate was still positive, although `x - 2` lies in [-2, -1]. In the fresh-coordinate experiment, copying positivity gave -1 and using only reality gave 1, the constant value on the interval.

**#31287, I1.** I ran all five definite examples and the negative-symbol derivative check. For `sqrt(x+1)*(x+2)` on [-1/2, 0], the shift by -2 retained negativity even though `x+2` is positive. The helper's branch test was `t < -1` with copied assumptions and `Abs(t) > 1` with reality alone. The integral changed from approximately -0.760254 to +0.760254. All four negative-interval results then agreed with `Integral.evalf(8)`, and the derivative residual at -1/2 changed from -2.12132 to zero.

### Candidates excluded

* The positive-interval example in #31287 I1 remained negative with the real coordinate. Likewise #31365's minimal example still gave `-5*pi/128`. For the latter I checked `_split_mul(t**2*sqrt(-t)*sqrt(t+1), t)` directly. Its factors multiply to -1/8 at -1/2 where the input is +1/8, even without a sign assumption. #31287 I2 instead moves integration past variable-dependent summation limits.
* #13850 shifts by -1, so the shifted coordinate `x+1` really is positive on [0, 1]. The `sin(x)/x` case in #4706 has only the zero splitting point. #25786's Gaussian gave the correct positive result on master without a nonzero shift.
* #15124 uses indexed terms without a sum binder. #17260's covariance traceback fails during matching, before a shift is applied. #24781 concerns a variance calculation with normal variables and a definite Meijer G call, with no evidence of either conflicting substitution or a sign carried through this shift.
* #4086 and #24157 concern changing an integration variable itself. #5091, #5146, #5265 and #6885 concern which existing occurrences are bound or free in limits. #17794 concerns matching expressions with distinct dummies. #5431, #5670 and #20127 concern blocked replacements of expressions containing a bound variable. #14796, #19220 and #31288 P10 concern undefined function classes. None demonstrates a newly inserted symbol being captured here.
* #30788 concerns `Lambda.subs`, which returned `Lambda(_x, _x + x)` in my run. #31279 F7 reproduced a squared summand through `Lambda.__call__` and `xreplace`, without line 415. #31275's `Subs` example, #31282 S4, #31283 S2 and #31288 P7 involve separate operations on `Subs`, sequences, factors moved into sums and explicit index changes, respectively. #30674 substitutes zero after summation.

I screened candidates by their examples and tracebacks and ran the comparisons described above. I did not replay every search hit, search mpmath or discussions, or test historical revisions. #31323 is a pull request and was excluded from the issue list.
