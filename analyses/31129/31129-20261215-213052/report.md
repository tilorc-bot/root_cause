All nine failures come from `AccumulationBounds.__pow__` taking the reciprocal of a finite interval that straddles zero before applying the positive even power. The reciprocal has two disjoint ranges. Representing them by a single interval fills the gap around zero, so the subsequent power sees zero as a possible input and returns it as the lower bound.

## Where the bound is lost

In `sympy/calculus/accumulationbounds.py`, `AccumulationBounds.__pow__` has already handled strictly positive and strictly negative bases when it reaches lines 521–529.

```python
if other % 2 == 0:
    if other.is_extended_negative:
        if self.min.is_zero:
            return AccumBounds(self.max**other, oo)
        if self.max.is_zero:
            return AccumBounds(self.min**other, oo)
        return (1/self)**(-other)
    return AccumBounds(
        S.Zero, Max(self.min**other, self.max**other))
```

For `B = AccumBounds` and `B(-1, 2)**-2`, neither endpoint is zero. Line 527 calls `AccumulationBounds.__rtruediv__` in the same file. Its test at line 454 succeeds, and after the two zero-endpoint cases it reaches line 465.

```python
if (self.min.is_extended_nonpositive and self.max.is_extended_nonnegative):
    # ... zero-endpoint cases omitted ...
    return AccumBounds(-oo, oo)
```

The actual reciprocals are at most `-1` or at least `1/2`. The returned bounds span both ranges, as expected for a single interval. But when `__pow__` runs again at lines 528–529 with exponent `2`, its input is now indistinguishable from the full real line. The minimum square drops from `1/4` to `0`. In general the smallest reciprocal magnitude is `1/max(abs(a), abs(b))` for finite `a < 0 < b`. Raising that magnitude to any positive even power still gives a strictly positive minimum.

## Evidence

I ran the recorded checks on clean master `3de2294ddce7` under `sys.settrace`, recording branch lines, arguments and return values. All nine failures went through lines 527, 465 and 528 in that order.

- **Numeric powers.** The inverse squares of `B(-1, 2)`, `B(-3, 1)`, `B(-1, 1)` and `B(-1/2, 1/3)` and the inverse fourth power of `B(-1, 2)` all returned `B(0, oo)`. As a control I evaluated each power separately on `B(a, 0)` and `B(0, b)` using exact rationals, then took their `.union()`. The two powers returned through lines 526 and 524. The resulting lower bounds were `1/4`, `1/9`, `1`, `4` and `1/16`, respectively. The unbounded control `B(-oo, 2)**-2` also reached line 527, but there reciprocals really do approach zero.
- **Membership.** For finite inputs `__contains__` uses `rv = And(self.min <= other, self.max >= other)` (line 625). Testing `0`, `1/10` and `1/4` gave three true results on the computed bounds and `False, False, True` on `B(1/4, oo)`. The two false positives follow from the supplied endpoints.
- **Symbolic endpoint.** With `a = Symbol("a", nonpositive=True)`, `a.is_zero` was `None` and `a.is_extended_nonpositive` was `True`. Line 523 fell through and line 454 succeeded. The power had already returned `B(0, oo)` with no free symbols before `.subs(a, -3)` ran.
- **Sine limit.** In `limit(sin(1/x)**-2, x, 0)`, `Pow._eval_as_leading_term` reached `return self.func(f, e)` (`sympy/core/power.py:1701`) with `f = B(-1, 1)` and `e = -2`. The trace went through `AccumulationBounds._eval_power` (line 286, `return self.__pow__(other)`). `Limit.doit` then returned the resulting coefficient `B(0, oo)` unchanged at `sympy/series/limits.py:367–368` because the leading exponent was zero. Shifting the sine up by one gave base `B(0, 2)` and returned `B(1/4, oo)` via line 524.

For #31129 I did not test symbolic integer exponents, arbitrary endpoint assumptions or earlier releases.

## Related issues

**#31275, finding V34**, identifies the same calculation in `sympy/calculus/tests/test_accumulationbounds.py:185`, where `test_AccumBounds_pow` explicitly expects zero as the lower bound. I traced `B(-1, 3)**-2` through the same lines 527, 465 and 528 to `B(0, oo)`. The equivalent expression `(B(-1, 3)**2)**-1` produced `B(0, 9)` and then `B(1/9, oo)`.

I excluded the following candidates after tracing representative examples on master.

- **#31275 V222 and #31288 H6** use the interval handler in `sympy/sets/handlers/power.py`. For V222, `SetExpr(Interval(-1, 3))**-2` returned the same loose lower bound directly at line 76, which says `return Interval(0, oo)`. H6 concerns endpoint openness, and its inverse square of `Interval.Ropen(1, 2)` wrapped in `SetExpr` returned at line 56. **#31275 V193** went through the plotting module's `_pow_float` for a fractional exponent.
- **#10390 and #14251** discuss the gap in a reciprocal. I reproduced `B(-oo, oo)` for both `limit(1/sin(x), x, oo)` and `B(-1, 3)**-1`. Both used the odd branch at line 536. The reciprocal alone needs both infinite bounds. **#16611** involves a quotient of shifted cosines with a denominator touching zero at one endpoint, so its inverse used line 535.
- **#12336, #21565 and #28313** reached the infinite-exponent case at line 482. **#18473 and #23751** involve variable exponents tending to zero and neither trace reached line 527. **#21407** raised positive bounds to another interval and returned `B(1, 8)` at line 560.
- **#20357, #21415, #29567 and #29576** involve sums or differences of correlated oscillatory terms. None of the traced limits used the negative even branch. **#28360** concerns a tangent near a pole and returned `1/k` without that branch.
- **#31282 U7** lost sign information in `__abs__` at line 593. **#31282 L8** gave different bounds for a left-hand exponential limit without calling `AccumulationBounds.__pow__`.

I also screened **#18481** and **#14661** on the text alone. They discuss what an enclosure guarantees and how multiplication by zero works. **#11613** concerns interval addition and comparisons. None presents this power calculation.

I searched SymPy issue titles, bodies and comments for the class names, references to #31129 and PR #31131, power examples, and oscillatory limits including reciprocal trigonometric functions and results of the form `(0, oo)`. I did not search mpmath or discussions, reproduce every example in the multi-part issues, or check historical versions. The text search could miss expressions that only produce a negative even power of bounds after internal transformations.
