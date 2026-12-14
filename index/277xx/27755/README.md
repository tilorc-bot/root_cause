# 27755: `Eq(X, -Y)` should simplify to `Eq(X, 0) & Eq(Y, 0)` when X and Y are non-negative reals

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27755](https://github.com/sympy/sympy/issues/27755) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-03-14 |
| **Updated** | 2025-03-14 |

## Body

```
X = Symbol("X", real=True, negative=False)
Eq(X, -X).simplify()
```

gives `Eq(X, 0)`, but

```
X = Symbol("X", real=True, negative=False)
Y = Symbol("Y", real=True, negative=False)

Eq(X, -Y).simplify()
```

does not simplify to `Eq(X, 0) & Eq(Y, 0)`.

And `(Eq(X, -Y) & ~(Eq(X, 0) & Eq(Y, 0))).simplify()` should simplify to `False` instead of `Eq(X, -Y) & (Ne(X, 0) | Ne(Y, 0))`.
