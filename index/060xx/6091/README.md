# 6091: add removable_discontinuity flag to 'solve' because check=False produces wrong answers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6091](https://github.com/sympy/sympy/issues/6091) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2012-01-14 |
| **Updated** | 2020-03-07 |

## Body

I may have misunderstood the idea behind check=False. In this case just mark as WontFix

What I think it should be:
```
solve(sin(x)/x) >> []
solve(sin(x)/x, check=False) >> [] # in master this wrongly gives [0]
solve(sin(x)/x - 1) >> [] # NotImplemented (ok)
solve(sin(x)/x - 1, check=False) >> [0] # NotImplemented (ok)
```
At the moment check=True produces correct answers (near the zero) if `expr=O(x)/O(1)`. check=False helps to find correct answers when `expr=O(x**p)/O(x**q)` if `p>q` but produces incorrect answers if `p<=q`.

check also issue 6080
