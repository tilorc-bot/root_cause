`Piecewise._intervals` treats the solution of `cos(t) >= 0` on one period as a complete description of the real line. The default branch then supplies the wrong sign wherever cosine is positive outside that period. This accounts for all five wrong definite integrals and both wrong slopes in #21387.

## Where the sign changes

I traced the checks on SymPy `3de2294ddce790c550e4439ec7a61b4a0c094bfd`. In `sympy/integrals/integrals.py`, `Integral.doit` (794–813) rewrites the integrand using a real dummy and folds the product into the branches. The real case of `Abs._eval_rewrite_as_Piecewise` in `sympy/functions/elementary/complexes.py` (700–702) is exact.

```python
if arg.is_extended_real:
    return Piecewise((arg, arg >= 0), (-arg, True))
```

Writing `g = sin(t)*cos(t)`, the folded expression is `Piecewise((g, cos(t) >= 0), (-g, True))`. The two integration paths use this condition at different stages.

* **Definite.** `Integral._eval_integral` (1183–1185) uses `return f.piecewise_integrate(x, **eval_kwargs)`. This integrates each branch separately, retaining its condition (`sympy/functions/elementary/piecewise.py`, 336–337). With `h = sin(t)**2/2`, I saw `Piecewise((h, cos(t) >= 0), (-h, True))` enter `Piecewise._eval_interval` from `Integral.doit` line 955. Both branch derivatives are correct. This path never evaluates the continuous antiderivative shown in the issue comment.
* **Indefinite.** `Integral.doit` (808–810) calls `function._eval_integral` directly. Here `Piecewise._eval_integral` partitions the **integrand** first, then integrates each selected expression and joins the primitives at the cuts (449–501).

Both methods call `ok, abei = self._intervals(x)` in `piecewise.py` (595 and 451). In `Piecewise._intervals`, the nested `_solve_relational` asks for a solution without passing any integration limits. The following excerpts (667–670, 690, 696–703, 797–801) show how a successful answer replaces the original condition and how the fallback is recorded.

```python
try:
    rv = _solve_inequality(r, sym)
except NotImplementedError:
    return False, 'Unable to solve relational %s for %s.' % (r, sym)
# ...
return True, rv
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

```python
if default is not None:
    int_expr.append(
        (S.NegativeInfinity, S.Infinity, default, idefault))

return True, list(uniq(int_expr))
```

In `sympy/solvers/inequalities.py`, `_solve_inequality` falls back to `rv = solve_univariate_inequality(ie, s)` (896–901). That routine documents its one-period restriction (482–484). I traced `period = periodicity(e, gen)` (555) to `2*pi` and the default real domain to `Interval.Ropen(0, 2*pi)` at lines 579–582.

```python
inf, sup = domain.inf, domain.sup
if sup - inf is S.Infinity:
    domain = Interval(0, period, False, True).intersect(_domain)
    _domain = domain
```

For a real symbol, the solution covers only `[0, pi/2]` and `[3*pi/2, 2*pi)`. In particular, at `-pi/4` the original condition holds and the replacement fails. The error is accepting this restricted answer as exhaustive. The period itself is correct.

## Evidence from the checks

I logged solver returns and traced the local interval lists and contributions in both Piecewise methods. For either symbol on `[-pi, pi]`, the definite path returned the following from `_intervals` (renaming the dummy and abbreviating the expressions).

```text
(True, [(0, pi/2, h, 0), (3*pi/2, 2*pi, h, 0), (-oo, oo, -h, 1)])
```

Both consumers assign remaining gaps to the default. In `_eval_interval` (603–618, 629–634) the relevant lines are

```python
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
```

The indices in the traced `done` list refer to the three tuples above. I obtained `[(-pi, 0, 2), (0, pi/2, 0), (pi/2, pi, 2)]`. The increments were `0, 1/2, 1/2`. Using `-h` across the whole negative half loses the cut at `-pi/2` and changes that half's contribution from `-1` to `0`. With the reporter's linear inequalities, the cuts at both cosine zeros survive and the three increments are `-1/2, 0, 1/2`.

| Other check | Observed branch selection and consequence |
| --- | --- |
| `[-pi, 0]` | `Integral.doit` (749–761) uses a negative dummy. I called the solver with that assumption. With `relational=False` I still got the two nonnegative intervals. The conversion `rv.as_relational(_gen)` in `inequalities.py` (746) gave `False` for the negative dummy. Only `-h` survived, giving 0 instead of −1. |
| `[0, pi]` and `[2*pi, 3*pi]` | Both use a positive dummy. The first interval gets the correct split and gives 1. On the shifted interval only `-h` remains, giving 0 instead of 1. |
| `[-pi/4, pi/4]` | Cosine stays positive. The spurious cut at zero gives two increments of `1/4` instead of cancellation. |
| Four slopes | `_eval_integral` starts with `done = [(-oo, oo, -1)]` (458). It selected `-g` throughout both outer tails, producing `-h` there. At `-pi/4` and `9*pi/4` this reverses the slope. At `-3*pi/4` cosine really is negative, and at `pi/4` the first branch applies correctly. |

As a controlled experiment I wrapped `_solve_inequality` in memory, changing only the answer for `cos(t) >= 0` to the two intervals `[-pi/2, pi/2]` and `[3*pi/2, 5*pi/2]`. They cover every positive-cosine region needed by these checks. With the original branch expressions, integration routines and bounds, **all 11 checks passed**. This finite experiment says nothing about correctness arbitrarily far along either tail. I did not test general symbolic bounds, complex integration paths, older releases or the full suite.

## Related issues

I searched the local SymPy issue titles, bodies and comments for combinations of integration, trigonometric functions, `Abs`, squared radicals, sign functions, `Piecewise`, periodic inequalities and `_intervals`. I followed cross-references and checked selected pull request references for other issue numbers. I reran the examples below on the same commit with wrappers logging `_solve_inequality`, the intervals and their caller. I count an absolute trigonometric integral or primitive as a duplicate when it selects the default on a missing repetition of the sign condition. The two other reports concern different operations that depend on the same partition.

### Duplicates

The table gives the integrands and bounds I used with `integrate` or `Integral.doit()`. On nonnegative limits I describe the intervals after restricting to the integration range. Every repeated positive half-wave of `sin(k*x)` contributes `2/k` to the absolute integral, but gets counted with the opposite sign if omitted.

| Issue | Result and evidence |
| --- | --- |
| #10006, comment 1843359121 | For real `x`, `integrate(abs(sin(x)), x)` used only `[0, pi]` for the positive branch in `_eval_integral`. Its last piece `cos(x) + 4` has derivative −1 at `5*pi/2`, where the integrand is 1. This duplicates the antiderivative claim. |
| #15402 | `Abs(sin(x))` on `[0, 7*pi]` gave 2 instead of 14. Only the first positive half-wave was retained. |
| #17791 | The same partition gave `3 + cos(4)` for both upper bounds 4 and `4 + 2*pi` starting at 0. The additional period contributes 4, so the latter should be `7 + cos(4)`, correcting the report's arithmetic. |
| #18384 and #29072 | For `Abs(sin(x)*cos(x))`, the sign condition has period `pi`. Only `[0, pi/2]` survived, losing `[pi, 3*pi/2]`. I got 0 instead of 1 on `[pi, 2*pi]` and −1/2 instead of 1/2 on that missing quarter (#18384), and 1 instead of 2 on `[0, 2*pi]` (#29072). Each quarter integrates to 1/2. |
| #23223 | `Abs(cos(x))` on `[-pi/2, pi/2]` gave 0 instead of 2 with exactly the cosine intervals in #21387. Its real primitive starts with `-sin(x)` for `x <= 0`. I also got 2 and 4 instead of 6 and 8 for `Abs(sin(x))` from 0 to `3*pi` and `4*pi`, and 1 instead of 2 for the product in the last example. Their partitions matched #15402 and #29072 respectively. |
| #25052 and #27379 | `Abs(cos(x))` from `-pi/2` to 0 gave −1 instead of 1. The negative dummy made the restricted relation false and left only `-sin(x)` as branch primitive. I saw the same for #27379's `sqrt(cos(x)**2)`. |
| #25066 | Both negative-dummy relations became false. `Abs(cos(x))` on `[-1, 0]` gave `-sin(1)` instead of `sin(1)`, and `Abs(sin(x))` on `[-2*pi, 0]` gave 0 instead of 4. |
| #26068 | For `sqrt(Abs(cos(2*x)))`, the sign intervals stopped at `pi`. SymPy integrated `sqrt(-cos(2*x))` throughout `[pi, 2*pi]`, giving about `3.59 + 1.2*I` for the whole integral from 0. Supplying the missing positive intervals split that last term into three real pieces. On `[-10, 10]` the same default covered both outer tails. The wrong integral split is already visible before numerical evaluation. |
| #27050 | The substitution produced `sqrt(cos(u)**2)*cos(u)/(1 + sin(u)**2)`. On `[-pi/2, pi/2]` both the default run and `heurisch=False` gave 0 with the negative half misassigned. The same cosine intervention as in #21387 gave 1.30129028456857 and `sqrt(2)*pi - pi` respectively. |
| #28400 | On `[0, 2*pi]` I got 2 for both `Abs(sin(2*x))` and `Abs(cos(2*x))`, and `4/3` for `Abs(sin(3*x))`. All should be 4. The solver retained sign intervals only from the first period of the inner function. With upper bound `3*pi/2` the double-frequency sine gave 1 instead of 3. |
| #30319, example 1 | The `n = 2` run is the first sine case of #28400. For `Abs(sin(3*x))` on `[0, 3*pi]`, both default and `manual=True` gave `2/3` instead of 6. The positive branch ended at `pi/3` in both runs. |

### Same cause, different reports

* **#20755, the two cosine expectations.** For `U = stats.Uniform('U', -1, 1)`, I got zero from both `stats.E(Abs(cos(U)))` and `stats.E(Abs(1/cos(U)))`. The density's outer Piecewise calls integration on its inner expression. There `_eval_integral` dropped the positive-cosine region left of zero. The cosine intervention gave `sin(1)` and approximately 1.22619117088352, consistent with integrating cosine and secant from 0 to 1 by symmetry. This is a nested expectation calculation with several other failure modes.
* **#31275, V83.** This challenges the interval representation itself in `sympy/functions/elementary/tests/test_piecewise.py`, `test__intervals` (1197–1199). Calling `Piecewise((-cos(x), sin(x) >= 0), (cos(x), True))._intervals(x)` reproduced its successful result with just `[0, pi]` for the first branch. Integrating that Piecewise on `[2*pi, 5*pi/2]` gave 1 instead of −1, and integrating the condition's indicator on `[0, 4*pi]` gave `pi` instead of `2*pi`. This broader test issue directly exercises the helper without any absolute value rewrite.

### Cases excluded and search limits

* **#14052** concerns a replaced default expression within one period. On master I found the correct default `cos(x)` and got 4 for the absolute sine on `[0, 2*pi]`. **#25656** drops an empty conjunction (`x >= 3` and `x <= 1`). **#24127** concerns limits and derivatives with a linear condition.
* **#16046** gave 0 for `exp(exp(I*x))` over a period without calling `Piecewise._intervals`. Comment 588385680 repeats #18384's input but reports an unevaluated integral. The current wrong value does not explain that historical symptom. **#31760** concerns a jump inside `erf(1/x)` without periodic conditions. **#25123** and the separate squared-sine example in #25052 concern Meijer G evaluation with a negative symbol.
* **#20449** gave approximately 1.76754639396558 for the posted decimal `Max` expression. Its limits lie inside one period. **#27234** and the symbolic phase example in #23223 returned unevaluated integrals with `_intervals` reporting failure. **#14858** and the absolute-value example in **#15730** also stayed unevaluated with default symbols. **#19738**, **#20117**, **#27185** and **#30163** report hangs or unevaluated radicals without evidence of an accepted, incomplete partition.
* **#20872** and the tangent case of #20755 raised a comparison with `zoo` at a pole. I traced the latter to substitution at a branch endpoint in `Piecewise._eval_integral` (496). I also excluded #20755's secant and cosecant exceptions and its nonperiodic acot case. **#18527** concerns an absolute value introduced by manual substitution. I got the correct `atan(sin(t)/2)/2` on master. **#23025** concerns numerical precision on an interval where the symbolic answer is correct.
* **#9721, #10033, #10140, #13290, #18346, #19997 and #27573** concern the inequality APIs themselves. I reproduced one-period sets for sine and cosine inequalities. The restriction is documented in `solve_univariate_inequality`. The shared error counted here is in how Piecewise interprets that output. **#31286 I3** gave me `EmptySet` for `sin(x) > 0` on `[2*pi, 3*pi]`. Its explicit-domain recursion and intersection at `inequalities.py` 518–523 are absent from the traced calls. **#21858** concerns finding zeros of a derivative, and **#13207** and **#22935** concern the period returned for expressions with absolute values or powers.

I screened text matches and inspected likely cases, without rerunning every search hit, every variant in the longer threads or historical versions. I did not search mpmath, private or external material, issue attachments or discussions outside the issue files. The issue list covers the demonstrated parts only.
