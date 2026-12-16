# SymPy #27379

`Piecewise._intervals` treats the solution of a periodic inequality on one period as the complete set of points where a branch applies. For all five failures, SymPy tests `cos(x) >= 0` only on `[0, 2*pi)`, loses the positive cosine branch to the left of zero and evaluates the entire integral with the primitive `-sin(x)`.

## Where the sign is lost

Line numbers refer to SymPy `3de2294ddce7`. In `sympy/integrals/integrals.py`, `Integral.doit` uses the signs of the endpoints to choose a dummy variable (751–752, 761).

```python
elif all(i.is_nonpositive for i in l) and not x.is_nonpositive:
    d = Dummy(negative=True)
# ...
did = self.xreplace(reps).doit(**hints)
```

I traced calls and returns with `sys.setprofile`. For both reported inputs the recursive integral contained `Abs(cos(d))`. Substituting the real, negative dummy into `sqrt(cos(x)**2)` had already reduced it to this form. Lines 799–801 rewrite the integrand with a real placeholder. In `sympy/functions/elementary/complexes.py`, `Abs._eval_rewrite_as_Piecewise` (701–702) gives the correct sign test.

```python
if arg.is_extended_real:
    return Piecewise((arg, arg >= 0), (-arg, True))
```

For definite limits, `Integral._eval_integral` calls `return f.piecewise_integrate(x, **eval_kwargs)` (integrals.py, 1185). The result in the trace was
`Piecewise((sin(d), cos(d) >= 0), (-sin(d), True))`. These are correct primitives on their respective branches. `Integral.doit` evaluates them at line 955.

```python
evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)
```

In `sympy/functions/elementary/piecewise.py`, `Piecewise._eval_interval` calls `ok, abei = self._intervals(x)` (595). The limits are absent from that call. In `_intervals`, the local `_solve_relational` calls `rv = _solve_inequality(r, sym)` (668). For cosine, the polynomial attempts fail and `sympy/solvers/inequalities.py` line 901 runs `rv = solve_univariate_inequality(ie, s)` with the default real domain.

`solve_univariate_inequality` documents its restriction to a periodic interval (482–484). The decisive lines are 555, 579–582 and 746.

```python
period = periodicity(e, gen)
# ...
inf, sup = domain.inf, domain.sup
if sup - inf is S.Infinity:
    domain = Interval(0, period, False, True).intersect(_domain)
    _domain = domain
# ...
return rv if not relational else rv.as_relational(_gen)
```

I observed `period = 2*pi` and `solvify` returning both zeros in that domain, `pi/2` and `3*pi/2`. The `solve(cos(x), x)` control checks those representatives modulo the period. The branch decision in this integral goes through the inequality solver. Calling `solve_univariate_inequality(cos(d) >= 0, d, relational=False)` gave `[0, pi/2] ∪ [3*pi/2, 2*pi)`. Calling `.as_relational(d)` on this set gave `False` because neither interval can contain a negative `d`. That is also the exact value returned to `_intervals`. It contradicts the original condition at, for example, `d = -pi/3`.

`_intervals` substitutes the answer unconditionally, discards the first branch and retains the default (700–710, 797–801).

```python
    reps[r] = s
# ...
args = [i.xreplace(reps) for i in self.args]
# ...
for i, (expr, cond) in enumerate(args):
    if cond is S.false:
        continue
# ...
if default is not None:
    int_expr.append(
        (S.NegativeInfinity, S.Infinity, default, idefault))
```

The trace showed `(True, [(-oo, oo, -sin(d), 1)])`. In `_eval_interval` the default covers every unassigned segment (603–618), so line 629, `k = abei[i][-2]._eval_interval(x, a, b)`, computes `sin(a) - sin(b)` throughout.

## Checks and experiments

| Integrand in repro.py | Bounds | Observed | Correct |
|---|---|---|---|
| Both reported forms | `-pi/2` to `0` | `-1` | `1` |
| `Abs(cos(x))` | `-pi/3` to `-pi/6` | `(1-sqrt(3))/2` | `(sqrt(3)-1)/2` |
| `sqrt(cos(x)**2)` | `-pi/6` to `0` | `-1/2` | `1/2` |
| `Abs(cos(x))` | `-pi` to `0` | `0` | `2` |

Cosine is nonnegative on the first three ranges. In the last row each half contributes 1, but using the default on both halves cancels them. This also explains why the adjacent left control passes. On `[-pi, -pi/2]` the default is correct. The reflected controls lie inside the period the solver examined. Plain and negated cosine bypass the sign test.

* I evaluated the traced piecewise primitive directly with `F._eval_interval(t, -pi/2, 0)` for a symbol declared only real. It still gave `-1`. Here `F._intervals(t)` retains both nonnegative intervals but neither covers the interior of the requested range. The negative assumption turns the truncated condition into a Boolean, but the failure also occurs without that assumption.
* I temporarily wrapped `_solve_inequality` in memory, calling the original and substituting only the answer to `cos(d) >= 0` with `d >= -pi/2`. The two conditions agree everywhere within the checks' combined range `[-pi, pi/2]`. All 11 checks passed with the original integrands, primitives and endpoint evaluation. After restoring the function the reported integral gave `-1` again. This experiment uses a range-specific identity.
* In a fresh process I changed only the search interval on line 581 of inequalities.py to `[-period, period)`. All 11 checks passed without supplying any branch answer. With the smaller experimental interval `[-pi, pi/2)`, the solver returned the single relation `-pi/2 <= d` for negative `d`. The separate symbol-on-the-left check at piecewise.py lines 671–674 rejected that orientation and the integrals stayed unevaluated. That check does not cause the original wrong values, where the solver returned a Boolean.
* I traced master only. I verified the two public results on 1.12.1 during triage. I did not trace that release, test the Live Shell, or investigate general symbolic endpoints or complex paths.

## Related issues

I searched the local SymPy issue titles, bodies and comments for combinations of integration, periodicity, trigonometric functions, absolute values, square roots, Piecewise, inequality solving and `_intervals`. I followed issue references and checked the examples below on master. I logged `_solve_inequality` and `Piecewise._intervals` so that a coincidentally wrong sign or zero would not by itself count as evidence.

### Duplicate reports

These are definite integrals of absolute trigonometric expressions. All use the same branch selection and lose the contribution from a region outside the solver's first period. I grouped them together even when the omitted region lies to the right of that period. To test the effect independently, in a separate process I varied only the interval at inequalities.py line 581, using the integration range, open at the right end, for selected examples below. This was a diagnostic experiment. An endpoint's inclusion does not change these integrals.

| Issue | What I ran and observed |
|---|---|
| #25052 | The exact `Abs(cos(x))` input and bounds from #27379 gave `-1` with only the default primitive. Its comment using `F._eval_interval` matches the direct experiment above. |
| #25066 | On `[-1,0]` absolute cosine gave `-sin(1)` instead of `sin(1)`. On `[-2*pi,0]` absolute sine gave 0 instead of 4. Both sign tests became false. Searching the negative period for sine restored 4. A collaborator closed this as a duplicate of #25052. |
| #23223 | Absolute cosine on `[-pi/2,pi/2]` gave 0. The first branch covered only the right half. Searching that range gave 2. Absolute sine on `[0,j*pi]` for `j=1,2,3,4` gave 2, 4, 2, 4 instead of `2*j`. The product in the last comment has the same bounds as #29072. |
| #21387 | `Abs(cos(t))*sin(t)` on `[-pi,pi]` gave 1. The default primitive `-sin(t)**2/2` was used throughout the negative half. Searching the full range restored 0, as required by odd symmetry. |
| #27050 | I made the reported substitution and integrated `sqrt(cos(u)**2)*cos(u)/(1+sin(u)**2)` over `[-pi/2,pi/2]`. The cosine test omitted the left half and the result simplified to 0. Searching the requested range gave approximately 1.30129028456857. This agrees with integrating `2/(1+sin(u)**2)-1` via `tan(u)`, giving `(sqrt(2)-1)*pi`. |
| #15402 and #17791 | For `Abs(sin(x))` the nonnegative branch ended at `pi`. I got 2 up to `7*pi` and `3+cos(4)` up to `4+2*pi`, both starting at 0. Each half period of sine contributes 2 in absolute value. The correct results are 14 and `7+cos(4)`. The second report undercounts the increase by 2. Searching to `4+2*pi` gave `7+cos(4)`. |
| #18384 and #29072 | For `Abs(sin(x)*cos(x))` the test reduced to `x <= pi/2` for positive `x`. I got 0 on `[pi,2*pi]`, `-1/2` on `[pi,3*pi/2]` and 1 on `[0,2*pi]`. Each quarter turn contributes `1/2` since the integrand is `Abs(sin(2*x))/2`. Searching the requested ranges restored 1 and 2 for the two longer integrals. |
| #28400 and #30319 item 1 | For `Abs(sin(k*x))` the first branch ended at `pi/k`. On `[0,2*pi]` I got 2 and `4/3` for `k=2,3`. Searching both full ranges gave 4 each. At `k=3` over `[0,3*pi]` I got `2/3` instead of 6. I checked the first lobe separately, which gives `2/k`, and there are nine lobes in that last case. The #28400 variants with `Abs(cos(2*x))` up to `2*pi` and `Abs(sin(2*x))` up to `3*pi/2` gave 2 and 1 instead of 4 and 3. |

The modified search for the longest sine cases (`7*pi` and `sin(3*x)` to `3*pi`) exceeded my five-second limit per case. For these I verified the original partition and the area per lobe.

### Other effects of the same restriction

* **#31275 V83** tests the internal partition directly. I got `(True, [(0, pi, -cos(x), 0), (-oo, oo, cos(x), 1)])` for the stated piecewise expression. Integrating it from `2*pi` to `5*pi/2` gave 1, and integrating the indicator of `sin(x) >= 0` from 0 to `4*pi` gave `pi`. Varying the search bounds as above gave `-1` and `2*pi`. The report concerns the general contract of `_intervals`, including explicit Piecewise inputs.
* **#10006, comment 1843359121** concerns an indefinite integral. Running `integrate(Abs(sin(x)), x)` for real `x` produced a final branch `cos(x)+4` for all `x > pi`. Its derivative at `5*pi/2` is `-1` instead of 1. Here `Piecewise._eval_integral` calls the same `_intervals` at line 451 and builds a global primitive from the incomplete partition.
* **#20755** concerns expectations. With `U = stats.Uniform('U', -1, 1)`, `stats.E(Abs(cos(U)))` and `stats.E(Abs(1/cos(U)))` both gave 0. The nested integration passed the same truncated cosine condition to `_intervals`. Including the missing negative half in the condition gave `sin(1)` and `log((1+sin(1))/(1-sin(1)))/2`, respectively, the integrals of cosine and secant from 0 to 1.
* **#26068** reports a spurious complex contribution. Integrating `sqrt(Abs(cos(2*x)))` on `[0,2*pi]` left an integral of `sqrt(-cos(2*x))` over all of `[pi,2*pi]`. The returned condition ended at `pi`. Searching the requested interval restricted that negative branch in the second period to `[5*pi/4,7*pi/4]`. This is a wrong symbolic decomposition even before numerical evaluation.

The following reports expose the limited solution set itself. I counted a solver example only where the same restriction at inequalities.py line 581 loses solutions on the caller’s requested domain. These are separate solver reports because they involve no integration and ask for the solution set on the specified domain. In `sympy/solvers/solveset.py`, `_solveset` (1328–1335) directly returns the result of `solve_univariate_inequality` for these relations. I ran the following `solveset` queries over `S.Reals` and varied only line 581 of inequalities.py to search `[-period, 5*period)`. Each previously omitted witness then appeared in the returned set. That experiment still covers only finitely many periods.

| Issue and query | Result on master | Missing witness |
|---|---|---|
| #18346 and #27573, `sin(x) > 0` | `(0, pi)` | `5*pi/2` |
| #10140, `cos(x) < 0` | `(pi/2, 3*pi/2)` | `-pi` |
| #13290, `cos(x) < 1/2` | `(pi/3, 5*pi/3)` | `-pi` |
| #19997, `sin(x) < cos(x)` | `[0, pi/4) ∪ (5*pi/4, 2*pi)` | `-pi/2` |
| #10033 comment 362829395, `sin(x) <= 0` | `{0} ∪ [pi, 2*pi)` | `-pi/2` |
| #20745 comment 758130795, `cos(x) > 0` | `[0, pi/2) ∪ (3*pi/2, 2*pi)` | `-pi/3` |

For **#31286 I3** I traced the extra recursion at inequalities.py lines 518–523. It intersects the one-period result with the requested finite domain. Both `solveset` and `solve_univariate_inequality` returned the empty set for `sin(x) > 0` on `[2*pi,3*pi]` and `cos(x) < 0` on `[-pi,0]`. The wider diagnostic search gave `(2*pi,3*pi)` and `[-pi,-pi/2)` in the latter solver. On `[0,4*pi]` it also restored the missing second positive sine interval.

### Candidates excluded

* #14052 describes an overwritten default within one period. I got the correct default `cos(x)` and integral 4 over `[0,2*pi]`. #25656 has contradictory linear bounds, as the member explains there.
* #16046 gave 0 for `exp(exp(I*x))` without any `_intervals` call. Its comment quoting #18384 reports an unevaluated integral. #25123 and the additional squared-sine example in #25052 concern Meijer G expansion.
* #20449's rounded Max example gave approximately 1.767546394 with both switches inside one period. #14858 left the integral with symbolic radial limit unevaluated. #27234 and the free phase example in #23223 failed to solve the condition and returned unevaluated integrals.
* #20872's tangent example and the pole exceptions in #20755 differ. I traced the tangent exception to substitution at a pole in `Piecewise._eval_integral` line 496. The acot example stayed unevaluated. #21858's differentiated Piecewise raised an explicit periodic `as_set` error, also reported in #20101.
* #9642 and #9721 reported unbounded intervals that include points of the wrong sign within the first period. Today's tangent and cosine results are properly bounded there. #10047's `sin(x) < 2` now gives all reals. I excluded #10033's endpoint complaint, #13290's Boolean equality example and #20745's original `None` from a subset query. They concern different operations. #14566 discusses possible representations.
* #22935 and #13207 concern the period computed. Here the period of cosine is correct. #31699 loses a root within one period when solving an equation for an auxiliary variable. #29850 concerns the sign of a numeric expression, #24127 limits and derivatives, and #23025 documentation of quadrature.

I screened text from the SymPy issue archive, including comments. I did not search mpmath, discussions, attachments or pull request implementations. I did not check every historical symptom or every variant in the longer reports. I did not run the full SymPy test suite.
