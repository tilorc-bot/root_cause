# Why the absolute trigonometric integrals lose area

`_solve_inequality` substitutes a solution valid for one period for a condition that must hold over the entire integration interval. `Piecewise` then uses the wrong sign on later half-waves. The symbolic integer case stalls earlier, when `function_range` tries to exhaust a set of critical points whose membership it cannot decide.

I traced SymPy at `3de2294ddc`. The first cause accounts for all nine wrong results in `repro.py`, including the direct inequality check. Only `sin(kx): symbolic k then k = 2` hits the second cause.

## Where the sign is lost

For finite real bounds, `Integral.doit` in `sympy/integrals/integrals.py` (794–813) rewrites the absolute value using a real dummy. `Abs._eval_rewrite_as_Piecewise` in `sympy/functions/elementary/complexes.py` (700–702) returns

```python
return Piecewise((arg, arg >= 0), (-arg, True))
```

For the definite integral, `Integral._eval_integral` (1183–1185) calls `return f.piecewise_integrate(x, **eval_kwargs)`. I logged the result reaching `Integral.doit` line 955, writing the integration dummy as `x` here.

```python
Piecewise((-cos(2*x)/2, sin(2*x) >= 0), (cos(2*x)/2, True))
```

These primitives differentiate to the correct branches. They need separate endpoint differences on each interval of constant sign.

In `sympy/functions/elementary/piecewise.py`, `Piecewise._eval_interval` calls `ok, abei = self._intervals(x)` (595). The nested `_solve_relational` in `_intervals` calls `rv = _solve_inequality(r, sym)` (668). Lines 696–703 replace the original conditions with the answers. Neither endpoint goes into that call.

The critical fallback in `sympy/solvers/inequalities.py`, `_solve_inequality` (898–901), is

```python
try:
    rv = reduce_rational_inequalities([[(expr, ie.rel_op)]], s)
except PolynomialError:
    rv = solve_univariate_inequality(ie, s)
```

The latter function documents its one-period convention (482–484). With the default real domain and a known nonzero period it does the following (579–591, intervening lines omitted).

```python
if sup - inf is S.Infinity:
    domain = Interval(0, period, False, True).intersect(_domain)
    _domain = domain
...
solns = solvify(e, gen, domain)
```

The final intersection also uses this reduced `_domain` (743–746). My wrapper around `solvify` saw `Interval.Ropen(0, pi)` and roots `[0, pi/2]` for the double-angle sine. Those are **all** the roots in the requested domain. The restriction already exists before root finding. The error is using that local answer as an equivalent relation in `_solve_inequality` (see its contract at 796–800).

For a plain symbol I got `(0 <= x) & (x <= pi/2)` for the non-strict condition. For the strict check I got `(0 < x) & (x < pi/2)`, false at `5*pi/4` where the sine is 1. In the actual integral, `Integral.doit` (748–761) uses a positive dummy for nonnegative bounds, so the lower comparison simplifies away. I recorded these local variables in `Piecewise._eval_interval`.

```python
abei = [(-oo, pi/2, -cos(2*x)/2, 0), (-oo, oo, cos(2*x)/2, 1)]
done = [(0, pi/2, 0), (pi/2, 2*pi, 1)]
```

Lines 603–618 clip each piece to the still unassigned intervals, giving the default everything left. Lines 623–633 evaluate `k = abei[i][-2]._eval_interval(x, a, b)` and `sum += k`. The two contributions are 1 and 1. The latter combines three half-waves as `1 - 1 + 1`. In isolation the third half-wave therefore gives −1. The second half-wave control still gives 1. Stopping at `3*pi/2` loses 2 from the correct total. Stopping at `5*pi/4` reverses just half a unit of area and loses 1.

### Testing the interval assignment

I repeated the calculations with a temporary wrapper that supplied the known sign intervals for the tested bounds at the return from `_solve_inequality`. For example, I used `[0, pi/2]` and `[pi, 3*pi/2]` for nonnegative sine at frequency 2. Isolated endpoint zeros do not affect the integral. The trace then showed four pieces alternating between the same two primitives. For longer unions where Boolean expansion exceeded my five-second probe limit, I supplied the equivalent tuples at the return from `_intervals`, keeping the original primitives and default. This included frequency 4. No endpoint evaluation or summation code changed.

| Check inputs | Original | With the known intervals |
|---|---|---|
| Absolute sine to `2*pi`, frequencies 2, 3, 4, −2 | 2, 4/3, 1, 2 | 4 each |
| Absolute cosine to `2*pi`, frequency 2 | 2 | 4 |
| Absolute double-angle sine to `3*pi/2` and `5*pi/4` | 1, 3/2 | 3, 5/2 |
| Same sine from `pi` to `3*pi/2` | −1 | 1 |

For positive integer frequency `m`, the traced sine split at `pi/m` gives two contributions of `2/m` over the full interval. This explains the observed `4/m`. Absolute value removes the sign of a negative frequency. For cosine I saw the two positive pieces within `[0, pi)` followed by the negative branch throughout `[pi, 2*pi]`, where its net contribution is zero. Frequency 1 and the sine control ending at `pi` for frequency 2 stay within one period of the signed wave.

## Why the symbolic call times out

The call stalls before substituting 2. I traced the branch for `Ne(k, 0)` through `Piecewise._handle_irel` (391) and `_eval_interval` (517–523). The branch condition is handled separately, so the symbol still has unknown sign. At `solve_univariate_inequality` lines 555–564 the period is `2*pi/Abs(k)` and `frange = function_range(e, gen, domain)` runs **before** the domain restriction above.

In `sympy/calculus/util.py`, `function_range` (221–230) decomposes `sin(k*x)` and calls itself first on `k*x`, then on sine over that range. I reproduced the intermediate domain independently with `function_range(k*x, x, S.Reals)`.

```python
D = Interval.open(Min(-oo*sign(k), oo*sign(k)),
                  Max(-oo*sign(k), oo*sign(k)))
```

The test `if (domain.inf - domain.sup).is_infinite:` (243) gets `None`, so line 244 never bounds the sine calculation to one period. The critical-point loop (282–292) has two guards.

```python
critical_points = solveset(f.diff(symbol), symbol, interval)
if not iterable(critical_points):
    raise NotImplementedError(
        'Unable to find critical points for {}'.format(f))
if isinstance(critical_points, ImageSet):
    raise NotImplementedError(
        'Infinite number of critical points for {}'.format(f))

for critical_point in critical_points:
    vals += FiniteSet(f.subs(symbol, critical_point))
```

`solveset(cos(x), x, D)` gave a **Union** of two intersections of `D` with integer image sets, offset by `pi/2` and `3*pi/2` with step `2*pi`. I measured `iterable(critical_points) == True` and `critical_points.is_finite_set is None`. The iterator test in `sympy/utilities/iterables.py` (3159–3167) accepts an iterator without proving it ends.

In `sympy/sets/sets.py`, `Union.__iter__` (1517–1518) requests items in turn. The first `Intersection.__iter__` (1639–1644) does

```python
for x in s:
    try:
        if x in other:
            yield x
    except TypeError:
        completed = False
```

I stopped both the integral and the isolated range calculation after 20 undecidable membership tests with zero points yielded. Testing `pi/2`, `5*pi/2`, `-3*pi/2` and `9*pi/2` in `D` directly raised the same `TypeError` about symbolic bounds. The source runs over all integers, and advancing it never resolves the unknown sign.

With a positive integer symbol the inner range became `Reals`, the critical points became `{pi/2, 3*pi/2}`, and the range returned `[-1, 1]`. In a second experiment I supplied just this range to the inequality solver for the nonzero branch of the original integral. It promptly returned a conditional unevaluated integral with zero for `k = 0`. This isolates the timeout without establishing a symbolic closed form. I did not test arbitrary symbolic bounds, noninteger frequencies, or all other integration methods.

## Related issues

I searched SymPy issue titles, bodies and comments for absolute trigonometric functions, periodic inequalities, `Piecewise` integrals, `function_range`, infinite iteration and references between reports. I classified by the observed computation. A shared label or a reference alone was insufficient.

### Duplicate definite integrals

I ran the examples below with `integrate` or `Integral.doit()` and logged the relation returned to `_intervals`. All had the same missing sign intervals and consequent wrong numeric area. The last column gives the results when I supplied the known intervals as above. These are duplicates because changing the frequency, weight or bounds exposes the same failure in definite integration of an absolute trigonometric function.

| Issue | Input and observation on master | With the known intervals |
|---|---|---|
| #15402 | Absolute sine on `[0, 7*pi]` split only at `pi`, giving 2 | 14 |
| #17791 | Absolute sine from 0 to either 4 or `4 + 2*pi` gave `3 + cos(4)` with the same split | The longer integral gave `7 + cos(4)`. The extra full cycle adds 4, twice the increment claimed in the report. A member closed this as a duplicate of #15402. |
| #18384 and #29072 | `Abs(sin(x)*cos(x))` had only the first positive half-wave through `pi/2`. I got 0 on `[pi, 2*pi]` and 1 on `[0, 2*pi]` respectively. The four successive quarter-circle integrals were `1/2, 1/2, -1/2, 1/2`. | 1 and 2 respectively, as the product is half the double-angle sine |
| #21387 | `Abs(cos(t))*sin(t)` on `[-pi, pi]` gave 1. The negative half-axis used only the default. | 0, as required by oddness |
| #23223 | Absolute cosine on `[-pi/2, pi/2]` gave 0. I also got `2, 4, 2, 4` for absolute sine up to the first four multiples of `pi` with only one split, and 1 for the product in #29072. | 2 for cosine. The sine examples repeat #15402's split, and the product repeats #29072. |
| #25052 and #27379 | Absolute cosine on `[-pi/2, 0]` gave −1 in both. I also ran #27379's `sqrt(cos(x)**2)` and got −1. For the negative dummy the one-period condition simplified to false. | 1 for both forms |
| #25066 | The same false condition gave `-sin(1)` for absolute cosine on `[-1, 0]` and 0 for absolute sine on `[-2*pi, 0]`. | `sin(1)` and 4 |
| #30319, item 1 | Absolute sine of `n*x` on `[0, n*pi]` gave 2 and 2/3 for `n = 2, 3`. The only split was `pi/n`. | 4 and 6 |

### Other symptoms of the same interval restriction

* **#10006, comment 1843359121.** With real `x`, `integrate(abs(sin(x)), x)` took the same `[0, pi]` condition through `Piecewise._intervals` in the indefinite integration path. The last branch was `cos(x) + 4`, whose derivative at `5*pi/2` is −1 instead of 1. This concerns a global primitive.
* **#20755.** For `U = stats.Uniform('U', -1, 1)`, both `stats.E(Abs(cos(U)))` and `stats.E(Abs(1/cos(U)))` gave 0. The cosine condition omitted the negative half of the support. Including it gave `sin(1)` and approximately 1.2261912 respectively. These are expectations involving a nested density integral.
* **#31275, V83.** I reproduced the test's successful `_intervals` result with only `[0, pi]` for the first branch of `Piecewise((-cos(x), sin(x) >= 0), (cos(x), True))`. Integrating that expression on `[2*pi, 5*pi/2]` gave 1, and integrating the positive-sine indicator on `[0, 4*pi]` gave `pi`. Adding the missing interval tuple gave −1 and `2*pi`. This is a broader issue about explicit piecewise conditions and a test that accepts the incomplete result.

The following reports concern solution sets. I wrapped `solve_univariate_inequality` and observed the same restriction at lines 579–582. The relational branch of `_solveset` in `sympy/solvers/solveset.py` (1328–1335) passes that answer straight back as a set. These share the loss of all but one period, with a different caller and no branch integration.

| Issue | Real-domain `solveset` call I tested | Returned set and a missing point |
|---|---|---|
| #10140 | `cos(x) < 0` | `(pi/2, 3*pi/2)` misses `-pi` |
| #13290, first example | `cos(x) < 1/2` | `(pi/3, 5*pi/3)` misses `-pi` |
| #18346 and #27573 | `Gt(sin(x), 0)` and `sin(x) > 0` | Both gave `(0, pi)`, missing `5*pi/2` |
| #19997 | `sin(x) < cos(x)` | `[0, pi/4)` and `(5*pi/4, 2*pi)` miss `2*pi` |
| #20745, comment 758130795 only | `cos(x) > 0` | `[0, pi/2)` and `(3*pi/2, 2*pi)` miss `2*pi` |

**#31286, I3** also involves an explicit domain. I ran both `solve_univariate_inequality` and `solveset`. The recursive call at lines 518–523 first returned one period over the reals, then intersected it with the requested interval. Positive sine gave the empty set on `[2*pi, 3*pi]` and only `(0, pi)` on `[0, 4*pi]`. Negative cosine gave the empty set on `[-pi, 0]`. The extra intersection distinguishes these finite-domain calls from the integration path.

### Other instances of the critical-point loop

These share the unchecked iteration in `function_range`. They concern the range calculation or its finiteness test, with no absolute-value integral.

* **#13273.** I traced `function_range(exp(x)*sin(x) - 1, x, S.Reals)` on master. Its union of two integer image sets passed both guards. I stopped after 12 points. Here the loop keeps receiving points, whereas #28400 waits inside the first intersection.
* **#25992.** I reproduced `iterable(S.Naturals)` and `iterable(solveset(sin(x)))` returning true. The issue specifically describes the same `function_range` guard accepting a union of infinite image sets. I checked the guard on the actual critical sets from #13273 and #28400 as well. I link only that part of the broader iterator report.
* **#30499.** I ran `function_range(sin(exp(x)), x, S.Reals)` on the reported commit `d9a9cd9956` in a separate worktree. At lines 265–275 of that version the same guards admitted a union of two logarithmic image sets. I stopped after 12 points. On master decomposition gives sine the domain `(0, oo)`, the critical set reduces to two points and the result is `[-1, 1]`. This link is historical.

### Cases excluded and limits of the search

* **#14052** reported corruption of the default expression. I got 4 on `[0, 2*pi]` and saw the correct default `cos(x)` in the corresponding interval list. **#20449** gave 1.76754639396558 with the displayed floating coefficients, with both sign changes inside the period. I did not time its exact-coefficient version.
* **#14858** left the radial and angular integrations unevaluated. **#23397** describes unevaluated integrals in an external notebook. **#19738** reports a hanging indefinite integral with a square root and no trace identifying the critical-point loop. **#29064** uses linear conditions on a triangular function. I found no evidence of either failure mechanism in these reports.
* **#27234** and the symbolic shift in **#23223** returned unevaluated integrals. In #27234 I observed `solvify` return `None`. **#21858** raised the explicit periodic `as_set` limitation for both derivatives, as did the Boolean example in **#13290**. None supplied a truncated interval list to integration.
* **#20872** and the tangent, secant and cosecant exceptions in **#20755** reached a comparison with `zoo` during endpoint substitution in `Piecewise._eval_integral` line 496. I found no evidence that missing repeated intervals caused those exceptions.
* **#9642** returned a `ConditionSet` with its default domain. **#9721**'s unbounded rays and **#10033**'s inclusive lower endpoint did not recur. The direct solver gave documented one-period answers. **#10047** returned all reals. **#31699** lost a root in an equation without entering the inequality solver.
* **#26742** gave `[-1, 1]` for all three range calls and **#30386** gave the correct infimum −1. **#16469** concerns a derivative solve failing before iteration. **#18232** directly requests a list of an infinite union, with no range calculation.
* **#20370** returned zero without solving a periodic sign condition. **#16046** concerns a complex exponential primitive, and its product-integral comment reports an unevaluated integral. **#18527** concerns an absolute value introduced by manual integration. **#25123** concerns a sign in `hyperexpand`. **#23025** discusses quadrature, and its symbolic integral ending at 4 gave the correct `3 + cos(4)`.

I also screened out **#27925** (primitives differing by a constant), **#29850** (a numerical comparison without integration), **#31760** (a jump in an error-function primitive), and **#22935** (whether a returned period is minimal).

I did not search mpmath, discussions or PR histories for duplicates, reproduce every historical version, or test every example in multi-issue compilations. I excluded references that only discuss possible representations, unrelated exceptions or similar-looking integrands without a matching failure.
