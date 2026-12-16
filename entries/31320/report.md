The Meijer G integrator shifts the integration variable by a bound summation index. The sum binds the new occurrence of its index, so it cancels the old occurrence inside every delta. The shifted variable still carries the original variable's positivity assumption, so every delta becomes zero. SymPy accepts the resulting zero antiderivative in all six failures, including the three statistics checks.

## How the integral loses its mass

I traced the calls and local variables on SymPy `3de2294ddc` using `sys.settrace`. I repeated the instrumented run with the per-check alarms disabled under a 40-second process limit because tracing exceeded the first scaled integral's alarm. It reproduced the six wrong zeros and six passing controls. Here `f = Sum(DiracDelta(x - y), (y, 1, 3))` and `d` stands for the generated positive dummy.

In `sympy/integrals/integrals.py`, `integrate` passes `'deep': False` to `integral.doit(**doit_flags)` (1801–1813). The finite-sum shortcut in `Integral.doit` (695–702) tests the outer expression.

```python
if isinstance(self.function, Sum):
    ...
    return _sum.func(_i.func(_sum.function, *_i.limits).doit(), *_sum.limits).doit()
```

For the bare sum and the sum with the half inside, I saw the summand integrated first, yielding `Heaviside(d - y)` and `Heaviside(d - y)/2`. Expanding the sum first also works. An outside coefficient makes the integrand a `Mul`, so this shortcut is skipped and the sum stays unevaluated. As a control, `Integral(f/2, (x, 0, 5)).doit()` with its default deep evaluation gave `3/2`.

For the nonnegative endpoints in these checks, `Integral.doit` (747–761) recurses with a new variable.

```python
if all(i.is_nonnegative for i in l) and not x.is_nonnegative:
    d = Dummy(positive=True)
...
did = self.xreplace(reps).doit(**hints)
```

Only later does `Integral._eval_integral` separate the coefficient with `coeff, g = g.as_independent(x)` (1233). At 1342–1347 it calls `h = meijerint_indefinite(g, x)` and, if `h is not None`, appends `coeff * h`. I saw the same `g = Sum(DiracDelta(d - y), (y, 1, 3))` for the half, double and shorter-interval checks.

In `sympy/integrals/meijerint.py`, `_find_splitting_points` (413–425) descends into the summand without tracking bound variables.

```python
m = expr.match(p*x + q)
if m and m[p] != 0:
    res.add(-m[q]/m[p])
elif not expr.is_Atom:
    stack.extend(expr.args)
```

It returns `{y}` from `d - y`, even though `g.free_symbols == {d}`. In `meijerint_indefinite` (1668–1676) the trial with zero shift returns `None`. The next trial treats `y` as a shift for the entire sum.

```python
for a in sorted(_find_splitting_points(f, x) | {S.Zero}, key=default_sort_key):
    res = _meijerint_indefinite_1(f.subs(x, x + a), x)
    if not res:
        continue
    res = res.subs(x, x - a)
```

In `sympy/concrete/expr_with_limits.py`, `ExprWithLimits._eval_subs` (394–415, 431) checks `xab[0].free_symbols.intersection(old.free_symbols)`. Here the old symbol is `d`. The extra check on the replacement at 407–413 is specific to undefined functions. The symbol substitution executes `func = func.subs(old, new)` and `return self.func(func, *limits)` with the same index `y`.

Consequently `(d + y) - y` becomes `d` in every term. A genuine translation by a free parameter `y` would leave distinct arguments `d + y - 1`, `d + y - 2`, `d + y - 3`. Moreover, positivity of the original coordinate says nothing about the sign of its difference from a shift. In `sympy/functions/special/delta_functions.py`, `DiracDelta.eval` (214–215) sees `if arg.is_nonzero: return S.Zero`. The helper receives `Sum(0, (y, 1, 3))`. Its result was `Piecewise((0, d < 1), (0, True))`, which passes the truth test above. The reverse substitution collapses it to literal zero, accepted as `h` before either endpoint is evaluated.

## Why the probabilities and density fail together

In `sympy/stats/rv.py`, `IndependentProductPSpace.probability` (480–495) uses `expr = condition.lhs - condition.rhs` and `dens = self.compute_density(expr)`. Both inequalities therefore use `U - G + 1`. The density check uses `U - G`. In `compute_density` (505–515) the continuous case calls `self.compute_expectation(DiracDelta(expr - z), **kwargs)`.

I traced the discrete expectation producing a sum first. `UniformDistribution.expectation` (`sympy/stats/crv_types.py`, 4416–4418) sets `kwargs['evaluate'] = True`. The call to `integrate(expr * self.pdf(var), (var, self.set), **kwargs)` in `SingleContinuousDistribution.expectation` (`sympy/stats/crv.py`, 276) integrates a piecewise density on [0, 2]. `Integral._eval_integral` calls `f.piecewise_integrate(x, **eval_kwargs)` (1185). The nonzero branch, with the geometric weight simplified, is

```python
Sum(2**(-G) * DiracDelta(d - z - G + c), (G, 1, oo))/2
```

I recorded shifts `z + G - 1` for both inequalities (`c = 1`) and `z + G` for the density (`c = 0`). All three yielded `Sum(0, (G, 1, oo))` and then the same all-zero piecewise primitive. The density was already `Lambda(z, 0)` before evaluation at `-3/2`. The two calls to `IndependentProductPSpace.probability` returned integrals of zero over opposite half-lines, both evaluating to zero. The three separate probability contributions in the controls bypass this mixed density.

## Isolation experiments

- For all three distinct sums I saved the proposed shift `a` and compared `g.subs(d, d + a)` with `g.as_dummy().subs(d, d + a)`. Renaming only the index left `DiracDelta(d + y - j)` or `DiracDelta(d + G - j)` with a fresh bound `j`. The helper returned `None` for each renamed trial.
- With a real dummy of unknown sign and unchanged indices, capture still occurred, but `DiracDelta(d)` survived. `meijerint_indefinite` returned `None` for all three sums.
- In a separate process I temporarily made `_find_splitting_points` return an empty set on `Sum` inputs, leaving the zero trial intact. All six failing calls then returned unevaluated integrals. This isolates the source of the spurious answers. It does not establish that the remaining algorithms can evaluate these expressions.

## Related issues

I searched the local SymPy issue bodies, comments and titles for the two distributions, sums with deltas, substitution and capture examples, the splitting and Meijer integration helpers, shifted sign assumptions and cross-references. I found no duplicate. The following issues share individual steps of the failure.

- **#31287 I6** exercises the same line 415 directly. I traced `Sum(x*y, (x, 1, 3)).subs(y, x)` to `Sum(x**2, (x, 1, 3))`, worth 14. Renaming the index first gave `6*x`. The analogous cosine integral gave `sin(2)/2` versus `sin(x + 1) - sin(x)`. The nested derivative also reached that line and gave `(1 - x**3)/3` after evaluation versus `x/2 - x**3/2` when integrated first. These expose general substitution capture independently of integration by shifts.
- **#31287 I1** shares the sign assumption at line 1669. For `sqrt(x + 1)*(x + 2)` on [-1/2, 0] I traced a shift of -2 with a negative dummy, although the shifted coordinate lies in [3/2, 2]. The value was about -0.760254. Evaluating the Meijer primitive with a real dummy of unknown sign gave +0.760254.
- **#21559** uses `exp(y-x)*Heaviside(x-y)` on [-x1, 0] with positive `x1`. I saw the shift by `x` keep a negative dummy, reducing `Heaviside(-d)` to 1. At `x1=1, x=-2` the result was `exp(2) - E` although the step vanishes throughout. With unknown sign the step survived and the Meijer routine returned `None`.
- **#29792** gave -1 for `sqrt(2-x)*sqrt(1/(2-x))` on [0, 1]. The shift by 2 made the integrand -1 immediately because the dummy was positive, although `x-2` is negative. With a real dummy of unknown sign the shifted product remained intact and gave +1 at the midpoint.
- **#31365** shares the erroneous substitution itself. All three even-power examples and the derivative example shifted by 1 with a positive dummy. For `(x-1)**2*sqrt(x)*sqrt(1-x)` I recorded `I*d**(5/2)*sqrt(d+1)`, worth -1/8 at `d=-1/2` versus +1/8 originally. The result was `-5*pi/128`. This overlap is limited. Using a real dummy without the sign preserved the midpoint value but still gave the wrong integral downstream. I did not isolate the downstream error.

The sign examples have no summation index to capture. They demonstrate why the integration variable's assumptions matter independently of the scope error.

### Candidates excluded

- **#7177** came closest. Tracing its Laplace transform of a Heaviside series showed the shift `a*n` capturing `n` and losing the step. The helper discarded that trial with `None`. Withholding just that shift left the same unevaluated transform, so I found no evidence it caused the reported non-evaluation.
- **#31287 I2** concerns moving an integral past a variable-dependent sum limit. The failing products here skip that branch. **#20872**, **#20111** and **#19941** discuss density integrals, but their delta examples lack the captured sum index. **#6756** uses deltas in a discrete sum without this integration. **#17383** concerns derivative terms at endpoints. **#6427** showed only zero shifts before my nine-second cutoff, so the comparison is inconclusive.
- **#4086**, **#5091**, **#5265**, **#5146** and **#6885** concern substitution for an existing index or in its limits. **#17794** concerns matching expressions with different dummies. **#11829** and **#20127** concern blocked indexed replacements. **#31288 P10**, **#14796** and **#19220** involve the undefined-function path. None establishes capture of a replacement symbol here.
- The capture in **#31279 F7** and **#30788** involves Lambda, in **#31275 V59** the `Subs` object, in **#31275 V298** differentiation of an indexed summand, in **#31283 S2** moving a factor into a sum, in **#31282 S4** combining sequences, in **#31288 P7** changing an index and in **#31294 R15/S5** creating a binder in statistics code. These use different operations.
- **#30685** and **#25786** used zero shift in my runs. The former still gave the wrong sign, the latter now gave a positive Gaussian integral. **#25949** now gave the correct positive hyperbolic integral despite the shift. **#28485** concerns whole-line Gaussian splitting in the definite routine.
- In **#30484** both nonzero shifts returned `None`. The complex result came from the unshifted trial. In **#30842** the shift by -2 preserves positivity on [1, 3], and the spurious imaginary terms were present even in the indefinite primitive with an unconstrained variable.

The search covered SymPy issues only. I did not systematically search pull requests, discussions or mpmath, rerun every textual match, test old releases, or check arbitrary nested binders, other mixed laws or endpoint conventions.
