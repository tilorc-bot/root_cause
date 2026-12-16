`Piecewise._intervals` treats a sign test solved over one period as valid everywhere. For both `sin(x)*cos(x) >= 0` and `sin(2*x) >= 0`, it keeps the first quadrant and loses the third. All five failures follow from using the negative branch of the absolute value throughout the third quadrant.

## From the integrand to the wrong branch

Line numbers refer to SymPy `3de2294ddc`. I use `x` for either integration variable and `t` for SymPy's internal dummy.

With these nonnegative bounds, `Integral.doit` in `sympy/integrals/integrals.py` substitutes a positive dummy (749–761). It rewrites the absolute value using a real variable (794–806). The rule in `sympy/functions/elementary/complexes.py`, `Abs._eval_rewrite_as_Piecewise` (700–702), preserves the exact sign condition.

```python
if arg.is_extended_real:
    return Piecewise((arg, arg >= 0), (-arg, True))
```

For definite limits, `Integral.doit` calls `Integral._eval_integral` (807–813), which integrates each branch separately (1184–1185). Back in `doit`, line 955 evaluates the resulting pieces over the bounds.

```python
if isinstance(f, Piecewise):
    return f.piecewise_integrate(x, **eval_kwargs)
```

```python
evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)
```

I recorded the actual inputs to `Piecewise._intervals` during the checks. They were of the form `Piecewise((F, condition), (-F, True))`. For the product, `F = sin(t)**2/2`. For the double-angle form, `F = -cos(2*t)/4`. Differentiating either gives `sin(t)*cos(t)`. The conditions were still the two trigonometric tests above.

The loss occurs in `sympy/functions/elementary/piecewise.py`, `Piecewise._intervals`. Its nested `_solve_relational` takes the result of `_solve_inequality` as a successful reduction (668–690). The caller substitutes that result for the original relation (696–703). It has no integration bounds or period in this substitution.

```python
rv = _solve_inequality(r, sym)
# ...
return True, rv
```

```python
    reps[r] = s
# ...
args = [i.xreplace(reps) for i in self.args]
```

In `sympy/solvers/inequalities.py`, the nonpolynomial fallback in `_solve_inequality` (899–901) calls `rv = solve_univariate_inequality(ie, s)`. That solver documents a one-period restriction for trigonometric inequalities (482–484). It computes `period = periodicity(e, gen)` (555) and narrows its default real domain (579–582).

```python
inf, sup = domain.inf, domain.sup
if sup - inf is S.Infinity:
    domain = Interval(0, period, False, True).intersect(_domain)
    _domain = domain
```

I traced both calls at line 584. Each had period `pi` and domain `Interval.Ropen(0, pi)`. The resulting condition for the positive dummy was just `t <= pi/2`. Consequently `_intervals` returned success with `[(-oo, pi/2, F, 0), (-oo, oo, -F, 1)]`. With a plain real symbol I got `(0 <= x) & (x <= pi/2)` instead. In either case substituting `5*pi/4` gives false while the original test gives true. The dummy explains the missing lower bound but does not explain the missing repetition.

## Evidence from the five checks

In `Piecewise._eval_interval` (same file, 595–635), the first branch claims its intersection with the integration interval. The default takes all unclaimed parts, then each selected primitive contributes its endpoint difference.

```python
ok, abei = self._intervals(x)
# ...
if p[:2] == (-oo, oo):
    # all undone intervals will get this key
    for j, (a, b, i) in enumerate(done):
        if i == -1:
            done[j] = a, b, k
# ...
k = abei[i][-2]._eval_interval(x, a, b)
```

I traced the local list `done` just before summation at line 621. Here `+` means the branch with primitive `F`, and `−` means the one with `-F`.

| Failing check | Intervals actually used | Result | Correct |
| --- | --- | --- | --- |
| Original integral, `pi to 2*pi` | − on the whole interval | 0 | 1 |
| Original integral, `0 to 2*pi` | + to pi/2, then − all the way to 2*pi | 1 | 2 |
| Double-angle form, `pi to 2*pi` | − on the whole interval | 0 | 1 |
| Third quadrant | − on `[pi, 3*pi/2]` | −1/2 | 1/2 |
| Third quadrant interior | − on `[7*pi/6, 4*pi/3]` | −1/4 | 1/4 |

On the third quadrant `F` increases by 1/2 and on the fourth it decreases by 1/2. Using `-F` across both cancels the two areas. Even strictly inside the third quadrant the sign is wrong, so no endpoint jump is needed to produce the failure. Quadrants one, two and four select the right signs, which also explains the passing subintervals. The signed product bypassed this partition entirely.

I isolated the effect in two experiments on the clean tree.

* For each real-symbol integrand `f`, I formed `p = piecewise_fold(f.rewrite(Piecewise)).piecewise_integrate(x)`. Calling `p._eval_interval(x, pi, 2*pi)` gave 0. Keeping the two primitives and replacing only the first condition by `(x >= pi) & (x <= 3*pi/2)` for that interval gave 1 in both cases.
* I ran the unmodified `repro.py` with an in-memory wrapper around `_solve_inequality`. For just the two sign tests I verified that its return was `t <= pi/2` and added `| ((t >= pi) & (t <= 3*pi/2))` to that result. All 11 checks passed, including the six controls. This experiment covers the reported range through `2*pi` only.

## Related issues

I searched the local SymPy issue titles, bodies and comments for trigonometric expressions near `Abs`, square roots, sign tests and `Piecewise`, for periodicity with integration or inequality solving, for `_intervals` and `_eval_interval`, and for references to the matching issues. I reran the cases below on master, logging the inequality result and the intervals returned to the caller.

### Duplicates

These are definite integrals of absolute trigonometric functions, sometimes multiplied by another factor. Each loses the same positive branch outside the solver's first period. In the table, bounds refer to the integration variable and the numbers are symbolic results unless marked approximate.

| Issue | Experiment and evidence |
| --- | --- |
| #29072 | The same product with an unconstrained symbol on `[0, 2*pi]` gave 1 instead of 2. The trace again ended the positive branch at `pi/2`. |
| #28400 | On `[0, 2*pi]`, absolute sine and cosine at frequency 2 each gave 2, and absolute sine at frequency 3 gave `4/3`, all instead of 4. The positive intervals stopped within the first `pi` or `2*pi/3` respectively. Absolute sine at frequency 2 through `3*pi/2` gave 1 instead of 3. |
| #30319, example 1 | The frequency-2 case is identical to #28400. For `Abs(sin(3*x))` through `3*pi`, both default and `manual=True` gave `2/3` instead of 6. Both kept only `t <= pi/3`. |
| #15402 | `Abs(sin(x))` from 0 to `7*pi` gave 2 instead of 14. Only `t <= pi` used the positive branch. |
| #17791 | With that same sine partition, upper bounds 4 and `4 + 2*pi` both gave `3 + cos(4)`. The extra full turn contributes 4, so the second value should be `7 + cos(4)`. |
| #23223 | `Abs(cos(x))` on `[-pi/2, pi/2]` gave 0 instead of 2. Its positive intervals started at 0 and `3*pi/2`, missing the negative half. Including `[-pi/2, 0]` in the sign test gave 2. Absolute sine from 0 through the first four multiples of `pi` gave 2, 4, 2, 4 with just `t <= pi`. The product in the final example is the full-turn check above. |
| #21387 | `sin(x)*Abs(cos(x))` on `[-pi, pi]` gave 1. The same missing cosine interval broke odd symmetry. Restoring it in the sign test gave 0. |
| #25052 and #27379 | `Abs(cos(x))` on `[-pi/2, 0]` gave −1 instead of 1, as did #27379's `sqrt(cos(x)**2)`. With a negative dummy the one-period cosine test reduced to false, leaving only `-sin(t)` as primitive. Including the missing interval gave 1 for the absolute value. |
| #25066 | The negative dummy likewise gave false for cosine on `[-1, 0]` and sine on `[-2*pi, 0]`. I got `-sin(1)` and 0 instead of `sin(1)` and 4. The positive full turn of absolute sine gave 4. |
| #27050 | I made the reported sine substitution and simplified, obtaining `sqrt(cos(u)**2)*cos(u)/(1 + sin(u)**2)`. Integration on `[-pi/2, pi/2]` gave 0 after simplification. The trace showed the same omission as #23223. Evaluating the captured positive branch alone over the bounds, where cosine is nonnegative, gave approximately 1.30129028456857, matching `pi*(sqrt(2) - 1)`. |

### Same cause, different reports

* **#20755, two expectations.** For `U = stats.Uniform('U', -1, 1)`, both `stats.E(Abs(cos(U)))` and `stats.E(Abs(1/cos(U)))` gave 0. Here the density adds an outer piecewise function. The inner `Piecewise._eval_integral` calls the same `_intervals` at line 451, losing the positive cosine branch on `[-1, 0)` before the outer limits are applied. Adding `[-pi/2, 0]` to the cosine condition alone gave approximately 0.841471 and 1.226191, matching `sin(1)` and `atanh(sin(1))`. This is a nested integration path and the issue also reports exceptions.
* **#26068.** Integrating `sqrt(Abs(cos(2*x)))` on `[0, 2*pi]` left a sum of integrals. The positive cosine pieces ended at `pi`, so the last integral used `sqrt(-cos(2*x))` all the way from `pi` to `2*pi`. The sum evaluated to about `3.59 + 1.2*I`. Supplying the sign intervals for both periods in memory left only `[5*pi/4, 7*pi/4]` under the negative branch in the second period. I also reproduced the spurious default pieces on `[-10, 0]` and `[pi, 10]` in the comment. The symptom here is a complex value from an invalid split under a square root.
* **#31275, V83.** This challenges a test of the general interval routine, including explicit piecewise functions with no absolute value. I ran `Piecewise((-cos(x), sin(x) >= 0), (cos(x), True))._intervals(x)` and got success with just `[0, pi]` for the first branch and the unrestricted default. Integrating that function on `[2*pi, 5*pi/2]` gave 1 instead of −1. Integrating the indicator of `sin(x) >= 0` on `[0, 4*pi]` gave `pi` instead of `2*pi`. Both miss the same translated interval.

### Candidates excluded

* **#2354 and #13749** also report zero over a full turn. I got `2*pi/sqrt(3)` for `1/(2 + cos(x))` on master without a piecewise partition. **#18527** concerns an absolute value introduced in a manual antiderivative. My run returned `atan(sin(x)/2)/2` with no such branch. **#23025** discusses numerical precision for the passing `[0, 4]` case of #17791.
* **#16046**, linked from #18384. I got 0 for the full turn of `exp(exp(I*x))`, with primitive `-I*Ei(exp(I*x))` and no call to `Piecewise._intervals`. A later comment quotes the very input of #18384 but reports an unevaluated integral. I reproduced today's wrong zero for that input, with no evidence that the historical non-evaluation came from a bad interval partition.
* **#14052** concerns the default expression itself being overwritten. I got the correct default `cos(x)` and 4 for absolute sine over `[0, 2*pi]`. **#25052's later sine-squared example** has no periodic sign condition and the discussion isolates a Meijer G sign issue in #25123. **#25949** likewise involves a hyperbolic integrand with no periodic sign test. **#31760** concerns a jump at a pole inside `erf`.
* **#14858** with unrestricted radial bound and **#15730** with the absolute half-angle sum and unrestricted variable stayed unevaluated in my runs. **#30163** asks for a primitive of a radical with a symbolic coefficient. **#19738** reports a hang computing an indefinite integral of a radical. **#27234** and the symbolic phase case in **#23223** returned unsuccessful interval reductions and unevaluated integrals on master. None demonstrated the successful but incomplete partition here.
* **#20449** uses a floating-point maximum over a single full period. My run with the evaluated coefficients timed out after 10 seconds, so I could not attribute the reported zero to lost periods. **#27283** raised `NoConvergence` before returning a partition.
* **#20872's tangent example** and the tangent expectation in **#20755** raised a comparison error involving `zoo`. The tangent sign split is correct on `[-1, 1]`. I traced the expectation exception to substituting the pole `pi/2` into the condition in `Piecewise._eval_integral` at line 496. I found no evidence tying the secant or cosecant exceptions to lost periods. The inverse cotangent condition is nonperiodic.
* **#18346, #19997 and #27573** concern `solveset` returning just one period. I verified this with `sin(x) > 0` and `sin(x) < cos(x)` over the reals. **#31286 I3** also loses periods, but the finite-domain call intersects a one-period answer with the requested set in `inequalities.py` 518–523. I got the empty set for positive sine on `[2*pi, 3*pi]` and negative cosine on `[-pi, 0]`. These callers share the documented solver restriction. The faulty substitution in `Piecewise._intervals` is absent from all four. **#9642, #9721 and #10033** concern direct solver results, including incorrect ranges or endpoints within a period. The current positive tangent and cosine sets match their first periods. **#20101 and #21858** raised `NotImplementedError` from converting periodic conditions to sets, explicitly declining that conversion.
* **#21166** has an absolute value of the integration variable itself, with a single sign change. **#24127** concerns derivatives and limits at a piecewise boundary. **#31281 C1 and C1b** involve symbolic limits or parameter-dependent ordering of pieces, without periodic conditions.

### Scope

I checked the listed examples on the supplied master, without bisecting history or testing releases. I did not test arbitrary symbolic frequencies, prove anything about all periodic inequalities, or investigate every other item of the multi-example reports. The search covered text in SymPy issues, including closed ones. I did not search mpmath, pull requests, discussions, external links or image attachments, or systematically enumerate integrands that become periodic sign tests only after transformations.
