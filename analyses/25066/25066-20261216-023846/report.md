`Piecewise._intervals` treats a sign test solved over one period as valid on the entire real line. Outside that period, `Piecewise._eval_interval` can therefore use the negative branch of an absolute value even where the argument is positive. This accounts for all six failures, including the numerical evaluation of the wrong exact cosine result.

## From the integral to the sign test

Line numbers refer to SymPy `3de2294ddce7`. In `sympy/integrals/integrals.py`, `Integral.doit` strengthens the integration variable's assumptions from the endpoints (749–761). For example, even with the reporter's real symbol it takes this branch for limits ending at zero from below.

```python
elif all(i.is_nonpositive for i in l) and not x.is_nonpositive:
    d = Dummy(negative=True)
```

For these finite real limits it rewrites `Abs` using a real dummy (799–801). The relevant line in `Abs._eval_rewrite_as_Piecewise` in `sympy/functions/elementary/complexes.py` (702) is

```python
return Piecewise((arg, arg >= 0), (-arg, True))
```

For a definite integral, `Integral._eval_integral` (1184–1185) computes a primitive for each branch. Back in `Integral.doit` (955) the interval evaluation has to select the pieces.

```python
if isinstance(f, Piecewise):
    return f.piecewise_integrate(x, **eval_kwargs)
```

```python
evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)
```

I traced those calls and recorded the primitives, writing `x` for the dummy. They are locally correct on the interiors of the respective sign regions.

```python
Piecewise((sin(x), cos(x) >= 0), (-sin(x), True))
Piecewise((-cos(x), sin(x) >= 0), (cos(x), True))
```

## Where the other periods disappear

In `sympy/functions/elementary/piecewise.py`, `Piecewise._intervals` solves each relational without the integration bounds and substitutes the answer into each branch condition. The key lines in its nested `_solve_relational` and the enclosing method are 668, 697, 700 and 703.

```python
rv = _solve_inequality(r, sym)
# ...
ok, s = _solve_relational(r)
# ...
reps[r] = s
# ...
args = [i.xreplace(reps) for i in self.args]
```

For these nonpolynomial inequalities, `sympy/solvers/inequalities.py`, `_solve_inequality` (898–901), falls back to `rv = solve_univariate_inequality(ie, s)`. That function documents a one-period restriction for trigonometric inequalities (482–484). I traced the domain at line 582. Both sign tests use `[0, 2*pi)`, the period of the signed function. The relevant lines are 555, 579–582 and 746.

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

I called the solver directly with `relational=False` and then in relational form. For real, negative and positive symbols alike the sets were `[0, pi]` for sine and `[0, pi/2] ∪ [3*pi/2, 2*pi)` for cosine. Converting either set to a condition on a negative dummy gives `False`. For a positive dummy the sine condition becomes just `x <= pi`. In each case `_solve_inequality` returned that same condition.

`_intervals` skips false conditions (709–710) and appends the default over `(-oo, oo)` (797–801). It reports success. In `Piecewise._eval_interval`, the following lines (595, 617 and 629) show the order of operations.

```python
ok, abei = self._intervals(x)
# ...
done[j: j + 1] = _clip(p, (a, b), k)
# ...
k = abei[i][-2]._eval_interval(x, a, b)
```

Clipping can only intersect the returned ranges with the requested interval. The default fills all unassigned portions (607–612), including every missing repeat of the first branch.

## Experimental checks

I logged `_intervals` and inspected the selected primitive at line 629 during actual definite integrations. Each failing interval was assigned entirely to the default.

| Input and bounds | Primitive used | Observed | Correct |
| --- | --- | --- | --- |
| `Abs(cos(x))`, −1 to 0 | `-sin(x)` | `-sin(1)` | `sin(1)` |
| Same, followed by `.evalf()` | Same exact result | −0.841471 | 0.841471 |
| `Abs(cos(x))`, −π/2 to 0 | `-sin(x)` | −1 | 1 |
| `Abs(sin(x))`, −2π to 0 | `cos(x)` | 0 | 4 |
| `Abs(sin(x))`, −2π to −π | `cos(x)` | −2 | 2 |
| `Abs(sin(x))`, 2π to 3π | `cos(x)` | −2 | 2 |

Cosine is positive inside both failing cosine intervals. Sine is positive on the interiors of the two failing single periods of absolute sine. Over the longer negative interval the erroneous −2 cancels the correct 2 on `[-pi, 0]`. The default is correct there and on the cosine control `[-pi, -pi/2]`. The positive controls lie within the solver's period, and plain cosine bypasses this split.

Two experiments isolated the cause.

* With a plain real `x` I called `Abs(f).rewrite(Piecewise).piecewise_integrate(x)._eval_interval(x, a, b)` directly. I still got `-sin(1)`, 0 and −2 on the first cosine interval, the full negative sine interval and the positive sine interval past 2π. The negative dummy makes the lost region particularly visible, but the loss also occurs without it.
* In a separate process I replaced just the two `_solve_inequality` answers with explicit inequalities covering the relevant positive regions, restricted to the test ranges. I used `[-pi/2, pi/2]` for cosine and `[-2*pi, -pi]`, `[0, pi]` and `[2*pi, 3*pi]` for sine. Running the unchanged reproduction script then gave 12 passes. The primitives, clipping, endpoint evaluation and numerical evaluation were unchanged.

## Related issues

I searched SymPy issue titles, bodies and comments for references to the linked issues, absolute values and square roots of trig squares, periodic conditions, `Piecewise`, integration, expectations and inequality solvers. I reran the following examples on the same checkout with the solver and interval logging described above.

### Duplicate definite integrals

These all integrate an absolute trigonometric factor over finite real bounds. The trace showed that a missing repeat of its nonnegative region reversed the sign of a contribution, just as in #25066.

* **#25052 and #27379.** The opening example of #25052, cited when #25066 was closed, gave −1 on `[-pi/2, 0]` even with an unconstrained symbol. Both forms in #27379, including `sqrt(cos(x)**2)`, reached the same false cosine condition and used `-sin(x)`. The correct area is 1.
* **#23223.** For `Abs(cos(x))` on `[-pi/2, pi/2]` the first branch started at zero. I got 0 instead of 2. In comment 1062980223, integrating absolute sine from zero to 3π and 4π gave 2 and 4 instead of 6 and 8. Only the first positive half-wave survived. I also reproduced the product example in comment 2351794126 below.
* **#15402 and #17791.** The same sine condition `x <= pi` gave 2 over `[0, 7*pi]` instead of 14 and gave `3 + cos(4)` for both upper limits 4 and `4 + 2*pi`. The extra 2π adds two areas of 2, so the latter should be `7 + cos(4)`. The proposed value in #17791 also misses 2.
* **#18384, #29072 and #23223.** For `Abs(sin(x)*cos(x))` the test on the positive dummy reduced to `x <= pi/2`. On `[pi, 3*pi/2]` I got −1/2 instead of 1/2, hence 0 instead of 1 on `[pi, 2*pi]` (#18384) and 1 instead of 2 on `[0, 2*pi]` (#29072 and #23223). Each quadrant has area 1/2 by the double-angle identity.
* **#21387 and #27050.** Both weighted cosine integrals lost `[-pi/2, 0]` from the positive cosine branch. I got 1 for `sin(x)*Abs(cos(x))` on `[-pi, pi]`, whose oddness gives 0. For #27050 I ran the sine substitution and integration of `sqrt(cos(u)**2)*cos(u)/(1 + sin(u)**2)` from −π/2 to π/2. The opposite signs on the two halves gave 0 for a strictly positive interior integrand.
* **#28400 and #30319 example 1.** For `Abs(sin(k*x))`, the first branch ended at `pi/k` for both tested frequencies. On `[0, 2*pi]` I got 2 and 4/3 for 2 and 3, respectively, instead of 4. The frequency-2 cosine also gave 2, with no positive branch beyond π. The frequency-2 sine gave 1 up to 3π/2 instead of 3. The frequency-3 sine gave 2/3 up to 3π with both default and manual integration instead of 6. Each half-wave has area `2/k`.

### Other effects of the same restriction

These cases expose the incomplete partition in other operations or produce a different kind of result.

* **#10006, comment 1843359121.** For the indefinite integral of `Abs(sin(x))`, `Piecewise._eval_integral` calls the same `_intervals` at line 451. It found only `[0, pi]` for the positive branch. The resulting tail `cos(x) + 4` has derivative −1 at 5π/2, where the integrand is 1.
* **#20755.** I got zero for both `E(Abs(cos(U)))` and `E(Abs(1/cos(U)))` for a uniform variable on `[-1, 1]`. The inner piecewise integration of the density-weighted expressions omitted the negative half of the positive cosine region. Supplying the cosine interval from the experiment above gave `sin(1)` and approximately 1.226191, respectively.
* **#26068.** Integrating `sqrt(Abs(cos(2*x)))` produced unevaluated integrals with a spurious complex contribution. The nonnegative cosine regions stopped at π. On `[0, 2*pi]` the entire final interval `[pi, 2*pi]` got `sqrt(-cos(2*x))`, imaginary near π. On `[-10, 10]` the same default covered both outer portions up to zero and from π onward.
* **#31275, V83.** I reproduced the test's successful `_intervals` result with just `[0, pi]` and the default for the sine primitive above. Integrating that explicit piecewise function from 2π to 5π/2 gave 1 instead of −1. Integrating the indicator of nonnegative sine from zero to 4π gave π instead of 2π. These examples exercise the interval representation directly without an absolute value.

The following issues concern solution sets. I included only specific examples where I traced the same domain restriction at `inequalities.py:581` and found the one-period answer used as the solution for a larger or different domain. These share the loss of periods upstream of integration. They have a separate caller, `_solveset` in `sympy/solvers/solveset.py` (1328–1335), which returns the result of `solve_univariate_inequality(..., domain=domain, relational=False)` directly. They do not exercise branch integration.

| Issue and example run over the reals | Returned set | Missing solution |
| --- | --- | --- |
| #10033 comment 362829395, `sin(x) <= 0` | `{0} ∪ [pi, 2*pi)` | −π/2 |
| #10140, `cos(x) < 0` | `(pi/2, 3*pi/2)` | −π |
| #13290 first example, `cos(x) < 1/2` | `(pi/3, 5*pi/3)` | −π |
| #18346 and #27573, `sin(x) > 0` | `(0, pi)` | 5π/2 |
| #19997, `sin(x) < cos(x)` | `[0, pi/4) ∪ (5*pi/4, 2*pi)` | −π/2 |
| #20745 comment 758130795, `cos(x) > 0` | `[0, pi/2) ∪ (3*pi/2, 2*pi)` | −1 |

For **#31286 I3**, explicit domains trigger a recursive real-domain call followed by `.intersection(domain)` at `inequalities.py:518–523`. I got the empty set for positive sine on `[2*pi, 3*pi]` through both solver APIs and for negative cosine on `[-pi, 0]` through `solve_univariate_inequality`. The latter solver also gave only `(0, pi)` for positive sine on `[0, 4*pi]`. The logged inner domain was again `[0, 2*pi)`, so the intersection could never recover the missing intervals.

### Candidates excluded and limits of the search

* **#24127** concerns differentiation and limits with the linear condition `x < 0`. Its limit at 1 gave 1/2 here. **#25123** and the shifted sine-square comment in **#25052** concern a Meijer G sign error without an absolute-value split.
* **#14052** replaced the default itself with the wrong expression. Here the default stays `cos(x)` and the reported integral on `[0, 2*pi]` gives 4. **#25656** has contradictory linear bounds. **#13207** concerns computing the period of absolute sine, which gave π here.
* **#27234** and the symbolic shift in **#23223** returned failure from `_intervals` and left integrals unevaluated. **#14858** also left an integral with a symbolic bound. **#15730**, **#19738** and the product comment in **#16046** report unevaluated expressions or stalls, with no evidence of a wrong branch assignment in those reports.
* **#20449** uses one complete solver period. The printed decimal coefficients produced both required subdivisions. I stopped the separate `.evalf()` input after ten seconds. **#27283** reports polynomial root nonconvergence, and its integration interval also fits one period.
* **#20872** and the tangent case of **#20755** raised a comparison error involving `zoo` even though the tangent sign split was correct on `[-1, 1]`. I also saw exceptions for secant and cosecant and an unevaluated acot integral. I could not attribute those symptoms to missing periods.
* **#9642** and **#9721** describe unbounded answers admitting false positives within a period. **#10047** now returns all reals for `sin(x) < 2`. **#25697** concerns logarithms and its sine aside missed exclusions within the first period. **#14566** discusses set representation. **#21858** reports errors solving derivative equations. None establishes the same loss of repeated sign regions.
* **#23025** discusses numerical quadrature, **#25209** uses distinct symbols with different assumptions, and **#31760** concerns a jump at a pole inside `erf`. These do not use the failing periodic partition.

I used master only. I did not test arbitrary symbolic frequencies, general periodic conditions, complex contours or the full SymPy suite. I did not search pull requests, external links, attachments, discussions or the mpmath tracker. The search was textual, so differently expressed examples may remain. For multi-part issues the evidence applies only to the specified examples.
