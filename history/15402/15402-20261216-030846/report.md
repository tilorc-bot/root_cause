`solve_univariate_inequality` restricts the sign test to one period. Both `solveset` and `Piecewise` use that partial answer as if it covered the requested domain, so later positive half-waves of sine get the wrong sign in the integral.

## Where the intervals disappear

All ten failures on SymPy `3de2294ddc` share this cause. I used `sys.settrace` to record the solver's domain, critical points and return value, then the branch intervals and individual contributions in `Piecewise._eval_interval`. Line numbers below refer to that checkout.

In `sympy/solvers/inequalities.py`, `solve_univariate_inequality` documents its one-period restriction at lines 482–484. For a nonconstant periodic expression of changing sign on the real line, the relevant lines are 554–555, 579–582, 591 and 743–746.

```python
e = expr.lhs - expr.rhs
period = periodicity(e, gen)
# ...
inf, sup = domain.inf, domain.sup
if sup - inf is S.Infinity:
    domain = Interval(0, period, False, True).intersect(_domain)
    _domain = domain
# ...
solns = solvify(e, gen, domain)
# ...
rv = Intersection(
    (Union(*sol_sets)), make_real, _domain).subs(gen, _gen)
# ...
return rv if not relational else rv.as_relational(_gen)
```

For `sin(x) >= 0`, the period is correctly found to be `2*pi`. Both domain variables become `[0, 2*pi)` **before** the root search. The roots are 0 and π and the resulting set is `[0, pi]`. The real solution contains every translate by `2*k*pi` for integer `k`. Nothing in the return path restores those translates.

* The two real-domain `solveset` checks lose `5*pi/2` and `-3*pi/2`, where sine equals 1. In `sympy/solvers/solveset.py`, `_solveset` (1328–1335) uses `result = solve_univariate_inequality(f, symbol, domain=domain, relational=False)` and returns it. The call succeeds, so the fallback to a `ConditionSet` never runs.
* The finite-domain `solveset` check, based on the domain suggested in the discussion, loses `5*pi/2` too. In `solve_univariate_inequality` (518–523), the call below uses the default domain `S.Reals` for the recursive solve. I saw the outer call receive `[0, 7*pi]`, the inner call return `[0, pi]`, and the intersection leave it unchanged. With `[2*pi, 3*pi]` the result was even empty.
* The `_solve_inequality` check loses the same positive peak. In `sympy/solvers/inequalities.py` (896–901), the polynomial and rational attempts fail for sine and the fallback is `rv = solve_univariate_inequality(ie, s)`. With the report's unconstrained symbol this gave `(0 <= x) & (x <= pi)`. Substituting `5*pi/2` gives false.

```python
elif domain is not S.Reals:
    rv = solve_univariate_inequality(
    expr, gen, relational=False, continuous=continuous).intersection(domain)
```

**Experiment with the solver alone.** In a fresh process I re-executed the function from its source with just the interval in line 581 varied, clearing SymPy's cache between runs. Moving the window to `[2*pi, 4*pi)` moved both the relation and the set to `[2*pi, 3*pi]`. Even the integral of `Abs(sin(x))` over that interval changed from −2 to 2. Using `[-2*pi, 8*pi)` admitted both missing real witnesses and returned all four positive intervals on `[0, 7*pi]`. I also ran `solvify(sin(x), x, window)` directly. It found two roots in the original window and all ten multiples of π from −2π through 7π in the wider one. This isolates the loss of periods before `solvify` in these calls.

## How the integral gets 2

For finite real limits, `Integral.doit` in `sympy/integrals/integrals.py` (749–761, 794–813) substitutes a dummy with matching assumptions and rewrites the absolute value. In `sympy/functions/elementary/complexes.py`, `Abs._eval_rewrite_as_Piecewise` (700–702) returns `Piecewise((arg, arg >= 0), (-arg, True))` for a real argument. The key calls in `Integral._eval_integral` (1184–1185) and `Integral.doit` (955) are

```python
if isinstance(f, Piecewise):
    return f.piecewise_integrate(x, **eval_kwargs)
# ...
evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)
```

I observed the branch primitives `-cos(x)` and `cos(x)` with the original conditions intact. For the explicit `Piecewise` in the issue, `_intervals(x)` returned

```python
(True, [(0, pi, -cos(x), 0), (-oo, oo, cos(x), 1)])
```

In the integral the positive dummy simplifies the first condition to `x <= pi`, giving the same split on the integration range. In `sympy/functions/elementary/piecewise.py`, `Piecewise._intervals` uses the restricted relation and signals success (664–668, 694–703, 797–801).

```python
rv = _solve_inequality(r, sym)
# ...
reps[r] = s
# ...
args = [i.xreplace(reps) for i in self.args]
# ...
if default is not None:
    int_expr.append(
        (S.NegativeInfinity, S.Infinity, default, idefault))

return True, list(uniq(int_expr))
```

`Piecewise._eval_interval` (595–635) clips those intervals to the limits and gives the default branch every remaining span. It sums changes of each primitive separately.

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
# ...
sum += k
```

For the original integral the recorded split was `[(0, pi, 0), (pi, 7*pi, 1)]`. The first change is 2. The second is `cos(7*pi) - cos(pi) = 0`. The six remaining half-waves each have area 2, but the single default branch cancels their signed contributions. Additive constants on either primitive cancel within each change.

**Experiment with the branch intervals.** I temporarily replaced the output of `_intervals` for these two-branch sign tests. I took the solver's set for one period `T`, formed its union of translates by `k*T` for `k = -1, ..., 4`, and supplied those spans for branch zero followed by the original default. This finite sample covers the bounds tested here. I left the primitives, clipping and summation unchanged. The original integral then had seven contributions of 2.

| Failing check | Observed contributions | With repeated intervals |
| --- | --- | --- |
| `abs(sin)` from 0 to `7*pi` | 2 + 0 | 14 |
| Explicit `Piecewise._eval_interval` on the same bounds | 2 + 0 | 14 |
| `abs(sin)` from 0 to `7*pi/3` | 2 + 3/2 | 9/2 |
| `abs(sin)` from 0 to `3*pi` | 2 + 0 | 6 |
| `abs(sin)` from `2*pi` to `3*pi` | −2 | 2 |
| `abs(cos)` from 0 to `7*pi` | 1 + 2 + 1 + 0 | 14 |

I reran the unchanged `repro.py` with both experiments active in memory, using the wider solver window for the direct sine inequality and repeated intervals for the integrals. All 25 checks passed, compared with 10 failures on the unmodified checkout. The widened window only tests the selected points and bounds. It still omits infinitely many real solutions.

For cosine the first branch covers only `[0, pi/2]` and `[3*pi/2, 2*pi)` within the positive range. Everything from `2*pi` to `7*pi` uses `-sin(x)`. Both controls ending at `2*pi` stay within the known signs and give 4. The partial sine case adds `1 - cos(pi/3) = 1/2` to 4. The passing `periodicity(Abs(sin(x)), x)` check measures the period π of the absolute value. The sign test concerns sine itself.

## Related issues

I searched the local SymPy issue titles, bodies and comments for issue references, periodic inequalities, trigonometric comparisons in solver calls, and combinations of trigonometric functions with `Abs`, `sign`, `Piecewise` and integration. I followed links between reports and reran the examples below on the same checkout. A duplicate here can be specific to the integral, the interval calculation or the solver claim in #15402.

### Duplicate integrals and interval calculations

I traced the same one-period sign restriction in these definite integrals. The last column gives the result of repeating the branch intervals in the experiment above. The wrong totals all come from applying the default sign outside the first period of the sign test.

| Issue | Integral or interval calculation run | Master | Repeated intervals |
| --- | --- | --- | --- |
| #17791 | `Abs(sin(x))` from 0 to 4 and from 0 to `4 + 2*pi` | `3 + cos(4)` both times | `3 + cos(4)` and `7 + cos(4)` |
| #18384 | `Abs(sin(x)*cos(x))` from π to `2*pi` and from π to `3*pi/2` | 0 and −1/2 | 1 and 1/2 |
| #29072 | Same product from 0 to `2*pi` | 1 | 2 |
| #21387 | `Abs(cos(x))*sin(x)` from −π to π | 1 | 0 |
| #23223 | `Abs(cos(x))` from `-pi/2` to `pi/2`, then `Abs(sin(x))` from 0 to `3*pi` and `4*pi` | 0, 2, 4 | 2, 6, 8 |
| #25052 and #27379 | `Abs(cos(x))` from `-pi/2` to 0, also #27379's `sqrt(cos(x)**2)` | −1 for both forms | 1 for both |
| #25066 | `Abs(cos(x))` on `[-1, 0]` and `Abs(sin(x))` on `[-2*pi, 0]` | `-sin(1)` and 0 | `sin(1)` and 4 |
| #28400 | Absolute values of `sin(2*x)`, `cos(2*x)`, `sin(3*x)` from 0 to `2*pi`, then `Abs(sin(2*x))` to `3*pi/2` | 2, 2, 4/3, 1 | 4, 4, 4, 3 |
| #30319 item 1 | `Abs(sin(n*x))` from 0 to `n*pi` for 2 and 3, also `manual=True` for 3 | 2, 2/3, 2/3 | 4, 6, 6 |
| #31275 V83 | Indicator of `sin(x) >= 0` from 0 to `4*pi`, then the issue's piecewise primitive **as integrand** from `2*pi` to `5*pi/2` | π and 1 | 2π and −1 |

* #17791 was closed as a duplicate of #15402. Its proposed second value is itself short by 2. Extending by `2*pi` adds 4. Direct `Integral.evalf()` gave 6.3464, consistent with `7 + cos(4)`.
* For #18384 and #29072 the product is `sin(2*x)/2`. The trace kept only `[0, pi/2]` for its nonnegative part on the positive axis. I also reproduced #23223's product example with a real symbol. For #28400 and #30319 the sign window ends at `2*pi/n` while each absolute half-wave contributes `2/n`.
* In #21387 and #23223 the missing cosine interval to the left of zero breaks odd cancellation and even symmetry respectively. For entirely nonpositive limits in #25052, #25066 and #27379, `Integral.doit` uses a negative dummy. The one-period set then converts to `False`, leaving only the default. The explicit `Piecewise((sin(x), cos(x) >= 0), (-sin(x), True))._eval_interval(x, -pi/2, 0)` from #25052 also gave −1.
* #31275 V83 quotes exactly the incomplete `_intervals` tuple reproduced above. The current assertion in `sympy/functions/elementary/tests/test_piecewise.py`, `test__intervals` (1197–1199), expects that tuple. Both of V83's integral examples use the same condition and lose the positive interval starting at `2*pi`.

### Duplicate inequalities

I ran `solveset` over the reals for each comparison below. The trace showed the same restriction to `[0, 2*pi)` at line 581. The last column is a point satisfying the original inequality that was missing on master and present when I widened the window to `[-2*pi, 8*pi)`. These duplicate the incomplete real set reported in #15402.

| Issue and scope | Comparison | Master | Missing point |
| --- | --- | --- | --- |
| #10033, comment 362829395 | `sin(x) <= 0` | `{0} ∪ [pi, 2*pi)` | `7*pi/2` |
| #10140 | `cos(x) < 0` | `(pi/2, 3*pi/2)` | `3*pi` |
| #13290, first example | `cos(x) < 1/2` | `(pi/3, 5*pi/3)` | `3*pi` |
| #18346 and #27573 | `sin(x) > 0` | `(0, pi)` | `5*pi/2` |
| #19997 | `sin(x) < cos(x)` | `[0, pi/4) ∪ (5*pi/4, 2*pi)` | `4*pi` |
| #20745, comment 758130795, In [7] | `cos(x) > 0` | `[0, pi/2) ∪ (3*pi/2, 2*pi)` | `4*pi` |

**#31286 I3** duplicates the finite-domain check. For `sin(x) > 0` on `[2*pi, 3*pi]`, both `solve_univariate_inequality` and `solveset` returned the empty set. Moving the window to the next period gave `(2*pi, 3*pi)` in `solveset`. The lower-level solver also gave just `(0, pi)` on `[0, 4*pi]` and the empty set for `cos(x) < 0` on `[-pi, 0]`. In each trace the inner call on the reals had already discarded the solutions before intersection. I saw the same loss in #23223's `cos(x) > 0` on `[-pi/2, pi/2]`, which returned only `[0, pi/2)`.

### Same cause with a different symptom

* **#10006, comment 1843359121.** I ran `integrate(abs(sin(x)), x)` for real `x`. The indefinite path uses `ok, abei = self._intervals(x)` in `Piecewise._eval_integral` (451). It got just `[0, pi]` and a default and returned `cos(x) + 4` for all `x > pi`. I differentiated and got −1 at `5*pi/2` instead of 1. Repeated intervals put `10 - cos(x)` there. This concerns a primitive's validity across the real line.
* **#20755.** For `U = stats.Uniform('U', -1, 1)`, both `stats.E(Abs(cos(U)))` and `stats.E(Abs(1/cos(U)))` gave 0. In the nested `Piecewise._eval_integral`, the cosine test omitted the negative half of the support, so the two halves cancelled. Repeating the intervals gave `sin(1)` and `log((1 + sin(1))/(1 - sin(1)))/2`, respectively. These are expectations computed via another layer of piecewise integration.
* **#26068.** I integrated `sqrt(Abs(cos(2*x)))` from 0 to `2*pi`. The trace stopped the nonnegative cosine intervals at π. The returned sum included `Integral(sqrt(-cos(2*x)), (x, pi, 2*pi))`, and `evalf(3)` gave `3.59 + 1.2*I`. Repeating the intervals restricted the `sqrt(-cos(2*x))` branch on that half to `[5*pi/4, 7*pi/4]`, where cosine is nonpositive. The error here is a complex-valued integrand inside a partly evaluated answer.

### Exclusions and limits

* **#14052** reported the default itself changing to `-cos(x)`. I saw `cos(x)` preserved and got 4 over `[0, 2*pi]`. **#13207** concerned the period of the absolute value, which returned π even with `check=True`.
* **#15457** and **#21166** use linear guards. The former gave `2*E - 2` after substituting 1 and 3 for the bounds. The latter split at zero and gave 0. **#31760** concerns a jump in an erf primitive without a periodic sign test. **#25123** concerns a sign in Meijer G expansion. The later squared-sine example in #25052 gave `a/2 - sin(2*a*k)/(4*k)` with no periodic inequality.
* **#9642** and **#9721** reported unbounded answers admitting invalid points. I got a `ConditionSet` for #9642's default domain and the documented single-period answers for #9721's lower-level calls. **#10047** gave all reals for `sin(x) < 2` through the range test. For #10033 the strict lower endpoint for `sin(x) > 0.709` and the three intervals for the sine sum were correct within one period. Only the separate `solveset` complaint is linked.
* The periodic comparison in **#8373**, **#20101**, **#21858** and the Boolean example in #13290 raised the explicit periodic `as_set` guard in `sympy/logic/boolalg.py` (211–219). It rejects nontrivial periodic sets even if they cover every period. **#9849** gave the correct empty set. **#16877** concerns an equation system losing a family of roots.
* **#27234** and the symbolic phase example in #23223 left integrals unevaluated after `_intervals` signalled failure. **#14858** also stayed unevaluated. **#20449** exceeded my 20-second untraced limit on the floating-point `Max` example, so I could not establish the same failure. **#20872** and the tangent, secant and cosecant cases in #20755 raised a comparison error at `zoo`. I did not establish that missing periods caused those errors. The acot case had no period.
* **#6227** mentions the now passing integral to `2*pi`, and **#23025** compares precision on the correct integral to 4. **#22935** and **#13205** concern determining periods. **#19718** gave `(10, oo)` for a nonperiodic step. The sine example in **#25697** concerned missing boundaries within one period. I got both boundaries.
* **#16046** reports an exponential integral, and its product comment shows an unevaluated integral. **#15730** also reports unevaluated primitives. **#23397** relies on external examples unavailable in the copy. **#24127** concerns differentiation and limits, **#29850** a numeric comparison, and **#14566** set representation.

I checked the indicated examples on master only. I did not bisect historical versions, exhaust symbolic frequencies, investigate every item of the larger reports, or run the full SymPy test suite. An earlier attempt to pass many translated intervals through a single Boolean disjunction hit my 13-second limit on the main example. The interval experiment above bypassed Boolean conversion and establishes the effect of the missing spans on the finite ranges tested. I did not search mpmath, pull requests, separate discussions or external links for further matches.
