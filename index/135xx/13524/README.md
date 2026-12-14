# 13524: make hydrogen functions allow symbolic input

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13524](https://github.com/sympy/sympy/issues/13524) |
| **State** | open |
| **Labels** | `physics` |
| **Opened** | 2017-10-23 |
| **Updated** | 2021-01-17 |

## Body

There are many tests like `if foo.is_integer and (foo < 1):` in the hydrogen.py file. These will fail if someone passes `Symbol('i', integer=True)` but won't fail for generic `Symbol('i')`. Perhaps it would be better to return a Piecewise like:

```
Piecewise((f(a, b, c), And(a < 1, b > 0, abs(c) > a)), (S.NaN, True))
```

which will default to f(a,b,c) if the assumptions are right, else remain Piecewise or become nan if some assumption is wrong at instantiation *or later* when replacing `a,b,c` with actual numbers.
