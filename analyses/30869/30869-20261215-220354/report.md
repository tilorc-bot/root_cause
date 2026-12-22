Both `reported integral` and `coefficient one third` time out because SymPy retries six integrals left over from integration by parts. Splitting a trigonometric derivative into separate terms gives `heurisch` a much more expensive problem. For just one of those terms it repeatedly builds a system of 11,830 coefficient equations. The delay occurs while looking for an antiderivative, before evaluating the endpoints.

## How the six integrals arise

I traced `integrate` and inspected the rule tree from `integral_steps(f, x)` on master `3de2294ddc`. Write `c = cos(x)`, `t = tan(x)`, `s = sec(x)` and `f = log((1+c/d)/(1-c/d))/c`, with `d` equal to 2 or 3. Both trees have two consecutive `PartsRule` steps.

1. The first step differentiates the logarithm and integrates `1/c` to `log(t+s)`. The remaining product still has one logarithm.
2. The next step differentiates `log(t+s)` and integrates the first logarithm's derivative to `log(c+d) - log(c-d)`. This leaves
   `(log(c+d) - log(c-d))*(t**2 + t*s + 1)/(t+s)`.
   The rational factor equals `s` wherever defined, since `1+t**2 = s**2`. The tree instead shows two rewrites followed by an `AddRule` with six terms.

In `sympy/integrals/manualintegrate.py`, `parts_rule` checks logarithm growth at lines 1872–1878, before the cyclic parts loop. The first comparison is one against one. The loop takes the second step without repeating that comparison (lines 1887–1911). I counted one logarithm in the input to that step and two in its remaining product.

```python
        if integrand.has(TrigonometricFunction) and integrand.has(log) and v_du.has(log):
            # Count log occurrences before and after
            log_count_before = integrand.count(log)
            log_count_after = v_du.count(log)
            if log_count_after > log_count_before:
                return
        # ...
        for _ in range(4):
            # ...
            next_constant, next_integrand = (v * du).as_coeff_Mul()
            result = yield from _parts_rule_gen(next_integrand, symbol)
```

For both inputs, `manualintegrate` **returns**. Its result contains four integrals with numerators `log(c ± d)*t**2` or `log(c ± d)*t*s` over `t+s`. Further parts steps on the two remaining terms leave integrals of `log(1+sin(x))*sin(x)/(c ± d)`.

## Where the time goes

In `sympy/integrals/integrals.py`, `Integral._eval_integral` retries the partial result (lines 1351–1365). It disables manual integration but leaves `heurisch_wrapper(g, x, hints=[])` enabled at line 1328.

```python
                    result = manualintegrate(g, x)
                    if result is not None and not isinstance(result, Integral):
                        if result.has(Integral) and not manual:
                            # ...
                            new_eval_kwargs = eval_kwargs
                            new_eval_kwargs["manual"] = False
                            new_eval_kwargs["final"] = False
                            result = result.func(*[
                                arg.doit(**new_eval_kwargs) if
                                arg.has(Integral) else arg
                                for arg in result.args
                            ]).expand(multinomial=False,
                                      log=False,
                                      power_exp=False,
                                      power_base=False)
```

I timed the calls and logged the polynomial sizes in `sympy/integrals/heurisch.py`. In one `d=3` trace, the first attempt on the original integrand reached `manualintegrate` at 5.3 seconds. It returned at 7.2 seconds. The first retry, on `log(1+sin(x))*sin(x)/(c-d)`, finished unsolved at 11.4 seconds.

For both inputs the next retry was `log(c-d)*t**2/(t+s)`. Its generators are `x`, the logarithm, `sin(x)`, `c`, `t` and `s`. Treating these as six polynomial variables gives 462 monomials through degree five, compared with 70 in the initial trial on `f`.

In `heurisch` and its nested `_integrate` (lines 666–675, 745–747 and 776–783), each monomial gets an unknown coefficient. SymPy differentiates the candidate antiderivative, clears denominators and expands the numerator into a polynomial. Each coefficient of that polynomial supplies a linear equation.

```python
        monoms = tuple(ordered(itermonomials(active, A + B + degree_offset)))
    # ...
        candidate = poly_part/poly_denom + Add(*log_part) + Add(*atan_part)
        h = F - _derivation(candidate) / denom
        raw_numer = h.as_numer_denom()[0]
        # ...
            numer = ring.from_expr(raw_numer)
        # ...
        solution = solve_lin_sys(numer.coeffs(), coeff_ring, _raw=False)
```

In the instrumented `d=2` run, the first `ring.from_expr` for this term took 9.7 seconds and the solve took 2.8 seconds. The solve returned `None`. On this term alone I observed seven completed unsuccessful solves for `d=2` and six for `d=3`, each with 11,830 equations. Timings vary with load.

The two field attempts (lines 799–802) are repeated for different substitution orders (lines 539–543 and 815–816).

```python
        solution = _integrate('Q')

        if solution is None:
            solution = _integrate()
```

```python
        if retries >= 0:
            result = heurisch(f, x, mappings=mappings, rewrite=rewrite, hints=hints, retries=retries - 1, unnecessary_permutations=unnecessary_permutations)
```

For each `d` I isolated the same term in `heurisch(log(c-d)*t**2/(t+s), x, hints=[])` and simulated failure immediately after constructing `raw_numer`. For each field separately, all five orders tried with the default `retries=3` (including the call from `retries=0`) produced structurally identical `F`, derivative numerators and denominator, `raw_numer` and coefficient symbols. The orders changed the sequence of substitutions for distinct trig functions without changing the polynomial problem.

As a control, I made `heurisch_wrapper` return `None` only on the six residuals, logging each call. In separate runs the full definite integrals returned unevaluated in 7.2 seconds for `d=2` and 7.4 seconds for `d=3`. Independently, suppressing the parts branch on the original logarithm over cosine and its algebraic rewrites also produced unevaluated results. The passing `atanh` control returned a bare `Integral` from `manualintegrate`, so the partial-result retry never ran.

I stopped the longer instrumented runs at 155 seconds for `d=2` and 120 seconds for `d=3`. I did not determine the eventual answers or total running times, or time every residual separately. The observed retries are bounded.

## Related issues

**#30677, follow-up on `50e68debd2`.** I ran the identical definite integral in separate worktrees for the two revisions cited there. On the follow-up revision I observed the same six residuals, the same retry of `log(c-2)*t**2/(t+s)` with manual integration disabled, and six generators through degree five. I stopped at the first solve with 11,830 equations and 465 coefficient symbols. On the original `319ea7a618` revision, the 35-second run was still in `manualintegrate`. I could not establish that it reached this retry.

I searched the SymPy tracker for the expression, issue references, traces mentioning the partial-result retry, and slow integration reports involving `heurisch` or `manualintegrate`. I rejected the following candidates.

- **#15471, #19651 and #25746.** I traced the reported logarithmic integral, the trigonometric square-root integral and the first sine quotient respectively. In 13-second runs all three were still on the original integrand, before manual integration. Their initial searches reached five variables through degree eight, four through degree ten and three through degree seven respectively. I found no evidence of this parts expansion and retry.
- **#5212 and #8522.** On master, `integrate(cos(log(x**2))/x)` and `integrate(exp(cos(x))*sin(x), x)` returned `sin(log(x**2))/2` and `-exp(cos(x))` directly. Neither reached the manual stage. I did not test the other examples in #8522.
- **#15498 and #24025.** Their traces describe excessive monomial enumeration from a degree-200 exponential substitution and a degree-18 search in eleven variables respectively. Here enumeration finishes and the repeated cost is converting and solving the resulting equations. I did not rerun those two examples.

I did not search mpmath or the discussion archive, test every performance report, or investigate historical versions of the rejected cases.
