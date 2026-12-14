# 10864: solveset(x**(y*z) - x,x,S.Reals) returns ConditionSet

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10864](https://github.com/sympy/sympy/issues/10864) |
| **State** | open |
| **Labels** | `sets`, `solvers.solveset` |
| **Opened** | 2016-03-19 |
| **Updated** | 2020-07-11 |

## Body

```
>>> solveset(x**(y*z) - x,x,S.Reals)
⎧                  y⋅z    ⎫
⎨x | x ∊ ℝ ∧ -x + x    = 0⎬
⎩                         ⎭
```

Answer should be `1` .

