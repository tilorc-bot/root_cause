# 27627: sympy doesn't refine Piecewise when terms are equal

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27627](https://github.com/sympy/sympy/issues/27627) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2025-02-20 |
| **Updated** | 2026-03-28 |

## Body

```python
x = Symbol("x", integer=True)
Piecewise((1, x >= 999), (1000 - x, True)).refine(x < 1000)
```

should refine to `1000 - x` because `x >= 999` and precondition `x < 1000` is only true at 999, and 1000 - 999 = 1.

Note that this works correctly with simplify and no assumptions: `Piecewise((1, Eq(x, 999)), (1000 - x, True)).simplify()` --> `1000 - x`.
