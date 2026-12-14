# 30722: asin, acos and atan give is_rational = False when the result can be 0

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30722](https://github.com/sympy/sympy/issues/30722) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-10-11 |
| **Updated** | 2026-10-11 |

## Body

`asin`, `acos` and `atan` return `is_rational = False` for every rational argument. That is not true at one point for each function, because the result there is 0:

- `asin(0) = 0`
- `atan(0) = 0`
- `acos(1) = 0`

Since "not rational" also means "not zero" in the assumptions system, `is_zero` comes out `False` for a symbol that is only known to be an integer or a rational. This gives wrong results without any error.

**To reproduce**

    >>> from sympy import Symbol, Eq, Ne, atan, asin, acos, Piecewise, Sum
    >>> n = Symbol('n', integer=True)
    >>> q = Symbol('q', rational=True)
    >>> atan(n).is_rational
    False
    >>> atan(n).is_zero
    False
    >>> atan(n).is_nonzero
    True
    >>> Eq(atan(n), 0)
    False
    >>> Eq(asin(q), 0)
    False
    >>> Eq(acos(n), 0)
    False
    >>> Ne(atan(n), 0)
    True
    >>> Piecewise((1, Eq(atan(n), 0)), (2, True))
    2
    >>> Sum(Piecewise((1, Eq(atan(n), 0)), (0, True)), (n, -2, 2)).doit()
    0

**Expected**

- `is_rational`, `is_zero` and `is_nonzero` should be `None`, because the answer depends on the value of `n`.
- The `Eq` and `Ne` should stay unevaluated. `n = 0` satisfies `Eq(atan(n), 0)` and `Eq(asin(q), 0)`, and `n = 1` satisfies `Eq(acos(n), 0)`.
- The `Piecewise` should stay unevaluated, since it is 1 at `n = 0`.
- The sum should be 1.

Numeric arguments are fine, for example `atan(0)` gives `0`. The problem only shows up with a symbolic argument that has `integer=True` or `rational=True`.

**Cause**

`_eval_is_rational` in `asin`, `acos` and `atan` in `sympy/functions/elementary/trigonometric.py` is

    def _eval_is_rational(self):
        s = self.func(*self.args)
        if s.func == self.func:
            if s.args[0].is_rational:
                return False
        else:
            return s.is_rational

It returns `False` whenever the argument is rational and does not exclude the point where the result is 0. `TrigonometricFunction._eval_is_rational` in the same file has this check for `sin` and `cos`:

    if s.args[0].is_rational and fuzzy_not(s.args[0].is_zero):
        return False

`acot` has the same code as the three above but its answer is correct, since `acot` of a rational is never rational.

There is also a test that expects the wrong value. `test_special_is_rational` in `sympy/core/tests/test_assumptions.py` has `assert asin(r).is_rational is False` for a rational `r` that can be zero.

**Version**

Current master, 1.15.0.dev.

