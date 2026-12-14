# 25992: `utilities.iterables.iterable(Naturals)` returns `True` even though it's infinite.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25992](https://github.com/sympy/sympy/issues/25992) |
| **State** | open |
| **Labels** | `calculus`, `sets`, `utilities` |
| **Opened** | 2023-12-16 |
| **Updated** | 2024-03-05 |

## Body

https://github.com/sympy/sympy/blob/580478123816a986b27d27f379ad3d0482af2c82/sympy/utilities/iterables.py#L3026-L3030

```
In [15]: from sympy.utilities.iterables import iterable

In [16]: iterable(Naturals)
Out[16]: True

In [17]: solveset(sin(x))
Out[17]: {2⋅n⋅π │ n ∊ ℤ} ∪ {2⋅n⋅π + π │ n ∊ ℤ}

In [18]: iterable(_)
Out[18]: True
```

Insufficient checking in `function_range` can lead to an infinite loop:
https://github.com/sympy/sympy/blob/580478123816a986b27d27f379ad3d0482af2c82/sympy/calculus/util.py#L267-L272
(For a PR I'm working on I'm hitting this issue with a `Union` of `ImageSets`. I'll improve the check, but I may leave a more complete fix for later.)
