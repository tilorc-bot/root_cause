All three failures come from repeated affine changes of variable in `manualintegrate`. Integration by parts produces a linear factor multiplying a logarithm. Substituting that factor recreates an earlier integral with a much larger coefficient inside the trigonometric function. The solver treats each copy as new. Before it reaches its depth limit, formatting an argument to `debug` converts a large integer to decimal and raises `ValueError`, even with debugging off.

## How the integral repeats

I wrapped `IntegrationSolver.solve` on master `3de2294ddc` to record the pending integrands and the generators requesting them. I inspected the path to the exception, using bit lengths for large integers. Line numbers below refer to `sympy/integrals/manualintegrate.py` unless indicated otherwise.

For `x**2*sec(2*x + 1)`, the failing path starts with parts, then expansion and splitting the two logarithms. Write `S = sin(2*x + 1) - 1`. The negative logarithm term, after removing its constant multiplier, gives the following sequence. I renamed the successive dummy variables `t` and `z` and factored the numerator for readability.

```text
depth   rule requesting the integral   integrand
    5   mul_rule                       x*log(S)
    6   parts_rule                     2*x**2*cos(2*x + 1)/(2*sin(2*x + 1) - 2)
    7   mul_rule                       x**2*cos(2*x + 1)/(2*sin(2*x + 1) - 2)
    8   substitution_rule              (t - 1)**2*cos(t)/(16*sin(t) - 16)
    9   parts_rule                     (t/8 - 1/8)*log(sin(t) - 1)
   10   substitution_rule              z*log(sin(8*z + 1) - 1)
```

Why does the 2 in the denominator survive? In `parts_rule` the local search for a cyclic integral compares each remainder with the starting integrand (1887–1894).

```python
            coefficient = ((v * du) / integrand).cancel()
            if coefficient == 1:
                break
            if symbol not in coefficient.free_symbols:
```

I logged `v*du` and, in a separate run of `integral_steps` with `max_depth=13`, the ratios. Differentiating the log and integrating `x` first gives `x**2*cos(2*x + 1)/S`. Integrating the trig quotient on the next pass gives `log(2*S)/2`, so the remainder is `x*log(2*S)`. Its ratio to the starting term is `(log(2) + log(S))/log(S)`, still variable. Differentiating this scaled logarithm puts `2*S` in the denominator. The four-iteration bound applies only to one call of `parts_rule`. After the local attempts, `make_second_step` sends the remaining product back to the solver (1918–1920).

```python
            substep = yield from make_second_step(steps[1:], v * du)
            return PartsRule(integrand, symbol, u, dv, v_step, substep)
        return (yield IntegralInfo(integrand, symbol))
```

At depth 7 the substitution `t = 2*x + 1` contributes a factor of 1/2 from the differential and 1/4 from the square, on top of the existing 1/2. I called `_parts_rule` on the resulting quotient. It differentiates `(t - 1)**2/16` and integrates `cos(t)/(sin(t) - 1)`, giving the product at depth 9.

The critical step is that `find_substitutions.possible_subterms` offers each factor of a product (1298–1303), including `t/8 - 1/8`. Direct substitution of that factor by `z` leaves `t` inside the log. For a non-rational integrand and a linear candidate, `find_substitutions.test_subterm` also replaces the remaining variable (1246–1258, excerpt).

```python
            a = u.coeff(symbol)
            b = u.subs(symbol, 0)
            symbol_of_u = (u_var - b)/a
            # avoid infinite recursion when b = 0, and avoid division by zero
            # when a = 0
            if b != 0 and a != 0:
                substituted = manual_subs(substituted, symbol, symbol_of_u).cancel()
```

Here `b = -1/8`, so the inverse is `t = 8*z + 1`. Calling `find_substitutions` directly gave `(t/8 - 1/8, 8, z*log(sin(8*z + 1) - 1))`. The solver extracts the constant multiplier 8 and leaves the 8 inside the sine.

For each successive slope `k` starting at 2, the same steps give a polynomial factor `(t - 1)**2/k**4`, hence a new slope `k**4/2`. I observed 2, 8, 2048 and 8796093022208. The cosecant check follows the same sequence with cosine in the log and an extra sign removed. For `x**2*sec(3*x + 1)` the first factor is `2*t/81 - 2/81`. The next slopes are rational, `81/2` and `43046721/16`.

The equality check in `find_substitutions` (1328) rejects a mere variable rename. `substitution_rule` (3634) requests `subrule = yield IntegralInfo(substituted, u_var)`. The active-path check in `IntegrationSolver.solve` (3854, 3866–3868) also normalizes only the variable name.

```python
        cachekey = integrand.xreplace({symbol: _cache_dummy})
        # ...
        if cachekey in self._active:
            # Stop this attempt, because it leads around in a loop
            return DontKnowRule(integrand, symbol)
```

Changing the slope changes the key. All three paths failed before the default depth limit of 100 (3819, 3861).

## Why a string conversion fails

The two formatting sites in the tracebacks are in `parts_rule` (1890) and `test_subterm` (1241).

```python
debug("Cyclic integration {} with v: {}, du: {}, integrand: {}".format(_, v, du, integrand))
debug("substituted: {}, u: {}, u_var: {}".format(substituted, u, u_var))
```

Python evaluates `.format` before `debug` can check `SYMPY_DEBUG` (`sympy/utilities/misc.py`, 245–251). With that flag false and Python's limit at 4300 digits, I inspected `StrPrinter._print_Integer` at `return str(expr.p)` (`sympy/printing/str.py`, 792).
| Check | Depth at failure | Formatting site | Integer bit length |
| --- | ---: | --- | ---: |
| `x**2*sec(2*x + 1)` | 40 | `parts_rule`, line 1890, in `du` | 21847 |
| `x**2*sec(3*x + 1)` | 38 | `test_subterm`, line 1241 | 25969 |
| `x**2*csc(2*x + 1)` | 47 | `parts_rule`, line 1890, in `du` | 21847 |

Suppressing just the message at 1890 in memory moved the original secant failure to 1241, again with 21847 bits.

## Isolation and controls

* I instrumented the inverse substitution at 1258 to reject just candidates that were direct factors of a product containing a log. This left the trig argument substitutions enabled. All three failing checks returned partial integrals, reached depths of at most 15, and gave zero for `trigsimp((result.diff(x) - f).rewrite(cos))`. All seven checks also passed on `6856a0953e`, the parent of `ed5e2f9b47`, which introduced the inverse substitution. I reproduced the exception on `ed5e2f9b47` itself.
* With a counter at 1258 and all candidates enabled, neither `x**2*sec(x)` nor `x**2*sec(2*x)` took that branch. For `x**2*sec(x + 1)` the second ratio in the local parts search was exactly 1. For `x*sec(2*x + 1)` the log term lacks the extra `x` needed to regenerate the quadratic. Both shifted controls used affine substitutions and returned correct derivatives.

I did not run the search to completion with decimal conversion unrestricted, test other Python implementations or establish a recurrence for arbitrary symbolic slopes.

## Related issues

**#31287, M7 and M10 item 4.** I traced `manualintegrate` on M7's `x**2*cot(a - x)`, `x**2*cot(x + 1)` and `4*x**2*cot(a - 3*x/2)` with ordinary symbols. All three produced the same linear-factor substitution in a cosine logarithm. The first two reached slopes 8 and 2048 and failed at 1890. The third reached `81/2` and `43046721/16` and failed at 1241. The factor experiment above stopped all three exceptions. The same derivative check left unsimplified log and trig terms for the cotangents, so I draw no conclusion about those antiderivatives. M10 item 4 specifically describes the eager formatting confirmed by the traceback and message experiment.

M7's two exponential cases share the repeated inverse substitution and failure to recognize affine copies. They use exponential arguments as candidates and `combine_power_rule` to recreate them. I traced `(exp(2*x + 1) - exp(x))*exp(-x**2)` through arguments `2*x + 1`, `3*t/2 + 1/2` and `10*t/9 + 1/3` before stopping after 30 seconds at depth 20. For `exp(-x**2 + 3*x + 1)*sin(x)`, `trig_cmplx_exp_rule` led to the same process starting with `3*x + 1` and then `11*t/9 + 2*I/3`. I stopped at depth 25. Rejecting only inverse substitutions of exponential arguments in memory made both calls return error-function expressions within two seconds. I did not observe a digit-limit exception in these two runs. M5 is separate. I reproduced its `PolificationFailed` at `factor_list(denom_c)` (3649) at a maximum depth of two.

I searched the SymPy and mpmath issue bodies and comments for the issue and commit references, substitution and parts routines, integer conversion errors, and combinations of manual integration or trig functions with hangs, recursion and performance terms. I also screened recent integration issue titles. I ruled out these candidates.

* For #30677 and its follow-up #30869, the log-over-cosine integrand returned from `manualintegrate` without entering 1258. The interrupted traceback in #30677 mentions formatting but shows no growing affine sequence. I tested the manual stage only.
* The manual calls for #9858 and #30071 (parts and exponential hangs), #30014 (quadratic sine), #16161 and #26587 (secant forms), #22863 (quadratic radical), #30998 (float power) and #30908 (assumptions) all returned with zero visits to 1258. #30167 likewise returned an unevaluated integral without the inverse substitution.
* #11876 concerns a missing logarithmic substitution, #15494 a zero substitution derivative and #15498 polynomial growth in `heurisch`. Their reports describe different operations. #24033 and mpmath #716 concern the general Python conversion limit, without the integration search that creates these integers.

I did not inspect every keyword hit, search discussions or external links, or rerun historical versions of the rejected reports. PR #31028 refers to this issue and is excluded from the issue list.
