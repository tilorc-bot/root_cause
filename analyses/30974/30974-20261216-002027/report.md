Integration by parts and two affine substitutions repeatedly recreate a logarithmic integral with a larger coefficient of the variable inside the sine or cosine. The changing coefficient defeats cycle detection, and formatting a debug message eventually exceeds Python's integer conversion limit. The reported secant, the slope 3 variant and the cosecant all fail this way.

## One trip through the cycle

Line numbers refer to `sympy/integrals/manualintegrate.py` at `3de2294ddc` unless otherwise indicated. I wrapped `IntegrationSolver.solve` to record its input, the requesting generator and the active depth. I also inspected the generators' substitution tuples and parts steps. The following uses different letters for successive `Dummy("u")` variables.

For `x**2*sec(2*x + 1)`, the initial substitution of `2*x + 1` into the original integral gives only a partial solution. The failing path starts when the solver tries parts on the original input. With `s = 2*x + 1`, it first integrates `sec(s)` to `log(tan(s) + sec(s))/2`. Differentiating the log in another parts step gives a trigonometric quotient. Integrating that quotient via `bioche_substitution` gives a difference of logs of `sin(s) ± 1`. Expanding the product with `x` and splitting off constants leads to `x*log(sin(s) - 1)` at depth 5. Calling `manualintegrate` directly on this smaller input also raised the same `ValueError`.

1. For `x*log(sin(s) - 1)`, parts differentiates the log and integrates `x`. On the way back, the primitive of `cos(s)/(sin(s) - 1)` is returned as `log(2*sin(s) - 2)/2`. The scaled argument matters. The new log differs from the original by a constant locally, so the quotient of the two logs still depends on `x`. The cyclic parts test does not recognize a multiple of the original integrand.
2. After the four local iterations, `parts_rule` requests `2*x**2*cos(s)/(2*sin(s) - 2)`. At lines 1714–1716 `mul_rule` takes out the leading 2. Substituting `t = 2*x + 1` in what remains, including `dx = dt/2`, gives `(t - 1)**2*cos(t)/(16*(sin(t) - 1))`. The actual denominator is `16*sin(t) - 16`.
3. Parts now differentiates `(t - 1)**2/16` and integrates `cos(t)/(sin(t) - 1)`. Its eventual request is `(t/8 - 1/8)*log(sin(t) - 1)`. The substitution search takes the **linear factor itself** as `z = t/8 - 1/8`. This changes the remaining `t` inside the sine to `8*z + 1` and factors out 8. At depth 10 the solver is back at `z*log(sin(8*z + 1) - 1)`.

For the positive power-of-two slopes `a` on this path, step 2 leaves `x**2*cos(s)/(a*sin(s) - a)`, where `s = a*x + 1`. The substituted polynomial is `(t - 1)**2/a**4`, so the next slope is `a**4/2`. I observed `2, 8, 2048, 8796093022208` at depths 5, 10, 15 and 20. The cosecant path uses `log(cos(s) - 1)` with a minus sign extracted by `mul_rule` and the same slopes. For slope 3 I observed `3, 81/2, 43046721/16`. Once the slope is fractional, extracting numerical factors changes the recurrence.

## Why the search continues

In `parts_rule` (1887–1895, 1915–1924), the four-iteration limit applies to one invocation. The last remainder goes back to the full solver via `make_second_step`.

```python
for _ in range(4):
    ...
    coefficient = ((v * du) / integrand).cancel()
    if coefficient == 1:
        break
    if symbol not in coefficient.free_symbols:
        ...
```

```python
return (yield IntegralInfo(integrand, symbol))
```

Both substitutions above depend on `find_substitutions.test_subterm` (1242–1260). Direct replacement leaves the old variable in the polynomial on the first pass and inside the log on the second. The fallback eliminates those occurrences.

```python
substituted = manual_subs(substituted, u, u_var).cancel()

# if the term is linear, then we can solve for u in terms of the symbol
# and substitute that in this is useful for cases like exp(x)/(x+1)
if (
    substituted.has_free(symbol) and
    # avoid redundant rational function shift
    not integrand.is_rational_function(symbol) and
    u.is_polynomial(symbol) and degree(u, symbol) == 1
):
    a = u.coeff(symbol)
    b = u.subs(symbol, 0)
    symbol_of_u = (u_var - b)/a
    # avoid infinite recursion when b = 0, and avoid division by zero
    # when a = 0
    if b != 0 and a != 0:
        substituted = manual_subs(substituted, symbol, symbol_of_u).cancel()
```

The equality check at 1328 compares only with the current integrand under a variable rename. `substitution_rule` requests the child before it can test whether the child was solved (3633–3640).

```python
for u_func, c, substituted in substitutions:
    subrule = yield IntegralInfo(substituted, u_var)
```

`IntegrationSolver.solve` (3854–3868) also normalizes only the variable name. Every new slope yields a different key. The default depth limit is 100 (3819).

```python
cachekey = integrand.xreplace({symbol: _cache_dummy})
...
if cachekey in self._active:
    # Stop this attempt, because it leads around in a loop
    return DontKnowRule(integrand, symbol)
```

This also explains the controls. With `sec(2*x)`, the zero offset blocks the fallback. With `sec(x + 1)` or `sec(x)`, the log returns unchanged and the same request is already active. With `x*sec(2*x + 1)`, the first differentiation of the polynomial leaves a constant, so the log lacks the `x` factor that starts the cycle.

## Where the exception occurs

The last integration frame was `parts_rule` line 1890 for both slope 2 failures and `test_subterm` line 1241 for slope 3.

```python
debug("Cyclic integration {} with v: {}, du: {}, integrand: {}".format(_, v, du, integrand))
debug("substituted: {}, u: {}, u_var: {}".format(substituted, u, u_var))
```

`SYMPY_DEBUG` was false. Python evaluates `.format` before `debug` checks that flag in `sympy/utilities/misc.py` (245–251). Both paths reach `StrPrinter._print_Integer` in `sympy/printing/str.py:792`, which executes `return str(expr.p)`. I inspected the offending integers in the traceback. For slope 2 the magnitude in `du` was `2**21846` (6,577 digits), and for slope 3 the transformed denominator contained `3**16384` (7,818 digits). Python 3.13.18 allowed 4,300 digits.

## Experimental checks

- The reported call failed at `337a57463b`, at `ed5e2f9b47` and on master. On `6856a0953e`, the parent of `ed5e2f9b47`, all seven derivative checks passed. The intervening commit added the linear fallback along with other changes.
- To isolate the second substitution on master, I filtered the candidates returned by `find_substitutions` only for products containing a log where the candidate was an additive linear factor and the child still contained a trig log. This removed two candidates per secant case and four for cosecant, including the opposite signs. All three returned partial integrals with `trigsimp(result.diff(x) - integrand) == 0`. The filter removed nothing for the scale-only, shift-only and linear-factor controls.
- In a separate run I had the integer printer emit a placeholder for very large integers. The reported call continued past the first 21,847-bit integer with 41 solver frames. I stopped at a 43,693-bit integer with 44 frames. Avoiding that first conversion left the growth intact. I did not run the unrestricted search to its depth limit or establish behavior for arbitrary slopes, shifts or assumptions.

## Related issues

**#31287, M7's trigonometric examples and M10 item 4 — duplicate.** M7 mentions the reported secant and three cotangents. I ran `manualintegrate` on `x**2*cot(x + 1)`, `x**2*cot(a - x)` and `4*x**2*cot(a - 3*x/2)` with ordinary symbols. All raised the same conversion error. The traces showed the cosine-log path with initial arguments `2*x + 2`, `2*a - 2*x` and `2*a - 3*x`. The linear factors produced slopes of magnitude 8, 8 and 81/2 respectively. Suppressing just the fallback at 1257–1258 in memory let all three return. M10 item 4 describes the eager debug formatting behind this same exception, which I verified above. The duplicate designation covers that failure in the trigonometric examples.

**#31287, M7's exponential examples — same cause.** I instrumented the fallback and gave each call about 12 seconds. Both `(exp(2*x + 1) - exp(x))*exp(-x**2)` and `exp(-x**2 + 3*x + 1)*sin(x)` timed out. The first selected successive affine arguments `2*x + 1`, `3*u/2 + 1/2` and `10*u/9 + 1/3`. The second entered `trig_cmplx_exp_rule` and then the same pattern of affine substitutions. In each case, `test_subterm` eliminated a remaining variable and the transformed integrand evaded the same equality checks. Suppressing that fallback gave error-function results in under a second each. Here `combine_power_rule` creates fresh exponential arguments and the substitution candidate occurs inside an exponential. These examples need no parts step or linear factor outside a log. I did not establish an eventual exception for either one.

### Candidates excluded

- **#9841** is particularly close. I reproduced a 4,300-digit error on `(3**x + 4**x)/5**x`. The candidate was `-x`, direct substitution grew the bases, and I counted zero linear fallback calls. The conversion came from generator sorting in `cancel` at 1242.
- **#30677** reached depth 90 in a 12-second trace of its log/trig quotient through `manualintegrate` on the reported `319ea7a618`, with zero linear fallback calls. On master that call returned at maximum depth 14, also with zero calls. For the follow-up **#30869** the full definite `integrate` was in `heurisch` at my seven-second cutoff. **#30998** was in `meijerint_indefinite` at the same cutoff. Neither trace showed this substitution cycle.
- **#8958**, **#9858** and **#30014** returned on master without entering the fallback for the rational, nested exponential and quadratic sine examples respectively. **#8522** and **#15498** describe slow work in `heurisch`. **#22863** profiles a slow algebraic integral years before this fallback existed. **#16161** concerns an unevaluated integral with an unshifted squared secant.
- **#31287 M5** reached `factor_list(denom_c)` at 3649 after two fallback calls and raised `PolificationFailed`. M6 reports a polynomial-domain failure in `ratint`. **#30908** concerns reuse of a cached result under different assumptions. **#24033** discusses Python's conversion limit itself, including printing a large factorial.

I searched the mirrored SymPy and mpmath issues and comments for digit-limit errors, function names, the regression commit, affine substitution, trigonometric examples and growth or recursion symptoms. I also screened recent SymPy integration hangs. I did not search discussions or images, test omitted PRs, rerun every historical report or audit the rest of #31287.
