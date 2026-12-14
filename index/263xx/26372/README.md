# 26372: Simplifying symbolic relations with sympy.Max

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26372](https://github.com/sympy/sympy/issues/26372) |
| **State** | open |
| **Labels** | `functions`, `simplify` |
| **Opened** | 2024-03-18 |
| **Updated** | 2025-08-16 |

## Body

I'm curious on why this example isn't able to simplify further in sympy. Can anyone share some insights?

```
>>> u0 = sympy.Symbol('u0', nonnegative=True, integer=True)
>>> u1 = sympy.Symbol('u1', nonnegative=True, integer=True)
>>> sympy.simplify( Max(1, u1) <= Max(1, u1)*Max(1, u0) )
Max(1, u1) <= Max(1, u0)*Max(1, u1)

>>> sympy.ask(Max(1, u1) <= Max(1, u1)*Max(1, u0))   # None
```
