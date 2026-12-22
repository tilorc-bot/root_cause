# Cause of issue 30722

The `_eval_is_rational` methods of `asin`, `acos` and `atan` return `False` whenever the argument is rational, without excluding the one rational argument at which the function is 0. `is_zero`, `Eq`, `Piecewise` and `Sum` then go wrong because they trust that answer.

## What goes wrong and why

All line numbers are for master `3de2294ddc`. In `sympy/functions/elementary/trigonometric.py`, `asin._eval_is_rational` (line 2294), `acos._eval_is_rational` (line 2538) and `atan._eval_is_rational` (line 2778) are three identical copies of

```python
def _eval_is_rational(self):
    s = self.func(*self.args)
    if s.func == self.func:
        if s.args[0].is_rational:
            return False
    else:
        return s.is_rational
```

The method re-evaluates the function. If the result is still an `asin`, `acos` or `atan`, it takes the argument to be an ordinary one. That works for numbers, since `atan(0)` evaluates to `0` and takes the `else` branch. It does not work for a symbol: `atan(n)` stays an `atan` although `n` may be 0.

The rule behind the method is that these functions are irrational at every rational argument except one: 0 for `asin` and `atan`, 1 for `acos`. The method does not test for that exception.

The wrong `False` then spreads:

1. In `sympy/core/assumptions.py`, zero implies even, even implies integer, and integer implies rational. So `rational=False` gives `zero=False`, and for a real expression also `nonzero=True` and `irrational=True`.
2. `is_eq` in `sympy/core/relational.py` (line 1970) asks for `(lhs - rhs).is_zero` and returns `False` when that is `False`:

   ```python
   z = _dif.is_zero
   if z is not None:
       if z is False and _dif.is_commutative:  # issue 10728
           return False
   ```

3. `Eq(atan(n), 0)` is therefore `False` and `Ne(atan(n), 0)` is `True`. The `Piecewise` drops its first branch when it is built, before `Sum` puts in any value of `n`, so the sum is 0.

`atan` also has an `_eval_is_zero`, which correctly returns `None` for `atan(n)`. It does not help: `None` only means "not known here", so the assumptions system goes on to the rational handler and deduces `zero=False` from it.

### History

Commit `bf073fe269` (PR 1899, March 2013, first in 0.7.3) added these methods and the assertion `asin(r).is_rational is False` in `test_special_is_rational`, which expects the wrong value. Its message names the exceptional point for `sin`, but the code did not test for it. Commit `8d245655a3` (issue 8653, December 2014) added the missing test to `TrigonometricFunction._eval_is_rational`, for `sin`, `cos` and `tan`. It did not touch the inverse functions, which do not inherit from that class.

## Which checks belong to which method

There is one mistake, present in three separate methods.

| Method | Failing checks |
|---|---|
| `asin._eval_is_rational` | `asin(q).is_rational`, `asin(q).is_zero`, `Eq(asin(q), 0)` |
| `acos._eval_is_rational` | `acos(n).is_rational`, `acos(n).is_zero`, `Eq(acos(n), 0)` |
| `atan._eval_is_rational` | the other seven: the three `atan(n)` assumptions, `Eq(atan(n), 0)`, `Ne(atan(n), 0)`, the `Piecewise` and the `Sum` |

## How I know

- **Silencing the methods.** I replaced each method at run time with one that returns `None` and ran `repro.py`. Silencing one method made exactly the checks in its row pass and left the others failing. Silencing all three made all 13 pass. So nothing in `relational.py`, `Piecewise` or `Sum` needs to misbehave to explain the issue.
- **Calling the methods directly.** `_eval_is_rational()` returned `False` for `asin(q)`, `acos(n)` and `atan(n)`. `atan(n)._eval_is_zero()` returned `None`.
- **Tracing `Eq(atan(m), 0)`** for an integer `m`. The method was called from `is_eq` at line 1970 through `_ask`, returned `False`, and `Eq` gave `False`.
- **Deductions alone.** A fact base given only `rational=False` contained `zero=False`. Given `real=True` as well, it contained `nonzero=True` and `irrational=True`.
- **The exceptional points.** I evaluated each function at the 1111 rationals `a/b` with `|a| <= 30` and `1 <= b <= 30`. `is_rational` was true only at 0 for `asin`, only at 1 for `acos`, only at 0 for `atan`, and nowhere for `acot`. This agrees with the Lindemann-Weierstrass theorem: a nonzero algebraic number has a transcendental sine, cosine and tangent, so a rational value of these inverse functions at a rational argument must be 0.
- **Where it stops.** With `x` only known to be real, `atan(x).is_zero` is `None` and `Eq(asin(x), 0)` stays unevaluated. The rational argument is what triggers the problem.

`acot._eval_is_rational` (line 3002) has the same code, but its answer is right because `acot(0)` is `pi/2`. `asec` and `acsc` have no such method; both give `None` for a rational symbol.

The problem is slightly wider than the issue's examples. `atan(n).is_irrational` is wrongly `True`, `atan(r).is_integer` is wrongly `False`, and `acos(n + 1).is_zero` is wrongly `False` (it is 0 at `n = 0`). These follow from the same methods.

## Related issues

Two open issues contain this bug as one item of a long list. They are the candidates in `cause.json`:

- **31281**, item T5: the same defect in the same three methods. The item itself refers to 30722. All seven values I ran from it were wrong on master and became `None` with the three methods silenced.
- **31275**, item V55: the test assertion that expects the wrong value for `asin(r)`.

Considered and rejected:

- **8653** (closed), `sin(n)` assumed irrational for an integer `n`. This is the closest relative: the same omission, from the same 2013 commit. But it was in another method, `TrigonometricFunction._eval_is_rational`, and was fixed in 2014. `sin(n)`, `cos(n)` and `tan(n)` give `is_irrational = None` on master.
- **9157** (closed), `atan(n-1)` not known to be nonnegative. This is about the sign handler of `atan`, and a missing answer rather than a wrong one. It gives `True` on master.
- **19782** (open), `ask(Q.positive(acos(x)), Q.zero(x))`. This goes through the newer `ask` handlers. It gives `None` with or without the three methods.
- **28541** (open), recognising `acos(x)` as imaginary for `x > 1`. This is a missing deduction. My example gave `None` with or without the three methods.
- **31291** (open), the review of `sympy/assumptions`. Its items on `atan` and `acos` (such as N8) concern the order handlers at infinite or non-real values. I judged these from the text and did not run them.

### How I searched

I searched the text of all SymPy issues and pull requests in the tracker copy for:

- `_eval_is_rational`;
- `asin`, `acos` or `atan` close to `is_zero`, `is_rational`, `is_nonzero` or "irrational", or inside `Eq(..., 0)`, `Ne(..., 0)` or a `Q.` predicate;
- issues that use an inverse trigonometric function together with an `integer=True` or `rational=True` symbol;
- titles that mention an inverse trigonometric function or one of these assumptions.

For most hits I read only the title or the matching lines. I did not search the GitHub Discussions or the mpmath tracker. I also did not look for issues where this bug could be hidden behind another symptom, such as a wrong integral or a lost solution, by rerunning their examples. The files of pull requests linked to this issue (30723, 30736) are empty in the copy, so I have not seen them.

## Not checked

- I did not run SymPy's test suite with the methods silenced, so I do not know whether other code or tests depend on the wrong `False`, beyond the assertion in `test_special_is_rational`.
- I did not run old releases. The dates above come from the git history.
- For `ask`, I only tried a plain symbol with `Q.integer(x)` assumed: `Q.rational` and `Q.zero` of the three functions gave `None`, which is correct.
