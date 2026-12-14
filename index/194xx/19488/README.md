# 19488: inconsistency in _solve_trig when it comes to CRootOf

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19488](https://github.com/sympy/sympy/issues/19488) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2020-06-04 |
| **Updated** | 2020-06-04 |

## Body

```
In [5]: solveset(tan(x/6) - cos(x/2))
Out[5]:
⎧                ⎛       ⎛ 8      7       6      5       4      3       2             ⎞⎞        ⎫   ⎧                ⎛
⎨12⋅n⋅π + 12⋅atan⎝CRootOf⎝x  - 2⋅x  - 16⋅x  - 6⋅x  + 30⋅x  - 6⋅x  - 16⋅x  - 2⋅x + 1, 0⎠⎠ | n ∊ ℤ⎬ ∪ ⎨12⋅n⋅π + 12⋅atan⎝CRoot
⎩                                                                                               ⎭   ⎩

  ⎛ 8      7       6      5       4      3       2             ⎞⎞        ⎫
Of⎝x  - 2⋅x  - 16⋅x  - 6⋅x  + 30⋅x  - 6⋅x  - 16⋅x  - 2⋅x + 1, 1⎠⎠ | n ∊ ℤ⎬
                                                                         ⎭
```

`_solve_trig1` catches RootOf in results and returns NotImplementedError. Such handling should also be added to `_solve_trig2`.
