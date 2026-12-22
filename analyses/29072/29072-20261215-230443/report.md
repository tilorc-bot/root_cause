`Piecewise._intervals` treats a sign condition solved over one period as valid over the entire integration range. For `Abs(sin(x)*cos(x))` it misses the positive product in the third quadrant. SymPy integrates the negative of the product there, losing exactly 1 from the result. This accounts for all five failures, including the double-angle form.

## Where the interval disappears

I traced `integrate` on master `3de2294ddc` with `sys.settrace`, recording the branch primitives, the inequality solver's domain and roots, and the intervals and contributions in `Piecewise._eval_interval`. Below, `t` denotes the positive dummy that `Integral.doit` uses for the nonnegative bounds in these checks (`sympy/integrals/integrals.py` lines 749–761).

For finite real bounds, `Integral.doit` rewrites the absolute value using a real variable (lines 794–801). The definite case goes through `Integral._eval_integral` (lines 807–813 and 1184–1185), then `Integral.doit` evaluates the pieces at line 955. These are the relevant excerpts in call order.

```python
function = (function.xreplace({xab[0]: xr})
    .rewrite(Piecewise).xreplace({xr: xab[0]}))
# ...
if isinstance(f, Piecewise):
    return f.piecewise_integrate(x, **eval_kwargs)
# ...
evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)
```

The trace showed `Piecewise((F, sin(t)*cos(t) >= 0), (-F, True))` with `F = sin(t)**2/2`. The two derivatives are the correct signed products. The condition still selects `F` at `5*pi/4`, where the product is `1/2`.

In `sympy/functions/elementary/piecewise.py`, `Piecewise._eval_interval` calls `_intervals` with just the symbol (line 595). Inside `_intervals`, the local `_solve_relational` calls the inequality solver and the returned condition replaces the original (lines 668, 690, 696–703).

```python
rv = _solve_inequality(r, sym)
# ...
return True, rv
# ...
reps[r] = s
# ...
args = [i.xreplace(reps) for i in self.args]
```

In `sympy/solvers/inequalities.py`, `_solve_inequality` falls back to `rv = solve_univariate_inequality(ie, s)` (line 901), with the default domain `S.Reals`. The latter documents its one-period restriction at lines 482–484 and applies it **before** calling `solvify` (lines 555, 579–582, 591).

```python
period = periodicity(e, gen)
# ...
if sup - inf is S.Infinity:
    domain = Interval(0, period, False, True).intersect(_domain)
    _domain = domain
# ...
solns = solvify(e, gen, domain)
```

For both `sin(t)*cos(t) >= 0` and `sin(2*t) >= 0`, I saw period `pi`, domain `[0, pi)` and roots `[0, pi/2]`. Those roots exhaust that domain. With positive `t`, the solver returned `t <= pi/2`, false at `5*pi/4`. The loss occurs when `_intervals` accepts this restricted answer as exhaustive. It returned success with `[(-oo, pi/2, F, 0), (-oo, oo, -F, 1)]` for the product.

Back in `_eval_interval` (lines 603–634), the first interval is clipped to the bounds, and the default takes all unassigned spans. The method sums endpoint differences for the selected branches.

```python
done = [(lo, hi, -1)]
# ...
if p[:2] == (-oo, oo):
    # all undone intervals will get this key
    for j, (a, b, i) in enumerate(done):
        if i == -1:
            done[j] = a, b, k
# ...
done[j: j + 1] = _clip(p, (a, b), k)
# ...
k = abei[i][-2]._eval_interval(x, a, b)
# ...
sum += k
```

## Checking the explanation

For `reported full interval`, the trace showed `done = [(0, pi/2, 0), (pi/2, 2*pi, 1)]`. Each span contributed `1/2`. For `third quadrant` the sole span was `(pi, 3*pi/2, 1)`, giving `-1/2`. In `double angle form`, `F = -cos(2*t)/4` has the same increments as `sin(t)**2/2` and the trace showed the same two spans as for the full product.

As a controlled experiment I wrapped `_solve_inequality` in memory. Only for those two nonnegativity tests I returned `(t <= pi/2) | ((pi <= t) & (t <= 3*pi/2))`, which adds the missing span on the tested domain. Isolated zeros make no contribution. I ran the unchanged `repro.py` with this wrapper and all eight checks passed.

| Check | Original | With that span |
|---|---:|---:|
| reported full interval | 1 | 2 |
| first three quadrants | 1/2 | 3/2 |
| third quadrant | −1/2 | 1/2 |
| second half | 0 | 1 |
| double angle form | 1 | 2 |

`first quadrant` and `first two quadrants` end before any positive span is lost. For `separate absolute values`, the trace showed two separate sign tests with period `2*pi` each. Their ranges covered the requested interval up to endpoints, producing four contributions of `1/2`.

## Related issues

I searched SymPy issue titles, bodies and comments for references to these reports, combinations of integration, periodicity, `Piecewise`, `Abs`, `sign`, `Max` and trigonometric functions, and explicit sign tests. I counted cases where `Piecewise._intervals` uses a one-period answer outside its range. I reran the examples on master and logged the inequalities. For the definite integrals below I also tested the indicated sign spans in memory, either as above or by supplying the corresponding interval tuples to the caller of `_intervals`. Arrows show the original and experimental results.

| Issue | Evidence |
|---|---|
| #18384 | With a real symbol, `Integral(abs(sin(x)*cos(x)), ...).doit()` gave `0 → 1` on `[pi, 2*pi]` and `-1/2 → 1/2` in quadrant three. Same `t <= pi/2` test. |
| #23223 | Comment 2351794126 is the full product here with real `x`, `1 → 2`. For `Abs(cos(x))` on `[-pi/2, pi/2]`, the solver omitted the negative half, `0 → 2`. For `Abs(sin(x))` from zero to `pi, 2*pi, 3*pi, 4*pi` I got `2, 4, 2, 4`. Restoring the positive sine span starting at `2*pi` gave `6, 8` for the last two. |
| #15402 and #17791 | `Abs(sin(x))` from zero used only `t <= pi`. Restoring positive spans `[2*k*pi, (2*k+1)*pi]` gave `2 → 14` up to `7*pi` and `3+cos(4) → 7+cos(4)` up to `4+2*pi`. The latter adds a full `2*pi` of area 4 to the correctly computed integral up to 4. The report's proposed `5+cos(4)` is too small. |
| #28400 and #30319 example 1 | For `Abs(sin(2*x))` up to `2*pi` both reports give the same test, `2 → 4`. Up to `3*pi/2` I got `1 → 3`. For `Abs(sin(3*x))` the test stopped at `pi/3`, giving `4/3 → 4` up to `2*pi` and `2/3 → 6` up to `3*pi` with the positive spans repeated every `2*pi/3`. For #28400's `Abs(cos(2*x))` up to `2*pi`, repeating the cosine spans every `pi` gave `2 → 4`. |
| #25052 and #27379 | `integrate(Abs(cos(x)), (x, -pi/2, 0))` and #27379's `sqrt(cos(x)**2)` variant both gave `-1 → 1`. With a negative dummy the one-period cosine condition became `False`, leaving only the default. Cosine is positive throughout the interior. |
| #25066 | Same `False` for both negative ranges. Restoring the positive cosine span on `[-1, 0]` gave `-sin(1) → sin(1)`. Restoring the positive sine span `[-2*pi, -pi]` gave `0 → 4` on `[-2*pi, 0]`. |
| #21387 | `Abs(cos(x))*sin(x)` on `[-pi, pi]` gave `1 → 0` when the cosine condition included `[-pi/2, 0]`. The integral vanishes by oddness. |
| #26068 | `integrate(sqrt(Abs(cos(2*x))), ...)` assigned `sqrt(-cos(2*x))` to all of `[pi, 2*pi]`, and on `[-10, 10]` to both outer spans beyond `[0, pi]`. Repeating the positive cosine spans on the first example left the negative branch only on `[pi/4, 3*pi/4]` and `[5*pi/4, 7*pi/4]`. I checked the symbolic split, without evaluating the resulting integrals numerically. |
| #31275 V83 | I reproduced the successful `_intervals(x)` result with just `[0, pi]` for `sin(x) >= 0` and a default. Restoring the next positive span gave `pi → 2*pi` for the indicator on `[0, 4*pi]` and `1 → -1` for `Piecewise((-cos(x), sin(x)>=0), (cos(x), True))` on `[2*pi, 5*pi/2]`. |

Two other paths use the same `ok, abei = self._intervals(x)` in `Piecewise._eval_integral` (line 451). I confirmed that call in the stack in each case.

- **#10006, comment 1843359121**, and the indefinite examples in **#21387 and #23223**. With real `x` I differentiated the returned primitives. For `Abs(sin(x))` at `9*pi/4` and `Abs(cos(x))` at `-pi/4`, the derivatives were `-sqrt(2)/2` instead of `sqrt(2)/2`. For `Abs(cos(x))*sin(x)` at `-pi/4` the derivative was `1/2` instead of `-1/2`. In each case the sign ranges were confined to the first period.
- **#20755**. For `U = stats.Uniform('U', -1, 1)`, `stats.E(Abs(cos(U)))` and `stats.E(Abs(1/cos(U)))` both returned zero. Both used `cos(t) >= 0` only within `[0, 2*pi)`. Giving the inner integration the positive cosine span `[-pi/2, pi/2]` yielded `sin(1)` and `log((1+sin(1))/(1-sin(1)))/2` respectively, as expected by evenness and the uniform density.

### Exclusions and scope

- #14052 reported a replaced default. I got the original `cos(x)` default and the correct 4 on `[0, 2*pi]`. #23025's example up to 4 also evaluates correctly symbolically and discusses numerical precision.
- #16046's nested exponential gave zero without a trigonometric branch test. Its later product comment describes an unevaluated integral. #31760 concerns a jump in an error-function primitive. #15457 and #21166 have nonperiodic absolute-value conditions.
- #20449's displayed decimal coefficients gave `1.76754639396558` over one period. My separate trial using `.evalf()` on the original expression exceeded six seconds. #14858 uses sine only on `[0, pi]`. #15730 reports an unevaluated indefinite integral. #27283 reports numerical root convergence failure. I found no evidence of lost periods in those cases.
- #27234 and #23223's symbolic phase shift stayed unevaluated in my runs. #24127 concerns limits and derivatives. #25123 and the later squared-sine example in #25052 concern Meijer G expansion. My squared-sine run gave the correct sign without this sign test.
- #20872's tangent example and #20755's tangent, secant and cosecant exceptions involve substituting a pole into a condition at `piecewise.py:496`. The tangent test already has the right sign on `[-1, 1]`. I did not attribute those exceptions, the singular reciprocal sine, or the nonperiodic `acot` example to missing spans.
- #9721, #10033, #19997, #27573 and #31286's finite-domain inequality example concern solver outputs directly. I reproduced the one-period `solveset` answer in #27573 and the empty set for `[2*pi, 3*pi]` in #31286. These share a solver limitation but do not use the erroneous `Piecewise` partition. #20101 uses `as_expr_set_pairs` and `as_set` for an extremum.

I did not search mpmath, unmirrored attachments or external links, or exhaustively inspect unrelated examples in multi-topic reports. I did not test arbitrary frequencies, trace historical versions, or run the full SymPy suite. The interval substitutions were finite experiments specific to the stated bounds.
