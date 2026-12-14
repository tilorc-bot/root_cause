# 27605: SymPy cannot simplify additions between Pows and Infinities

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27605](https://github.com/sympy/sympy/issues/27605) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2025-02-16 |
| **Updated** | 2026-03-28 |

## Body

```
z = sympy.Symbol("z")
((sqrt(z) + oo)**2).refine(Q.real(sqrt(z)))
```
should return `oo` but it doesn't.

```
x = sympy.Symbol("x", real=True)
((x + oo)**2)
```

does return `oo` howeber.
