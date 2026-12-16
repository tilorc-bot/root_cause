SymPy constructs an empty probability space for the die because the filter rejects every outcome before normalization can run. For the normals, the comparison with infinity has already evaluated to false. Conditional probability explicitly returns zero in that case, while conditional expectation discards the condition and computes the original mean.

I traced all 11 failures with `sys.settrace` on SymPy `3de2294ddc`, recording the branches and local values below. The conditions in these checks describe empty events. Restricting a probability measure to such an event gives total mass zero, so dividing by that mass cannot produce a conditional law.

## Eight die failures

For `D = Die("D", 6)`, both `D > 6` and `D < 1` remain relations containing the random variable. In `sympy/stats/rv.py:764–772`, `given` calls `space = fullspace.conditional_space(condition, **kwargs)` and substitutes the new space’s random symbols into the expression.

The traced call entered **`SingleFinitePSpace.conditional_space`** in `sympy/stats/frv.py:478–482`. The issue quotes the nearly identical `FinitePSpace.conditional_space` at lines 343–348. I temporarily made that base method raise on entry and all eight die calls still returned their original results, with zero calls to the stub.

```python
domain = self.where(condition)
prob = self.probability(condition)
density = {key: val / prob
        for key, val in self._density.items() if domain._test(key)}
return FinitePSpace(domain, density)
```

I inspected `pspace(D).where(condition)`, tested each original density key with `domain._test`, and recorded `prob` and `density` at the return. The table shows just the outcome values for the keys.

| Condition | Probability | Outcomes passing the filter | New weights |
| --- | ---: | --- | --- |
| `D > 6` | 0 | none | `{}` |
| `D < 1` | 0 | none | `{}` |
| `D > 4` | 1/3 | 5, 6 | `{5: 1/2, 6: 1/2}` |
| `B > 0` for `B = Bernoulli("B", 0)` | 0 | 1 | `{1: nan}` |

The Bernoulli control isolates the effect of the filter. Its listed outcome of weight zero survives, so `val / prob` evaluates to `0/0` and `P(B > 0, B > 0)` gives `nan`. For the two impossible die conditions, the comprehension never evaluates the division. The returned `FinitePSpace` has an empty domain and no weights.

The eight failures follow from evaluating different expressions on this empty space.

* **Die self-conditioning and both failing Die probability checks.** `Probability.doit` reevaluates the event via `return Probability(given(condition, given_condition)).doit()` (`sympy/stats/symbolic_probability.py:116`). In `FinitePSpace.probability` (`frv.py:341`), `return sympify(sum(self.prob_of(elem) for elem in self.where(condition)))` sums over no outcomes and gives zero. For comparison, `P(D > 6, D > 5)` also gives zero, but only the queried event is empty there. The conditioned space has weight one on face 6.
* **Die mean and both Shifted die mean failures.** The trace reached `FinitePSpace.compute_expectation` (`frv.py:311–319`) with `probs = []`. Its sum over `zip(probs, parse_domain, bools)` is zero. For the shifted means, `Expectation.doit` splits the sum after conditioning (`symbolic_probability.py:278–281`). Only the die term reaches the empty sum. The constants survive as 10 and −2.
* **Die variance.** `variance` calls `return cmoment(X, 2, condition, **kwargs)` (`sympy/stats/rv_interface.py:81`). I evaluated `CentralMoment(D, 2, D > 6).rewrite(Expectation)` and got `Expectation((D - Expectation(D, D > 6))**2, D > 6)`. The trace showed two empty sums, first for `D`, then for `D**2` after the inner mean evaluated to zero.
* **Die density.** In `FinitePSpace.compute_density` (`frv.py:265–270`), `d = FiniteDensity()` is populated by `for elem in self.domain:`. The loop runs zero times, leaving `d.dict` empty.

As a control I temporarily substituted the space for `D > 4` at the return of the single-die method. The same calls for the mean, shifted mean with +10, variance and density then gave `11/2`, `31/2`, `1/4` and the two equal weights above. All three normal failures persisted.

## Normal probability returns zero for a false condition

For `N = Normal("N", 0, 1)` and `M = Normal("M", 3, 1)`, I checked that both `(N > oo) is S.false` and `(M > oo) is S.false` hold before calling the stats functions. In `sympy/stats/symbolic_probability.py:104–105`, `Probability.doit` treats a false conditioning event just like a false queried event.

```python
if given_condition == False or condition is S.false:
    return S.Zero
```

For `P(N > 0, N > oo)` the trace showed `condition=N > 0` and `given_condition=False` at the return. Execution never reached `given`. For `P(N > oo)` it showed `condition=False` and `given_condition=None`, where zero is correct. Explicitly passing `S.false` and `S.true` as the second argument of `P(N > 0, ...)` gave 0 and 1/2 respectively.

## Both normal means ignore the false condition

In `sympy/stats/symbolic_probability.py:273–274`, `Expectation.doit` passes the false condition to `given` and then evaluates a new expectation without a condition.

```python
if condition is not None:  # If there is a condition
    return self.func(given(expr, condition)).doit(**hints)
```

In `sympy/stats/rv.py:729–730`, `given` returns immediately because `S.false` contains no random symbols. The independence test is short-circuited.

```python
if not is_random(condition) or pspace_independent(expr, condition):
    return expr
```

I measured `is_random(S.false) == False` and verified by identity that `given(M, M > oo) is M` and similarly for `N`. The returned means 3 and 0 are exactly the unconditional means. Temporarily replacing the `given` binding in `symbolic_probability` with a function returning 17 made both means 17. The normal probability stayed zero and made no call to that function. Neither path attempts continuous normalization.

## Related issues

**#13324, second example only, shares the cause of the normal means.** With `v = Uniform("v", 0, 1)` and `d = where(v > 1/2)`, I got `is_random(d) == False`, `given(v, d) is v` and `E(v, d) == 1/2`. The trace hit the same return at `rv.py:730`. The substitution of 17 above also changed this result to 17. Here the input is a domain object outside the documented form of an event expression. Both inputs lose the condition because `given` treats any nonrandom condition as irrelevant. I classified this as a shared cause because handling a false Boolean would leave the domain case open.

I also ran both examples at `51e8f80271`, just before the merge closing #13324, with Python 3.13 compatibility shims for removed standard library APIs. Both the domain and the false condition had empty `random_symbols` lists and returned through the historical equivalent at `rv.py:505–506`. The main example `E(v, v > 1/2)` took the conditional-space path and gave `nan` then and 0.75 on master. That separate integration problem is excluded.

### Other candidates ruled out

* **#10052 and #8129** reported errors evaluating unconditional Boolean queries. I got 1 for `P(X < oo)` and 0 for `P(X > X)` with an exponential `X`. The regression test named for #10052 (`sympy/stats/tests/test_rv.py:358–365`) also asserts zero for `P(X < 2, X > oo)`. I traced that call to the same branch for a false conditioning event. The issue itself reports only `P(X < oo)`.
* **#10003 and #19939** concern unconditional probabilities outside the support and at a continuous singleton respectively. I got zero for `P(X < -1)` and `P(Eq(N, 0))` through ordinary probability evaluation. **#23230** uses Python equality in the queried event. `P(D == 6)` reached line 105 with no conditioning argument.
* **#10936** concerns the cost of testing outcomes when conditioning dice. **#15903** concerns user-supplied invalid weights in `FiniteRV`. Neither reports an empty conditional law.
* **#20354** also reaches `rv.py:730`, but its Bernoulli condition is random and independent of the query. I reproduced `11/10000`, the correct marginal probability. **#12237** concerns conditioning on a random symbol itself.
* **#29805** requires `normalize=False` on a continuous or product space. I reproduced the unassigned local variable with `pspace(N).conditional_space(N > 0, normalize=False)`.
* **#31294** includes several superficially similar cases. I traced R3 to the equality solver, R6 to a continuous density after conditioning on a positive half-line, R8 to an exception on a union of intervals, and D14 to an unsupported expectation call on an infinite discrete space. D12 gave `{}` for invalid hypergeometric parameters without any conditioning. **#31275** discusses other incorrect stats assertions, including indicator expectations and process probabilities, but does not report the assertions about conditioning on `X > oo` in `test_issue_10052`.

### Scope

I searched issue titles, bodies and comments in both local trackers using stats labels, API and class names, conditional query patterns, and terms for impossible or zero-probability events. I reviewed the matching titles and selected examples, without reproducing every match or systematically searching pull requests and discussions. I did not test sampling, symbolic support sizes, product-space conditioning or general conditioning on continuous level sets. The conclusions here concern the empty events in the checks.
