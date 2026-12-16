`Piecewise._intervals` treats a sign condition solved over one period as valid everywhere. For `Abs(sin(x)*cos(x))` this assigns the negative branch to the entire third quadrant, subtracting its area of 1/2 instead of adding it. That accounts for all five failures, including the double-angle form.

## Where the range is lost

Line numbers refer to SymPy `3de2294ddc`. Write `t` for the positive dummy that `Integral.doit` introduces for these nonnegative limits in `sympy/integrals/integrals.py` (749–761). The same method rewrites the absolute value as a `Piecewise` (794–806). In `sympy/functions/elementary/complexes.py`, `Abs._eval_rewrite_as_Piecewise` (700–702) gives the exact sign test.

```python
if arg.is_extended_real:
    return Piecewise((arg, arg >= 0), (-arg, True))
```

For definite limits, `Integral.doit` calls `Integral._eval_integral` (812–813). The latter integrates each branch independently (1184–1185), then `doit` evaluates the resulting pieces (955).

```python
if isinstance(f, Piecewise):
    return f.piecewise_integrate(x, **eval_kwargs)
```

```python
evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)
```

I recorded the return values of `piecewise_integrate` during both full-range calls. The product gave the following expression.

```python
Piecewise((sin(t)**2/2, sin(t)*cos(t) >= 0), (-sin(t)**2/2, True))
```

For `Abs(sin(2*t))/2` the first primitive was `-cos(2*t)/4`, the second its negative, with condition `sin(2*t) >= 0`. Differentiating each branch gives the correct signed integrand. The branches need only give correct differences within each stretch where the sign is constant.

In `sympy/functions/elementary/piecewise.py`, `Piecewise._intervals` calls its local `_solve_relational` and substitutes the returned conditions (668, 695–703).

```python
rv = _solve_inequality(r, sym)
```

```python
for r in keys:
    ok, s = _solve_relational(r)
    if ok != True:
        return False, ok
    reps[r] = s
# process args individually so if any evaluate, their position
# in the original Piecewise will be known
args = [i.xreplace(reps) for i in self.args]
```

In `sympy/solvers/inequalities.py`, `_solve_inequality` falls back from rational inequalities (898–901) without passing the integration limits.

```python
except PolynomialError:
    rv = solve_univariate_inequality(ie, s)
```

`solve_univariate_inequality` documents the restriction of trigonometric solutions to a periodic interval (482–484). It starts with `S.Reals`, computes `period = periodicity(e, gen)` (555) and narrows the domain **before** the call `solns = solvify(e, gen, domain)` (591).

```python
# lines 579–582
inf, sup = domain.inf, domain.sup
if sup - inf is S.Infinity:
    domain = Interval(0, period, False, True).intersect(_domain)
    _domain = domain
```

I traced both inequalities. The signed functions have period `pi`, and `solvify` received `[0, pi)` and returned both roots in that domain, `[0, pi/2]`. Calling `solve_univariate_inequality(sin(t)*cos(t) >= 0, t, relational=False)` with a real symbol gave `Interval(0, pi/2)`. In the actual calls the relational result for the positive dummy simplified to `t <= pi/2`. At `5*pi/4` both original predicates evaluate to true and their replacements to false. The omitted positive range is `[pi, 3*pi/2]`, a translate by one period of the signed function.

## Effect on the checks

For the product, I observed `_intervals` return success with the following list, writing `F = sin(t)**2/2`.

```python
[(-oo, pi/2, F, 0), (-oo, oo, -F, 1)]
```

In `Piecewise._eval_interval` (`sympy/functions/elementary/piecewise.py`, 595–618), `ok, abei = self._intervals(x)` is followed by clipping the ranges to the requested limits. The unconditional branch takes every remaining segment.

```python
if p[:2] == (-oo, oo):
    # all undone intervals will get this key
    for j, (a, b, i) in enumerate(done):
        if i == -1:
            done[j] = a, b, k
    break  # nothing else to consider
```

The loop at 623–634 evaluates `k = abei[i][-2]._eval_interval(x, a, b)` and adds `sum += k`. I recorded its `done` list on the unmodified checks. For both full intervals this was `[(0, pi/2, 0), (pi/2, 2*pi, 1)]`. There is no switch back at `pi`.

| Check | Effect of using the default branch | Returned | Correct |
| --- | --- | ---: | ---: |
| Reported integral and double angle, each | Third and fourth quadrants cancel | 1 | 2 |
| Second half | One branch from pi to 2*pi, with equal endpoint values | 0 | 1 |
| Third quadrant | The difference is `-F(3*pi/2) + F(pi)` | -1/2 | 1/2 |
| Through the midpoint of the third quadrant | The last quarter unit of area is subtracted | 3/4 | 5/4 |

The first half and its two quadrants use the correct ranges within the solver's period. The fourth quadrant passes because the default branch happens to have the right sign there.

I also built the product's branch primitives directly as the `Piecewise` above using `t = Symbol('t', real=True)`. Its `_intervals(t)` gave the first branch on `[0, pi/2]` and the all-real default. Calling `_eval_interval(t, S.Zero, 2*pi)` gave 1 and `_eval_interval(t, pi, 3*pi/2)` gave -1/2. This reproduces the error independently of the positive dummy, the `Abs` rewrite and the integration algorithms.

**Controlled rerun.** In a fresh process I wrapped `sympy.solvers.inequalities._solve_inequality` and ran the unchanged `repro.py` with `runpy`. For just the two predicates above I returned `rv | ((t >= pi) & (t <= 3*pi/2))`, where `rv` was the original answer. This supplies the one missing interval of positive length inside the tested bounds. The full-range trace now showed four segments with alternating signs. All five failures changed to the expected values, and the four controls still passed. This experiment only tests these bounds. I did not investigate arbitrary periodic predicates, symbolic endpoints or improper integrals.

## Related issues

I searched SymPy issue titles, bodies and comments for combinations of integration, absolute values, trigonometric functions, periodic inequalities, `Piecewise`, `_intervals` and `_eval_interval`. I also followed issue references, including the link to #28400. For the matches below I ran the examples on master with wrappers recording the solver domain, `_solve_inequality` result and `Piecewise` ranges. Where I give a second result after supplying missing ranges, I repeated the in-memory experiment above with the corresponding translations of the sign intervals.

### Duplicates

These are definite integrals with an absolute value of a trigonometric expression. In each, the same branch selection outside the first period gives a wrong real value.

- **#18384.** With a real symbol, `Integral(abs(sin(t)*cos(t)), (t, pi, 2*pi)).doit()` returned 0. The first branch again stopped at `pi/2`. This is exactly the second-half failure, and the third-quadrant failure also appears in the comments.
- **#28400 and #30319, example 1.** I ran `integrate(Abs(sin(k*x)), (x, 0, b))`. For `k = 2`, the positive branch ended at `pi/2`. At `b = 2*pi` the result was 2 instead of 4, twice the result of the double-angle check. At `b = 3*pi/2` it was 1 instead of 3. For `k = 3` the cutoff was `pi/3`. The answers at `2*pi` and `3*pi` were `4/3` and `2/3` instead of 4 and 6. The latter persisted with `manual=True`. Each half-wave has area `2/k` for these positive frequencies. The #28400 cosine variant `Abs(cos(2*x))` gave 2 instead of 4 on `[0, 2*pi]`, with both nonnegative ranges confined to the first `pi` of the integration interval. My symbolic integer `k` run exceeded 12 seconds, so the link covers the concrete frequencies only.
- **#15402 and #17791.** For `Abs(sin(x))`, the first branch stopped at `pi`. The integral from 0 to `7*pi` gave 2 instead of 14. The upper limits `4` and `4 + 2*pi` both gave `3 + cos(4)`. Supplying the missing positive half-waves gave 14 and `7 + cos(4)` for the two failing integrals. The extra full turn contributes 4, so #17791's proposed `5 + cos(4)` is also incorrect.
- **#23223 and #21387.** Over intervals straddling zero, the returned ranges for `cos(x) >= 0` were confined to `[0, 2*pi)`. They omitted `[-pi/2, 0)`. I got 0 for `Abs(cos(x))` on `[-pi/2, pi/2]` and 1 for `Abs(cos(x))*sin(x)` on `[-pi, pi]`. Including the missing range gave 2 and 0 respectively, as required by positivity of cosine on the first interval and oddness of the second integrand. The explicit intervals in #21387 also gave 0.
- **#25052, #27379 and #25066.** With nonpositive endpoints the internal dummy is negative. Both `cos(t) >= 0` and `sin(t) >= 0` reduced to false because the computed ranges were confined to nonnegative arguments. On `[-pi/2, 0]` both `Abs(cos(x))` and `sqrt(cos(x)**2)` gave -1 instead of 1. In #25066 the cosine absolute value gave `-sin(1)` on `[-1, 0]`, and the sine absolute value gave 0 on `[-2*pi, 0]`. Restoring the relevant negative ranges gave 1 for the cosine integral in #25052, and `sin(1)` and 4 for #25066. The positive-range sine control already gave 4.

### Other symptoms of the same cause

- **#26068.** The reported expression simplifies to `sqrt(Abs(cos(2*x)))`. Integrating from 0 to `2*pi` left a sum of integrals including `Integral(sqrt(-cos(2*x)), (x, pi, 2*pi))`. The sign ranges stopped at `pi`, so a real integrand acquired an imaginary part, for example at `7*pi/6`. Supplying the next positive ranges left the negative-cosine radicand in the second half only on `[5*pi/4, 7*pi/4]`. The symptom here is an invalid symbolic decomposition with unevaluated integrals.
- **#20755.** For `U = stats.Uniform('U', -1, 1)`, both `stats.E(Abs(cos(U)))` and `stats.E(Abs(1/cos(U)))` returned 0. While integrating the density, the inner `Piecewise._eval_integral` uses `self._intervals(x)` (piecewise.py, 451). Both traces lost the positive cosine range to the left of zero. Including it gave `sin(1)` and `log((1 + sin(1))/(1 - sin(1)))/2`, the two averages. This is a failure of expectations with nested pieces.
- **#10006, comment 1843359121.** With real `x`, `integrate(abs(sin(x)), x)` used only `[0, pi]` for the positive branch in that same indefinite integration path. Its derivative at `5*pi/2` was -1, changing to 1 with the next positive interval included. The example concerns a wrong indefinite primitive in a wider solver discussion.
- **#31275, V83.** I evaluated `Piecewise((-cos(x), sin(x) >= 0), (cos(x), True))._intervals(x)`. It reported success with just `[0, pi]` for the first piece and the all-real default, exactly as the disputed test asserts. I also integrated that expression on `[2*pi, 5*pi/2]` and the indicator of `sin(x) >= 0` on `[0, 4*pi]`. The answers changed from 1 and `pi` to -1 and `2*pi` when I included `[2*pi, 3*pi]`. This item concerns the internal test and explicit piecewise functions without an absolute value.

### Candidates excluded

I counted a shared cause when `Piecewise._intervals` accepted the restricted result as an exhaustive partition. A call to the documented single-period solver alone does not establish that error.

- **#10140, #13290, #18346, #19997 and #27573** also returned only one period in my `solveset` runs. Those calls return the solver's set directly through `_solveset` (solveset.py, 1328–1335). **#31286 I3** gave `EmptySet` for `sin(x) > 0` on `[2*pi, 3*pi]` through a separate explicit-domain intersection (inequalities.py, 518–523). None used the piecewise partition. **#9642, #9721 and #10033** concern unbounded intervals, endpoint inclusion or roots in the inequality solvers themselves. **#10047** returned `Reals` for `sin(x) < 2` on master.
- **#14052** reported a replaced default expression within one period. On master the default remained `cos(x)` and the integral of `Abs(sin(x))` from 0 to `2*pi` gave 4. **#20449** also stays within one period. The printed floating-point `Max` example gave about 1.767546394, as expected.
- **#20872's tangent example and the exceptions in #20755** involve comparisons with `zoo`. I reproduced the tangent error and traced it to substituting the pole `pi/2` into the condition in `Piecewise._eval_integral` (496). The tangent sign partition is already correct on `[-1, 1]`. I found no evidence that the other reported exceptions or the nonperiodic `acot` case resulted from a missing translated interval.
- **#27234** returned an unevaluated integral after `_intervals` reported failure for the symbolic phase. **#14858** left the multiple integral unevaluated without a periodic split. **#15730 and #19738** report unevaluated or stalled square-root integrals. **#21858** raised `NotImplementedError` converting a periodic condition to a set. **#20101** reports the same limitation for a maximum. These provide no evidence of a successful but incomplete partition.
- **#16046** concerns a complex exponential and a discontinuous primitive. Its comment repeating the product integral reports an unevaluated result. **#20370** has a parameter-dependent reciprocal and no periodic absolute-value condition. **#25123** and the later squared-sine example on #25052 concern sign assumptions during hypergeometric expansion. **#21166, #21671 and #31760** involve a nonperiodic absolute value, inversion of a squared variable and a jump at zero respectively. **#24127** concerns derivatives and limits at a fixed piece boundary. **#22935** questions minimal periods of powers, whereas the signed product here has the correct period.

I searched the local SymPy issue text, including closed reports. I did not systematically search pull requests, discussions, attachments or the mpmath tracker. I did not reconstruct historical implementations for the rejected reports or test every example in the multi-issue lists.
