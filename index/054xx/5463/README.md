# 5463: Print Ands of inequalities returned from solve() better

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5463](https://github.com/sympy/sympy/issues/5463) |
| **State** | open |
| **Labels** | `logic`, `printing` |
| **Opened** | 2011-05-11 |
| **Updated** | 2020-03-07 |

## Body

```
From issue 4745 comment 37:

"""
At the very least, can we sort the output in the And better?  Something like

x ≤ 0.6640625 ∧ 0.65625 ≤ x

is harder to read than

0.65625 ≤ x ∧ x ≤ 0.6640625

and even better would be

0.65625 ≤ x ≤ 0.6640625.
"""
```

Original issue for #5463: http://code.google.com/p/sympy/issues/detail?id=2364
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #4745
Original owner: https://code.google.com/u/asmeurer@gmail.com/

