# 7951: Wild symbol inequalities can "flip" in expressions with regular symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7951](https://github.com/sympy/sympy/issues/7951) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2014-09-02 |
| **Updated** | 2019-03-24 |

## Body

```
p = symbols('p', cls=Wild)
x = symbols('x')
x < p     # gives "p_x > x"
```

Why does this happen?  My guess was its the "gotcha"s documented in `GreaterThan`: Python certainly does this for `1` and `x`.  But here both sides are sympy objects so we have some hope of fixing this.

I noticed this in pr #7838, which includes tests that should be updated when this is fixed.

