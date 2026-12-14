# 30293: wrong result: `function_range(x * exp(-x), x, Interval(0, oo))`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#30293](https://github.com/sympy/sympy/issues/30293) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-08-17 |
| **Updated** | 2026-12-12 |

## Body

sympy commit hash: 9fb7b4bb9f6d73647dd7a6442d238d60a64ca0e2

---

```python
In [1]: from sympy.calculus.util import function_range

In [2]: function_range(x * exp(-x), x, Interval(0, oo))
```

output:

```math
\left(0, e^{-1}\right]
```

expected result:

```math
\left[0, e^{-1}\right]
```

