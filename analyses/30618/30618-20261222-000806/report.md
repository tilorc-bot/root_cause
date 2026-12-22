`Q.extended_real` treats the extended reals as closed under `+` and `*`, so `ask` answers True for `x + y` and `x*y` as soon as both arguments are extended real. They are not closed in SymPy: `oo + (-oo)` and `0*oo` evaluate to `nan`, which is not extended real.

Both failing checks (sum and product) have this one cause.

## Where

`sympy/assumptions/handlers/sets.py:402-404` registers a single handler for `Add`, `Mul` and `Pow`:

```python
@ExtendedRealPredicate.register_many(Add, Mul, Pow) # type:ignore
def _(expr, assumptions):
    return test_closed_group(expr, assumptions, Q.extended_real)
```

`test_closed_group` (`sympy/assumptions/handlers/common.py:118-124`) queries the predicate on each argument separately and combines the answers:

```python
    return _fuzzy_group(
        (_ask_recursive(key(a), assumptions) for a in expr.args), quick_exit=True)
```

`_fuzzy_group` (`sympy/core/logic.py:44`) returns True when every argument gave True. That is valid only if the set is closed under the operation. The handler never asks whether the arguments can be infinities of opposite sign, or a zero and an infinity. `test_closed_group` works as described; the error is applying it to this predicate.

`ask` returns the handler's True immediately (`key(*args)._eval_ask(assumptions)`), before it reaches `satask` or `lra_satask`.

The rule is old: commit `98dbda3cf5` (2009, "Implement a query module") already has `AskExtendedRealHandler.Add` returning `test_closed_group(...)`, with `Mul, Pow = Add, Add`. SymPy 1.14.0 also returns True for both queries.

## How I know

All experiments ran on `3de2294ddc`, replacing functions at run time.

| Experiment | `x + y` | `x*y` |
|---|---|---|
| Unmodified `ask` | True | True |
| The handler alone (`_eval_ask`) | True | True |
| `satask` alone | None | None |
| `test_closed_group` returns None for `Q.extended_real` only | None | None |
| Only the `Add` registration returns None | None | True |
| Only the `Mul` registration returns None | True | None |

- Tracing showed one `test_closed_group` call per query, on the whole expression with key `Q.extended_real`, returning True.
- With the closure test disabled for this key, the finite cases (`Q.real(x) & Q.real(y)`) still gave True, so the controls do not depend on it.
- The handler answers True even when the result is certainly `nan`: `ask(Q.extended_real(x + y), Q.positive_infinite(x) & Q.negative_infinite(y))` and `ask(Q.extended_real(x*y), Q.zero(x) & Q.positive_infinite(y))` are both True. The issue does not report these two queries.

The old assumptions make the same inference in separate code. `Add._eval_is_extended_real` (`sympy/core/add.py:666`) is also a `_fuzzy_group` over the arguments. Disabling the new handler left `(a+b).is_extended_real` at True; disabling the `Add` method made that None but left both queries of this issue at True. Neither causes the other.

## Related issues

Candidates (in `cause.json`):

- **#30610**: the `Pow` part of the same handler. Disabling the closure test changes its answer from True to None as well.
- **#31291**, item H10 only: a review list that repeats this issue's two queries and names the same lines.
- **#16971**: the same false closure claim for sums, but in the old assumptions. It is the same reasoning error in a separate implementation, not the same code.

Considered and rejected:

- **#30619** (`(a**b).is_extended_real`): concerns `1**oo` in the old assumptions' `Pow`. Its answer stayed True with this handler disabled.
- **#29413** (`ask(a + 1 > a, Q.extended_real(a))`): a comment there traces it to `is_ge`/`is_le` in `core/relational.py`. It is a relational query, not a `Q.extended_real` one.
- **#27705**, **#27662**, **#27447**: `0*oo` again, but about `Q.finite`, which has its own handlers and `satask` facts.
- **#31291**, item H11 (`Q.complex(x**y)`): uses `test_closed_group` too, but the complaint is a wrong False from one non-complex argument, under another predicate's registration.
- **#20789**: `Q.infinite` implying `Q.extended_real` was a wrong entry in the fact table. That query now gives None.
- **#17555**: a sign error in `Mul._eval_pos_neg` in the old assumptions.
- **#18089**: asks for missing handlers for `Q.extended_positive` and `Q.extended_negative`.
- **#8010**: a general request to make assumptions consistent with `nan`; its example is `is_positive`.
- **#28150**: `Q.real` of an unevaluated `Pow(0, -1)`, which its author traces to the number helper for `Q.real`.

I searched all issue titles for assumption and infinity terms, and the full text of all issues, with comments, for `Q.extended_real`, `is_extended_real`, `test_closed_group`, `oo - oo` and `0*oo`. I then read the issues that looked close, not every match. I did not go through pull requests, GitHub Discussions or the mpmath tracker, and an issue worded without those terms would have been missed.

## What I did not check

- Releases before 1.14.0: 1.5 and 1.8 do not import on this Python (no `distutils`), so for older versions I have only the 2009 source.
- The old-assumptions `Mul` method. `(v*w).is_extended_real` is True for extended real `v` and `w`, and it stays True with the new handler disabled, but I did not trace it.
- Which callers, such as `refine`, depend on the True answer. I did not run the test suite with the handler disabled.
- Whether other predicates using `test_closed_group` have closure problems of their own.
