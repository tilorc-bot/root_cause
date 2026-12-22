# Cause of issue 30610

`Q.extended_real` answers for a power by testing only whether the base and the exponent are each extended real, as if the extended reals were closed under `**`. They are not: a negative base with exponent 1/2 gives an imaginary number. For `sqrt(x)` with `Q.negative(x)`, both arguments (`x` and `1/2`) are extended real, so the handler returns `True`.

## Where

`sympy/assumptions/handlers/sets.py`, lines 402-404 at `3de2294ddc`:

```python
@ExtendedRealPredicate.register_many(Add, Mul, Pow) # type:ignore
def _(expr, assumptions):
    return test_closed_group(expr, assumptions, Q.extended_real)
```

`test_closed_group` (`sympy/assumptions/handlers/common.py`, lines 118-124) never looks at the operation or at the values:

```python
    return _fuzzy_group(
        (_ask_recursive(key(a), assumptions) for a in expr.args), quick_exit=True)
```

`_fuzzy_group` returns `True` when every item is `True`. That is right only for a set closed under the operation, so the mistake is registering `Pow` with this handler, not the helper itself.

`ask` returns the first answer that is not `None` (`sympy/assumptions/ask.py`, lines 542-544), so nothing later can correct the `True`.

`Q.real` gives the right answer because it has its own `Pow` handler (`sets.py`, lines 299-365). For a rational exponent with an even denominator, that handler asks whether the base is nonnegative.

The rule is old. `Mul, Pow = Add, Add` is already in `AskExtendedRealHandler` in commit `ac8c36f811` (December 2009), and `git log -L` traces the current lines back to `98dbda3cf5` (July 2009).

There is one failing check, `extended_real of sqrt(x), x negative`, and this is its only cause.

## How I know

All experiments ran on `3de2294ddc`. Handlers were replaced in memory, and no source file was changed.

1. **Which step answers.** For the reported call, the single-fact lookup gives `None`. The handler dispatched for `Pow` is the one at `sets.py:402`, and called directly it returns `True`. The recursive answers for its two arguments, `x` and `1/2`, are both `True`. `satask` alone gives `None`, so the wrong answer does not come from there.

2. **Replacing the handler for `Pow` only.** I registered the general `Q.extended_real` handler (the one for `object`, lines 389-396) for `Pow`, and left `Add` and `Mul` alone:

   | Query | Master | `Pow` replaced |
   |---|---|---|
   | `sqrt(x)`, `Q.negative(x)` (reported) | True | None |
   | `sqrt(x)`, `Q.real(x)` | True | None |
   | `x**(1/3)`, `Q.negative(x)` | True | None |
   | `x**(3/2)`, `Q.negative(x)` | True | None |
   | `1/x`, `Q.zero(x)` | True | None |
   | `sqrt(x)`, `Q.positive(x)` | True | True |
   | `x**2`, `Q.negative(x)` | True | True |
   | `1/x`, `Q.negative(x)` | True | True |

   With the replacement in place, all four checks of `repro.py` pass.

3. **Making the `Pow` handler return `None`.** The reported call then gives `None`, so no other step produces the wrong `True`.

The replaced handler gives `None`, not the exact answer `False`. It asks for a disjunction: negative infinite, negative, zero, positive or positive infinite. For `sqrt(x)` with `x` negative, `Q.negative(sqrt(x))` and `Q.positive(sqrt(x))` are each `None`, although `Q.real(sqrt(x))` is `False`. This is a separate loss of information. It does not cause the wrong `True`, and `repro.py` accepts `None`.

## Not checked

- I did not run the assumptions test suite with the handler replaced.
- I did not run older SymPy releases. The age of the rule comes from reading the history.
- I did not look for callers elsewhere in SymPy that get a wrong result through this answer.
- `Q.complex` also uses `test_closed_group` for `Pow` (`sets.py`, line 522). I ran only the one example listed under #31291 below.

## Related issues

These share the cause and are in `cause.json`: #30618 (the same handler, for `Add` and `Mul`), #30619 (its `ask` example) and #31291 (its item H10).

I ran the examples of the open issues below on master and with handlers replaced as above. The closed ones I judged from their threads and the code, except where a result is given.

Considered and rejected:

- **#29413**, `ask(a + 1 > a, Q.extended_real(a))`: its answer does change to `None` when the `Add` handler is replaced, but only because `Q.extended_real(a + 1)`, which is correctly `True`, also becomes `None`. The comparison then has less to work with. A comment there places the bug in `is_ge`/`is_le`.
- **#31291, item H11** (only this item), `Q.complex(x**y)` with an infinite exponent: the same helper, but registered separately for `Q.complex`. The wrong answer is `False` and does not change when the `Q.extended_real` handlers are replaced.
- **#16971** and the `is_extended_real` example of **#30619**: these concern the old assumptions, which are separate code. The #30619 example stays `True` with the handlers replaced.
- **#27450** and **#27740**, `Q.integer` of a power, both closed: the same kind of mistake in another handler. `IntegerPredicate` used `test_closed_group` for `Pow` until commit `4cb405cef5` (March 2025). Neither gives the wrong `True` on master.
- **#28150** and **#28151**, `Q.real` of a power of zero: the `Q.real` handlers, not this one. Neither shows its reported wrong answer on master.
- **#27485** and **#22014**, closed: wrong answers from the `Q.real` handler for `Pow`.
- **#29335**, **#27750** and **#15305**: about `Q.real` or `refine` giving no answer, not a wrong one.
- **#8046**: a list of closure mistakes for sums and products in both assumption systems. It has no `Q.extended_real` query (searched, not read in full).

Open pull requests that change this handler: #30660 (`Pow`) and #30631 (`Add` and `Mul`). The tracker copy leaves out the text of pull requests linked to this issue. From its title, #30612 also concerns this bug.

**How I searched:** by text, for `test_closed_group`, the handler's name, `Q.extended_real`, and `ask` queries on powers and square roots, plus a scan of titles containing `ask(`, `Q.` or `extended_real`. I did not open every match. I did not search for reports that describe a wrong result elsewhere (in `refine`, for example) without naming the predicate, and I did not search the mpmath tracker.
