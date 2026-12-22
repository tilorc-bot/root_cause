SymPy uses the solutions of a trigonometric inequality in one period as if they covered the requested domain. In `Piecewise` integration this assigns the wrong branch outside that period, sometimes giving negative area for a nonnegative integrand. The same restriction accounts for all 14 failing checks on master `3de2294ddc`.

## Where the solutions disappear

In `sympy/solvers/inequalities.py`, `solve_univariate_inequality` documents a one-period limitation for trigonometric inequalities. For the sign-changing expressions here, the range tests leave `rv` unset. Lines 554–555, 579–582, 591 and 743–746 show the domain used to find roots and assemble the answer.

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

Both domain variables now denote `[0, period)`. I traced the calls, arguments and returns with `sys.settrace` on the clean checkout. For `cos(x) >= 0`, the period was `2*pi` and `solvify` found both roots `pi/2, 3*pi/2` in that window. The solver returned `[0, pi/2] ∪ [3*pi/2, 2*pi)`. At `-pi/4` the original relation is true but the returned condition is false. The loss already occurs in the choice of domain, before root finding.

Three uses of that partial answer explain the failures.

* **Cosine inequality, symmetric domain.** Lines 518–520 of `solve_univariate_inequality` handle an explicit domain by calling the solver with its default domain first.
  ```python
  elif domain is not S.Reals:
      rv = solve_univariate_inequality(
      expr, gen, relational=False, continuous=continuous).intersection(domain)
  ```
  For `cos(x) > 0` the nested call returned `[0, pi/2) ∪ (3*pi/2, 2*pi)`. Intersecting with `[-pi/2, pi/2]` left only `[0, pi/2)`. Even a requested interval shorter than a period loses its negative half.
* **Shifted solveset, fixed phase.** In `sympy/solvers/solveset.py`, `_solveset` (1328–1335) passes the set through directly.
  ```python
  result = solve_univariate_inequality(
  f, symbol, domain=domain, relational=False)
  # ...
  return result
  ```
  The trace showed `sin(x + pi/4) >= 0`, equivalent to the shifted cosine condition. The answer `[0, 3*pi/4] ∪ [7*pi/4, 2*pi)` excludes `-7*pi/4`, where the cosine is 1. With symbolic phase the solver instead leaves a valid `ConditionSet`.
* **Cosine inequality, isolated relation, and all the integration failures.** For these nonpolynomial expressions, `_solve_inequality` in `sympy/solvers/inequalities.py` (898–901) takes this fallback.
  ```python
  try:
      rv = reduce_rational_inequalities([[(expr, ie.rel_op)]], s)
  except PolynomialError:
      rv = solve_univariate_inequality(ie, s)
  ```
  I observed the same single-period relation leaving both functions. For the direct strict inequality check, substituting `-pi/4` gave `False`. The non-strict inequalities used in integration lose the same interior points.

## How the integral gets its sign

In `sympy/integrals/integrals.py`, `Integral.doit` rewrites the real absolute values (794–801) and takes different paths for indefinite and definite integrals (807–813).

```python
function = (function.xreplace({xab[0]: xr})
    .rewrite(Piecewise).xreplace({xr: xab[0]}))
# ...
if isinstance(function, Piecewise):
    if len(xab) == 1:
        antideriv = function._eval_integral(xab[0],
            **eval_kwargs)
    else:
        antideriv = self._eval_integral(
            function, xab[0], **eval_kwargs)
```

For definite integrals, `Integral._eval_integral` (1184–1185) uses `return f.piecewise_integrate(x, **eval_kwargs)`. Back in `doit` (955), `evalued_pw = piecewise_fold(Add(*piecewises))._eval_interval(x, a, b)`. The cosine branches have the correct individual primitives, `sin(x)` and `-sin(x)`.

Both paths use `Piecewise._intervals` in `sympy/functions/elementary/piecewise.py`. Its nested `_solve_relational` (668, 690) accepts the returned Boolean combination as solved. Lines 696–703 replace the original predicates.

```python
rv = _solve_inequality(r, sym)
# ...
return True, rv
# ...
for r in keys:
    ok, s = _solve_relational(r)
    if ok != True:
        return False, ok
    reps[r] = s
# ...
args = [i.xreplace(reps) for i in self.args]
```

For the **piecewise cosine** checks, `_intervals` returned the following list for the branch primitives.

```text
(True, [(0, pi/2, sin(x), 0), (3*pi/2, 2*pi, sin(x), 0),
        (-oo, oo, -sin(x), 1)])
```

The default now covers every negative input. In `Piecewise._eval_interval` (595, 604–612, 623–633), `i` indexes that list. The default takes every still-unassigned segment.

```python
ok, abei = self._intervals(x)
# ...
done = [(lo, hi, -1)]
oo = S.Infinity
for k, p in enumerate(pieces):
    if p[:2] == (-oo, oo):
        # all undone intervals will get this key
        for j, (a, b, i) in enumerate(done):
            if i == -1:
                done[j] = a, b, k
        break  # nothing else to consider
# ...
for a, b, i in done:
    # ...
    k = abei[i][-2]._eval_interval(x, a, b)
    if k is Undefined:
        return Piecewise((sum, hi <= upto), (Undefined, True))
    else:
        sum += k
```

I recorded `done` and the contributions to the sum. For limits of one sign, `Integral.doit` (749–754) uses a positive or negative dummy. Thus a condition confined to nonnegative values can simplify to `False` for the negative dummy, or lose a redundant lower bound for the positive one.

| Failing checks | Observed split and result |
|---|---|
| Absolute cosine, symmetric interval and direct piecewise evaluation | `done = [(-pi/2, 0, 2), (0, pi/2, 0)]`. The two contributions were −1 and +1, giving 0. |
| Absolute cosine, negative half | The solver returned `False` for the negative dummy. Only `-sin(x)` remained, giving −1. |
| Absolute sine, upper bounds `3*pi` and `4*pi`, and third period alone | The positive dummy satisfied only `x <= pi`. The primitive `-cos(x)` gave 2 up to π. Then `cos(x)` gave 0 or 2 for the entire remainder, and −2 on the third period alone. |
| Sine cosine product, whole and second half | The sign test has period π. The condition became `x <= pi/2`. The primitives `sin(x)**2/2` and its negative contributed 1/2 each on the two segments of the full integral. The negative branch alone gave 0 on `[pi, 2*pi]`. |

For the two **cosine primitive** slopes, `Piecewise._eval_integral` (451, 458, 460–465, 482) instead starts with `done = [(-oo, oo, -1)]` and integrates each selected expression with `anti = integrate(abei[i][-2], x, **kwargs)`. The traced first and last segments selected `-cos(x)`. The primitive there is `-sin(x)` or `4 - sin(x)`, so both slopes are `-sqrt(2)/2`. The points are strictly inside the segments. Choices at discontinuities cannot explain these signs.

## Experimental check

I reran the unchanged script with a temporary Python wrapper around `solve_univariate_inequality`. On real-domain calls it took the original set result and included copies translated by one period in either direction, skipping negative copies for positive dummies. For plain cosine with a real or positive variable I kept only `[-pi/2, 5*pi/2]` to limit the number of Boolean terms. I converted to a relation only after this step when requested. Explicit-domain calls still performed the original intersection. I left integration, root finding and the check values unchanged.

All 30 checks passed in that run, compared with 14 wrong results on the clean tree. Larger experimental unions hit the script's time limits, and clipping the negative dummy's cosine set as well left that integral unevaluated. This finite experiment tests the missing intervals at the sampled points only. I did not establish a global primitive, test arbitrary periods or symbolic bounds, investigate the historical exceptions further, or run the full SymPy suite.

## Related issues

I searched SymPy issue titles, bodies and comments for references to this issue and the matches below, trigonometric absolute values and square roots, periodic inequalities, `Piecewise`, solver calls and integration examples. I reran the following inputs on master with a wrapper logging the inequality and returned set or relation. Variables in the tables are real integration or solving variables, including SymPy's internal dummies. “Repeated” refers to the finite experiment above.

### Duplicates

These reproduce the same branch selection error in definite integrals or the same loss of solutions in an explicitly bounded inequality from #23223.

| Issue and input | Evidence |
|---|---|
| #15402, absolute sine to `7*pi` | The solver kept only `x <= pi`. The integral was 2 instead of 14. |
| #17791, absolute sine to 4 and `4 + 2*pi` | Both gave `3 + cos(4)` with the same cutoff at π. Repeating the intervals gave `7 + cos(4)` for the latter. The added two lobes contribute 4, even though the report adds only 2. |
| #18384 and #29072, absolute sine-cosine product | The cutoff was `pi/2` in both. I got 0 on `[pi, 2*pi]` for #18384, with quadrant contributions `1/2, 1/2, -1/2, 1/2` across the full range. #29072 gave 1 on `[0, 2*pi]`, exactly the last example here. |
| #21387, `sin(x)*Abs(cos(x))` on `[-pi, pi]` | The same cosine intervals gave 1 for this odd integrand. The extra sine factor leaves the branch condition unchanged. Repeating the intervals gave 0. |
| #25052 and #27379, absolute cosine on `[-pi/2, 0]` | Both gave −1, including the square-root form in #27379. The negative dummy made the cosine condition false. The separate Meijer G example in #25052 has no such sign test. |
| #25066, absolute cosine on `[-1, 0]` and absolute sine on `[-2*pi, 0]` | Both tests became false, giving `-sin(1)` and 0. Repeating the sine intervals gave 4. |
| #28400, absolute sine and cosine with scaled arguments | On `[0, 2*pi]`, frequencies 2 and 3 for sine gave 2 and `4/3`, with cutoffs `pi/2` and `pi/3`. Cosine at frequency 2 gave 2 with intervals confined to `[0, pi)`. Sine at frequency 2 to `3*pi/2` gave 1. Scaling shortens the solver's window. |
| #30319, example 1 | The frequency-2 example is identical to #28400. For `Abs(sin(3*x))` to `3*pi` I got `2/3` instead of 6 with both default and manual integration. Both used `x <= pi/3`. |
| #31275, V83 | `_intervals` reported success with `-cos(x)` only on `[0, pi]` and default `cos(x)`. I got π for the sine sign indicator on `[0, 4*pi]` and 1 for the stated piecewise cosine on `[2*pi, 5*pi/2]`. Repeating the intervals gave `2*pi` and −1. This directly tests the erroneous interval list. |
| #31286, I3 | For `sin(x) > 0`, both the explicit-domain solver and `solveset` gave the empty set on `[2*pi, 3*pi]`. The former gave only `(0, pi)` on `[0, 4*pi]` and missed all of `cos(x) < 0` on `[-pi, 0]`. I saw the same recursive intersection with the first period in each call. |

### Shared cause

The following reports concern complete solution sets across **all** real periods. This is a wider requirement than evaluating a bounded integral or inequality. The symbolic-phase `solveset` complaint here concerned an exception. It is the additional fixed-phase check that demonstrates the incomplete set. In each row I ran `solveset` over the reals and checked membership. The logged one-period answer omitted a point satisfying the input.

| Issue | Inequality | Returned set | Missing point |
|---|---|---|---|
| #10033, comment 362829395 | `sin(x) <= 0` | `{0} ∪ [pi, 2*pi)` | `-pi/2` |
| #10140 | `cos(x) < 0` | `(pi/2, 3*pi/2)` | `-pi` |
| #13290, first example | `cos(x) < 1/2` | `(pi/3, 5*pi/3)` | `-pi` |
| #18346 and #27573 | `sin(x) > 0` | `(0, pi)` | `5*pi/2` |
| #19997 | `sin(x) < cos(x)` | `[0, pi/4) ∪ (5*pi/4, 2*pi)` | `-pi/2` |
| #20745, comment 758130795 | `cos(x) > 0` | `[0, pi/2) ∪ (3*pi/2, 2*pi)` | `-pi/4` |

I excluded the endpoint rounding claim in #10033 (both bounds were strict here), the Boolean conversion in #13290 (now raises `NotImplementedError`) and the main subset question in #20745 (an unresolved set).

Two other inputs reach the cosine error indirectly.

* **#20755.** For `U = Uniform('U', -1, 1)`, both `E(Abs(cos(U)))` and `E(Abs(1/cos(U)))` gave 0. Both used the same truncated cosine intervals. Repeating them gave `sin(1)` and `log((1 + sin(1))/(1 - sin(1)))/2`, respectively. This is a probability calculation with a density and several separate claims about other functions.
* **#27050.** The substitution in the report gave `sqrt(cos(u)**2)*cos(u)/(1 + sin(u)**2)`. Integration on `[-pi/2, pi/2]` followed by simplification gave 0 and logged the same missing negative cosine interval. Repeating the intervals gave 1.30129028456857 numerically, agreeing with `(sqrt(2) - 1)*pi`. The original algebraic integral only encounters this sign condition after substitution. I linked the wrong result alone, excluding the performance and manual integration questions.

### Candidates excluded

* **#14052** replaced the default expression itself. Here the default remained `cos(x)` for the sine primitive and the reported integral to `2*pi` gave 4.
* **#9642 and #9721** reported spurious unbounded positive tails. I got a `ConditionSet` for the default-domain tangent call and `(0, pi/2)` for the real inequality solver. #9721 was closed accepting a representative period for that solver. **#10047** gave all reals for `sin(x) < 2`, and **#9849** gave the empty set for `Abs(sin(x)) + 1 = 0`.
* **#8373 and #21858** hit the explicit `as_set` refusal for periodic relations in my runs, including both derivative examples in #21858. **#27234** now left the symbolic integral unevaluated. Its traceback concerns comparing symbolic intersection bounds. **#25697** concerns comparing a logarithmic expression with zero. Its incidental sine example now excludes the middle of the period correctly.
* **#20755** (secant and tangent errors) and **#20872** (tangent example) involve a comparison with `zoo`. I traced the secant expectation and #20872 to substitution at a pole in `Piecewise._eval_integral` line 496. **#20449** gave 1.76754639396558 for the stated decimal coefficients within one period.
* **#13749, #16046 and #21166** gave `2*pi/sqrt(3)`, 0 and 0 respectively without invoking the trigonometric inequality solver. The nested exponential in #16046 still fails. A comment there asks about an unevaluated product integral, whose wrong value is covered by #18384. **#13207 and #22935** concern finding a smallest period. I got π for absolute sine and `2*pi` for sine. The observed sign tests use valid periods.
* On inspection, **#5677, #15730, #19738 and #14858** concern stalled or unevaluated integrals, **#24127** uses a linear branch condition in a limit, and **#25123** concerns a Meijer G sign. I found no evidence of lost periodic branches in those claims.

I did not search mpmath, discussions, external links or attachments, or reconstruct earlier versions of the related reports. The text search may have missed equivalent forms or callers that introduce periodic conditions internally. I checked only the specified parts of the longer reports.
