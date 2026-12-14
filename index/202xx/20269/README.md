# 20269: could solve(Piecewise((x, Eq(y, 0)), (1/x, True)), x, y) avoid nan?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20269](https://github.com/sympy/sympy/issues/20269) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2020-10-16 |
| **Updated** | 2020-10-16 |

## Body

Currently we have:

```
>>> from sympy import *
>>> x, y = symbols("x, y")
>>> solve(Piecewise((x, Eq(y, 0)), (1/x, True)), x, y, dict=True)
[{x: Piecewise((0, Eq(y, 0)), (nan, True))}]
```

If you accept using `nan` to mean no solution the above is correct. However, I would have hoped to get:

```
>>> solve(Piecewise((x, Eq(y, 0)), (1/x, True)), x, y, dict=True)
>>> [{x: 0, y: 0}]
```

The tricky thing is even though `solve` could probably be patched now to return `[{x: 0, y: 0}]` I don't see how you'd also be able to similarly handle

```
>>> solve(Piecewise((x, Ne(y, 0)), (1/x, True)), x, y, dict=True)
[{x: Piecewise((0, Ne(y, 0)), (nan, True))}]
```

without major changes.

The `solveset` api seems better suited for this request but currently:

```
>>> solveset(Piecewise((x, Eq(y, 0)), (1/x, True)), x)
EmptySet
```

(solveset also doesn't support multiple variables).
