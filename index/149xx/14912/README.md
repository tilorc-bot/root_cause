# 14912: Recursion Error in as_expr_set_pairs & ConditionSet

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14912](https://github.com/sympy/sympy/issues/14912) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2018-07-13 |
| **Updated** | 2024-07-14 |

## Body

I'm opening this at the request of @asmeurer [here](https://github.com/sympy/sympy/issues/14902#issuecomment-404880405). This demonstrates the issue:

```
from sympy import ConditionSet, Piecewise, Reals
from sympy.abc import x
print(
    Piecewise(
        (x**2, x < 0),
        (x**3, 0 < x)
    ). \
    as_expr_set_pairs(
        ConditionSet(x, x < 0, Reals)
    )
)
```

It prints

`[(x**2, ConditionSet(x, x < 0, Interval.open(-oo, 0))), (x**3, ConditionSet(x, x < 0, Interval.open(0, oo)) \ ConditionSet(x, x < 0, Interval.open(-oo, 0)))]`

I don't understand the output, so I don't recognize the error; but asmeurer says in the previous thread that it looks like it gives a recursion error.



