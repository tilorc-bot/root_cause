# Spurious and missing real roots of logarithmic equations

On SymPy `3de2294ddc`, seven failures pass through a forced combination of logarithms. One of those also exposes an independent range error in function inversion. The eighth failure loses a singularity during expansion before the logarithmic solver runs.

I used `sys.settrace` to record arguments, intermediate expressions and returns in `sympy/solvers/solveset.py`. I also compared original and transformed residuals by substitution. Below, `x` is real unless stated otherwise, `T = 2*I*pi`, and the default domain for these experiments was `S.Reals`.

## Forced combination changes the equation

In `sympy/solvers/solveset.py`, `_transolve.add_type` dispatches logarithmic sums to `_solve_logarithm` (2380–2381). Its entire calculation (2032–2035) is

```python
new_lhs = logcombine(lhs, force=True)
new_f = new_lhs - rhs

return _solveset(new_f, symbol, domain)
```

The documented `force=True` behavior in `sympy/simplify/simplify.py:1015–1026` permits assuming positivity when signs are unknown. A real symbol does not establish positivity. The helper returns the solutions of the new equation without testing equivalence on the supplied domain.

### Four log square failures

For `A = 2*log(x) - log(x**2)`, ordinary `expand()` and unforced `logcombine(A)` left the expression intact. Forcing the combination turned `2*log(x)` into `log(x**2)` and the difference into zero. Substitution at `-1, 0, 1` gave `2*I*pi, nan, 0` before combination and `0, 0, 0` afterwards. For every negative real input the two copies of the principal logarithm each contribute `I*pi`. The logarithm of the square contributes no imaginary part.

| Failing check | Traced consequence |
| --- | --- |
| `log square over reals` | The recursive call solved zero and returned all reals. |
| `log square on negative domain` | It returned the entire negative half-line, where the residual is `T`. |
| `log square on nonnegative domain` | It included zero, where both logs are singular. |
| `log square equals 2*pi*I` | The helper received `rhs=T`, giving `new_f=-T`. The recursive call stripped the constant factor to 1 and returned `EmptySet` at line 1301, losing every negative real. |

Two controls explain the passing checks. For `A/2` the forced result was `log(x/Abs(x))`, which retained the sign and the denominator. On `FiniteSet(-1, 0, 1)`, `_solve_as_rational` already returned `{1}` and the logarithmic helper never ran.

### Three sum failures

For `B = log(x-3) + log(x+3)`, only the forced combination gave `log((x-3)*(x+3))`. At `-sqrt(10)` both arguments are negative and their product is 1. I obtained `T` for the sum and 0 for the combined log. At `sqrt(10)` both values were 0. This accounts for the extra negative root in `sum of logs equals zero` and `_solve_logarithm docstring example`. I traced the latter directly with an assumption-free symbol, reproducing the pair printed at lines 1989–1992.

For `sum of logs equals 2*pi*I`, combination removes the valid negative root from the transformed equation. The combined principal log can never equal `T`. A second step brings back both signs, including the invalid positive one. In `_invert_real` (231–239), the generic inverse branch applies

```python
return _invert_real(f.args[0],
                    imageset(Lambda(n, f.inverse()(n)), g_ys),
                    symbol)
```

Here `log.inverse()` is `exp`. There is no check that the target lies in the principal logarithm's range. I observed `g_ys={T}` become `{1}`, exactly as for target zero. Both runs then solved `(x-3)*(x+3)-1 = 0`. In isolation, `solveset(log(x)-T, x, S.Reals)` returned `{1}` without calling `_solve_logarithm`, even though substitution gives `-T`. With target `I*pi`, the same operation correctly gave `{-1}`.

The public caller sets `_check=True` (2583). Its final filter in `_solveset` (1420–1424) is

```python
if isinstance(result, FiniteSet):
    # check the result for invalid solutions
    result = FiniteSet(*[s for s in result
              if isinstance(s, RootOf)
              or domain_check(fx, symbol, s)])
```

This skips interval results. For both sum targets the trace showed `fx=B` and `domain_check` returning true at both roots. The check looks for infinities in subexpressions (`_domain_check`, 669–697). A finite nonzero residual passes.

## Expansion loses the singularity at zero

For `scaled logs cancel except at zero`, let `C = log(x) - log(2*x) + log(2)`. The first call to `_solveset` took the shortcut at 1285 and 1298–1299.

```python
expanded = f.expand()
# ... handling of relations ...
if expanded.is_zero:
    return domain
```

I obtained `log(2) + log(x)` from `log(2*x).expand()`. The positive factor 2 splits out in `log._eval_expand_log` (`sympy/functions/elementary/exponential.py:891–907`). This is valid for either sign of nonzero `x`. The cancellation in `C.expand()` gives 0 and erases the restriction `x != 0`. With `log=False`, expansion left `C` intact.

I temporarily replaced `_solve_logarithm` with a raising stub. Both targets for `A` and `B` hit the stub, while `C` still gave `Reals`. Even on the singleton domain `{0}`, solving `C` returned `{0}`, despite `C.subs(x, 0)` giving `nan` and `domain_check(C, x, 0)` giving false. The early return bypasses that check. The rational expression `(x+1)/x - 1/x - 1` took the same shortcut and also included zero.

## Related issues

I searched SymPy issue titles, bodies and comments for logarithmic equations, `logcombine`, `_solve_logarithm`, real inversion, spurious roots, singularities and whole-domain returns. I also followed references from related pull requests. Three issues had matching traces on master.

- **#31017 W8.** With a plain symbol, `solveset(log(x)+log(x-1)-log(2), x, S.Reals)` gave `{-1, 2}`. The helper combined the left side into `log(x*(x-1))` with target `log(2)`. Both passed the domain check. Substitution into the original residual gave `T` and 0 respectively.
- **#31275 V271 and V272.** I ran `solveset_real(B, x)` and `solveset(log(x**y)-y*log(x), x, S.Reals)` with plain symbols. The first followed the same product calculation and returned both signs. For the second the initial expansion retained the logs, then forced combination gave zero and the helper returned `Reals`. At `x=-1, y=2` the original residual was `-T`. The two assertions occur in `sympy/solvers/tests/test_solveset.py:3232–3233,3246` on this checkout.
- **#30114, all ten examples.** I traced each real-domain `solveset(Eq(fn(x), target), ...)` call for `asin` at ±2, `acos` at 4 and −1, `atan` and `acsc` at 2, `acot` and `asec` at 4, and `acosh` and `asech` at −1. All reached the same unchecked inverse application at line 237 and returned a singleton with numerically nonzero residual. For instance `asin(x)=2` gave `sin(2)`, with residual `pi-4`. This overlap concerns only the inversion step in the shifted sum.

### Other candidates

- **#7190 and #6248** concern the older `solve` interface and its ability to solve logarithmic equations. Running `solve(B, x)` with a plain symbol now gives only `[sqrt(10)]`. **#18437** concerns symbol assumptions in tests. The two-root result here occurs with either symbol choice.
- **#31283 S7** concerns forcing a combination despite a *known* negative sign. I reproduced `log(p*q)` for negative `p, q`. Here `(x-3).is_nonpositive` is `None`, whereas `p.is_nonpositive` is true. The solver relies on a forced identity even in the documented unknown-sign case.
- **#31275 V273** also reaches the helper. I obtained a `ConditionSet` for the hyperbolic identity and a valid positive root for the radical equation. Neither exhibited an invalid root from lost phase or cancellation.
- **#16648 and #23858** concern nonreal intermediate square roots at real zeros. For #16648 I verified all three residuals are zero. **#23028** concerns radical inversion, and **#31286 V2** concerns radical candidates in an unevaluated intersection. Tracing their first real examples showed neither the logarithmic reduction nor the generic inverse step above.
- **#12527 and #17324** concern trigonometric singularities. The traces for `1/tan(x)` and the derivative of `tan(x)*sin(2*x)` over the reals showed no expansion to zero. **#25709** produced an extra zero through a piecewise real-root expression, also without that shortcut.
- **#11878, #12429, #12466 and #12559** concern inequalities with a single log. Their reported interval examples gave the correct endpoints on master. **#30584** involved a symbol-independent inequality, which now returns `Reals` through the relational branch. **#31341** involved a rational equation with a vanishing numerator. Its first example now excludes 1 and did not take the expansion shortcut.
- **#9586** concerns inversion of periodic trig functions, and **#10085** concerns the separate exponential branch of `_invert_real`. Neither reports applying the generic inverse outside a principal range.

I did not search mpmath or discussion threads, exhaustively inspect indirect solver calls, or rerun historical releases. I did not test general complex domains, classify arbitrary parameter values, or run the full SymPy suite.
