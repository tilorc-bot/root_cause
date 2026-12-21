# A rule derived for positive x is reused for log(x)

All four failures come from `IntegrationSolver.solve` in `sympy/integrals/manualintegrate.py`. It gives the same cache key to a subintegral in a positive variable and one in an unrestricted dummy. The first summand supplies a rule in which SymPy has already simplified `sqrt((x + 1)**2)` to `x + 1`. Reusing that rule in the second summand loses a sign when `log(x) + 1 < 0`.

## How the rule travels between summands

Line numbers refer to master `3de2294ddc`. Write
\(g_s(t) = t/\sqrt{t^2+2st+s^2}\). The integrand is
\(g_s(x)+g_s(\log x)/x\), with \(s=1\) in the issue and \(s=2\) in the shifted checks.

Both entry points send the entire sum to one solver. In `sympy/integrals/integrals.py`, `Integral._eval_integral` calls `result = manualintegrate(f, x)` under `if manual:` (1161–1165). In `manualintegrate.py`, `manualintegrate` calls `result = integral_steps(f, var).eval()` (4122), and `integral_steps` executes `return IntegrationSolver(**options).solve(integrand, symbol)` (4070). The cache lives for that call.

1. `add_rule` (1705–1706) iterates `for g in integrand.as_ordered_terms():` and requests `results.append((yield IntegralInfo(g, symbol)))`. The first summand requested was \(g_s(x)\).
2. For the logarithmic term, `substitution_rule` creates `u_var = Dummy("u")` (3621) and requests `subrule = yield IntegralInfo(substituted, u_var)` (3634). Here \(u=\log x\) absorbs the factor \(1/x\), leaving \(g_s(u)\). The dummy has no positivity assumption. `IntegrationSolver.run_generator` sends each request back to the same solver via `response = self.solve(request.integrand, request.symbol)` (3911).
3. Both requests have key \(g_s(z)\). The module defines `_cache_dummy = Dummy("z")` (3747). These are the relevant lines of `IntegrationSolver.solve` (3854–3858, 3879–3887, comments omitted).

```python
cachekey = integrand.xreplace({symbol: _cache_dummy})
if cachekey in self._solved:
    return _rule_xreplace(self._solved[cachekey], {_cache_dummy: symbol})
# ...
result = self._strategy(IntegralInfo(integrand, symbol))
if not self._starved:
    self._solved[cachekey] = _rule_xreplace(result, {symbol: _cache_dummy})
```

The strategy saw the original positive symbol. The key retains the expanded quadratic, which looks identical after renaming either variable. The stored **rule** contains a completed square that has already simplified. `_rule_xreplace` walks the rule's slots and applies `return rule.xreplace(rule_map)` to each SymPy expression (3787–3792). Renaming the simplified reciprocal twice cannot recover the square root.

## Where the sign enters

In `sqrt_quadratic_rule`, the inner `sqrt_quadratic_denom_rule` (2914–2933) splits the numerator as \(t=(2t+2s)/2-s\). The first part integrates to the radical. For the second it calls

```python
constant_step = yield from inverse_trig_rule(IntegralInfo(1/denom, x), degenerate=False)
```

In `inverse_trig_rule` (1669–1675), the completed square has \(h=-s, k=0, c=1\). The rule returned is

```python
square_step = NestedPowRule(1/sqrt(c*(symbol-h)**2), symbol, symbol-h, S.NegativeOne)
```

For positive \(x\), the first argument evaluates to \(1/(x+s)\) at construction. For unrestricted \(u\) it would be \(1/\sqrt{(u+s)^2}\). This difference determines the multiplier in `NestedPowRule.eval` (259–262).

```python
m = self.base * self.integrand
return Piecewise((m / (self.exp + 1), Ne(self.exp, -1)),
                 (m * log(self.base), True))
```

Here the exponent is −1. The reused rule gives \(m=1\). With a fresh rule, after `URule.eval` executes `return result.subs(self.u_var, self.u_func)` (312), the multiplier is \((\log x+s)/|\log x+s|\).

For \(x>0\) put \(v=\log x+s\). Away from \(v=0\), the returned second term is \(|v|-s\log v\). Differentiating it along the real interval and subtracting \(g_s(\log x)/x\) gives

\[
F'(x)-f(x)=\frac{s}{x}\left(\frac{1}{|v|}-\frac{1}{v}\right).
\]

The first summand contributes no error. This accounts for both methods at 0.1 (15.35408328), `manualintegrate` at \(e^{-2}\) with \(s=1\) (\(2e^2\)), and `shift 2 at 0.1` (132.19421884). The same reuse is harmless at 0.5 for \(s=1\) and 0.25 for \(s=2\), where \(v>0\).

## Experiments

- I wrapped `IntegrationSolver.solve` on master to log each key, the original and requesting symbols, and the rule on a hit. Across the 11 recorded checks there were 39 calls and nine hits. Each sum had one hit. Seven went from `x.is_positive == True` to `u.is_positive is None`. In the two unrestricted controls the first rule still contained the radical. Neither summand alone had a hit.
- I isolated the subproblem by calling `solver.solve(g(x), x)` for positive `x`, then `solver.solve(g(u), u)` for a plain dummy, with \(g=g_1\). I compared the latter with `IntegrationSolver().solve(g(u), u)`. In `r.substep.substeps[1].substep` the cached rule stored `1/(_u + 1)` and the fresh rule stored `1/sqrt((_u + 1)**2)`. At \(u=-2\), `(r.eval().diff(u) - g(u)).subs(u, -2)` gave exactly 2 and 0 respectively. The error is present before back-substitution.
- In a second run I removed the matching entry from `_solved` only when a plain dummy would reuse a rule computed for a positive symbol. This affected seven lookups. I left loop detection, the integration rules and all other lookups alone. All 11 checks passed.
- I ran the unchanged `repro.py` with each of two detached worktrees first on `PYTHONPATH`. All 11 passed on `836d8879a1`. Its child `834bd8e4a5`, which introduced solved-rule memoization in PR #30311, produced the same four failures as master.

I checked real positive evaluation points away from the singularity. I did not test complex paths, systematically vary symbol assumptions or examine every rule that can enter this cache.

## Related issues

I found no other issue with evidence of the same cause. I searched SymPy issue titles, bodies and comments for the issue and PR numbers, `_cache_dummy`, `_solved`, `_rule_xreplace`, `NestedPowRule`, the expanded logarithmic square, and cache or memoization terms together with manual integration. I also screened integration issues and comments updated since the September 2026 merge for manual integration and sign assumptions. The review comment in #30311 discusses this risk, but that item is a pull request.

I counted `_solved` hits on master for the following examples. Where there were hits, I repeated the calculation discarding every matching entry before lookup.

| Issue and example | Why I excluded it |
| --- | --- |
| #31287 M2 and M3 | M2's `1/sqrt(a + x**2)` with real `a` gave `zoo` at \(a=0, x=-0.3\) in one solver call with no hit. M3's `log(1/x)/x**2` still gave a derivative error of about \(-69.81i\) at −0.3 without its one hit. Its reciprocal substitution triggers the separate logarithm rewrite in `URule.eval`. |
| #30438, #30441, #30443 and #30599 | With the reported parameter substitutions, #30438 gave a derivative error of −2 and #30599 gave `zoo`, both without a hit. Removing the one hit in each of #30441 and #30443 left the derivative error of −1/256 and the zero primitive respectively unchanged. |
| #30442, #30447 and #30448 | The first two reported definite integrals gave 0 and about −3.5534 without hits. #30448 cites #30311, but its exponential integral still gave 0 at \(a=1,b=0\) after all three hits were suppressed. |
| #31029 and #28945 | The logarithmic radical remained unevaluated and the fractional radical returned a closed form. Neither used a cached result. |
| #20982, #30319 example 5 and #30685 | Manual integration gave zero derivative error at −2 for the first report and the first radical in example 5, and the correct \(6+15\pi/8\) for the cubic in #30685. All three ran without hits. |
| #29792, #30236, #30842, #31760 and #23566 | The reported radical product, first quadratic example, logarithmic quotient, Gaussian integral and explicit Meijer G example respectively ran without calling `IntegrationSolver.solve`. |
| #17427 | Five successive calls on `exp(x)*sin(x)` returned `CyclicPartsRule` each time, also with reuse suppressed. The reported change across calls predates this per-call cache. |

Other candidates screened from their descriptions were #10450 (global cache thread safety), #24518 (performance across interrupted calls), #30087 and #30223 (solver design proposals), #30677 and #30869 (a hang, with the cache write visible as traceback context in #30677), and #30974 (growing substitution coefficients). None documents a rule reused under weaker assumptions. #6746 and #12251 concern exceptional parameter values in powers, #21559 concerns assumptions on a bound, and #11152 compares primitives differing by a constant. Those reports also predate solved-rule memoization.

I did not run the hangs, repeat every example in the multi-part reports, or search mpmath, discussions or unmirrored review threads. The search cannot exclude examples described without the terms above.
