# SymPy #31645 · Conditioning on an empty event

All 12 failures are in SymPy. The die and Poisson queries construct probability spaces on empty domains. The normal queries take two different shortcuts before any conditional space is built. In each case the event being conditioned on has no possible outcome, so there is no distribution of total mass one on that event.

I traced the failing calls and selected controls with `sys.settrace` on clean master `3de2294ddc`, recording return lines, local variables and the division instructions executed in finite conditioning. I also replaced individual methods with raising mocks in separate runs to check dispatch. All source paths below are relative to `sympy/stats/`.

## Die · eight checks

These are `P(D > 6, D > 6)`, `P(D > 3, D > 6)`, `E(D, D > 6)`, `E(D + 10, D > 6)`, `variance(D, D > 6)`, `given(D, D > 6)`, `density(given(D, D > 6)).dict` and `E(D, D < 1)` for a fair six-sided die.

In `rv.py`, `given` calls `space = fullspace.conditional_space(condition, **kwargs)` (766) and replaces the random symbols with those of that space (769–772). The call for this die goes to **`SingleFinitePSpace.conditional_space`** in `frv.py` (478–482).

```python
domain = self.where(condition)
prob = self.probability(condition)
density = {key: val / prob
        for key, val in self._density.items() if domain._test(key)}
return FinitePSpace(domain, density)
```

The base class has identical code at 343–348. Replacing only `FinitePSpace.conditional_space` with a raising mock left `given(D, D > 6)` unchanged and recorded zero calls. Replacing the subclass method intercepted it immediately.

`ConditionalFiniteDomain._test` substitutes the face into the inequality (`val = self.condition.xreplace(dict(elem))`, 168). Both impossible conditions rejected every face. The trace showed `prob = 0`, **zero executions of the division** and `density = {}`. The returned symbol prints as `D` but compares unequal to the original. Its space is `FinitePSpace(Domain: False, {})`. For comparison, `D > 4` gave `prob = 1/3`, two divisions and weights of `1/2` each. For `B = Bernoulli("B", 0)`, the table still contains 1 with weight zero. Under `B > 0`, one division actually computed `0/0` and both probability and expectation returned `nan`.

The empty space explains all the downstream values.

- `FinitePSpace.probability` (341) uses `return sympify(sum(self.prob_of(elem) for elem in self.where(condition)))`. Both targets give an empty sum. `compute_density` (265–270) starts with `d = FiniteDensity()` and its `for elem in self.domain:` loop adds nothing.
- In `FinitePSpace.compute_expectation` (318–319) the sum runs over `zip(probs, parse_domain, bools)`. All three lists were empty. For the shifted die, `Expectation.doit` in `symbolic_probability.py` (278–281) evaluates the terms separately with `self.func(arg, condition).doit(**hints)`. Only the die reaches that empty sum, leaving 10.
- `rv_interface.py` (81) calls `cmoment(X, 2, condition, **kwargs)`. I observed `CentralMoment.doit` (`symbolic_probability.py`, 688–693) rewrite this to `Expectation((D - Expectation(D, D > 6))**2, D > 6)`. The trace showed two empty sums, first for `D` and then for `D**2`.

## Normal · one probability and two expectations

For both `N = Normal("N", 0, 1)` and `M = Normal("M", 3, 1)`, the comparison with positive infinity already evaluates to `S.false`. I intercepted `ContinuousPSpace.conditional_space` and recorded no calls in any of these three checks.

**`P(N > 0, N > oo)`.** In `symbolic_probability.py`, `Probability.doit` (104–105) combines the conditioning event and the target in one test.

```python
if given_condition == False or condition is S.false:
    return S.Zero
```

The trace showed `given_condition=False` and `condition=N > 0`. This returned 0 without calling `given`. The passing control `P(N > oo)` reached the same return with the arguments in different roles, a false target and no conditioning event.

**`E(N, N > oo)` and `E(M, M > oo)`.** `Expectation.doit` (273–274) uses `return self.func(given(expr, condition)).doit(**hints)`. In `rv.py`, `given` (729–730) discards the condition.

```python
if not is_random(condition) or pspace_independent(expr, condition):
    return expr
```

I observed `is_random(S.false) == False`, no independence test and the original variable returned by identity. A mock in `symbolic_probability` recorded `given(N, False)`. The recursive expectation has no condition and calls the original distribution's expectation (`crv.py`, `SingleContinuousPSpace.compute_expectation`, 506). Changing the mean from 0 to 3 changed the answer to 3.

## Poisson · `P(X > 0, X < 0)`

For `X = Poisson("X", 2)`, `X < 0` remains a random inequality. As in the die probability checks, `Probability.doit` (`symbolic_probability.py`, 116) runs `return Probability(given(condition, given_condition)).doit()`. In `drv.py`, `DiscretePSpace.conditional_space` (281–284) divides even when the probability is zero.

```python
density = Lambda(tuple(self.symbols), self.pdf/self.probability(condition))
condition = condition.xreplace({rv: rv.symbol for rv in self.values})
domain = ConditionalDiscreteDomain(self.domain, condition)
return DiscretePSpace(domain, density)
```

I traced two calls to `DiscretePSpace.probability` (239–241).

```python
_domain = self.where(condition).set
if condition == False or _domain is S.EmptySet:
    prob = S.Zero
```

The first call correctly found no negative counts and returned 0. The resulting space had `domain.set == S.EmptySet` and PDF `2**X*zoo/factorial(X)`. On that space the second call intersected the positive counts with the empty domain (`where`, 225–228), so it also returned 0. A raising mock on `eval_prob` recorded no calls. The invalid density never enters the answer. With `X < 1` instead, the first probability was `exp(-2)`, the domain contained 0 alone, and the same target legitimately had probability 0.

## Related issues

**Partial match with #13324.** For `v = Uniform("v", 0, 1)`, I ran both examples. In `E(v, where(v > 1/2))`, the supplied domain contains an ordinary symbol. Like `S.false`, it fails `is_random`, so `given` returns the original object at `rv.py:730` and the result is the unconditional `1/2`. The shared cause is silently treating an explicit nonrandom argument as absent. The domain itself is nonempty and is outside the documented random-expression input for `E`.

I repeated both examples and `E(N, N > oo)` on the September 2017 checkout `404d1a2735` with Python 3.13 compatibility aliases for removed standard-library APIs. Both the domain and false condition had `random_symbols(condition) == []` and returned through the corresponding guard at `rv.py:505–506`, giving `1/2` and 0. The main example `E(v, v > 1/2)` took the continuous conditioning path and gave `nan` then and 0.75 on master. The closing PR #13343 changed continuous normalization and tests, leaving the early return untouched.

I excluded the following candidates.

- **#10052, #8129 and #23230** concern unconditional Boolean targets. I traced `P(T < oo)` for an exponential to the true-target return and `P(D == 6)` to the false-target return. The extra false-conditioning assertions in `tests/test_rv.py::test_issue_10052` (362–365) came with PR #10053. They go beyond the actual issue.
- **#10003, #10104 and #19939** concern unconditional probabilities or density values outside support or at points. **#15903** starts with invalid weights supplied to `FiniteRV`. **#10936** concerns the time taken to test dice outcomes.
- **#20354** also returns an unconditional result, but I traced its two Bernoulli variables to `pspace_independent == True`, the other operand of the guard. **#6810** concerns event syntax and Boolean combinations. **#12237** asks about conditioning on a random symbol. **#17260** discusses specifying dependence and shows an integration error for a covariance constraint. **#20634** fails solving a joint equality and **#6754** reports a sorting exception during integration.
- **#29805** reproduced with `normalize=False` and `N > 0`. Its continuous code reads an unassigned local. **#31294** R3 uses equality roots, R6 concerns marginal density support and R8 raised an attribute error on a union for `E(N**2, N**2 > 1)`. D2 concerns complements (`P(Ne(X, -1))` now gave 1). D14 reaches the Poisson constructor with positive mass for `X > 2`, then `E` raised a keyword error in `compute_expectation`. The process examples there and in **#31275** use indexed process logic.

## Scope

I searched the offline SymPy titles, stats labels, bodies and comments for conditional calls, zero or impossible events, false conditions, `given_condition`, `conditional_space` and references to #31645. #31665 and #31776 are pull requests. A keyword search of mpmath items found no matching stats reports. I did not systematically search discussions, external links or differently named wrappers, or rerun every rejected example. The traces cover exact evaluation on these scalar inputs. I did not test sampling, symbolic parameters, product spaces or general conditioning on continuous equalities.
