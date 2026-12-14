# 27750: `(sqrt(x) >= 0).refine(Q.real(sqrt(x)))` should be true

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27750](https://github.com/sympy/sympy/issues/27750) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2025-03-13 |
| **Updated** | 2026-02-09 |

## Body

```
x = Symbol("x", real=True)
(sqrt(x) >= 0).refine(Q.real(sqrt(x)))
```

gives `sqrt(x) >= 0`, but it should be able to return `True`, since `sqrt(x)` is non-negative if it has no imaginary component.
