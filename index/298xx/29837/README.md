# 29837: Improve block_collapse to support scale identity

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29837](https://github.com/sympy/sympy/issues/29837) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2026-06-05 |
| **Updated** | 2026-07-13 |

## Body

Right now

```py
block_collapse(a*Identity(2*n) + BlockMatrix([[X, Y], [Z, W]]))
```

doesn't do anything, but

```py
block_collapse(Identity(2*n) + BlockMatrix([[X, Y], [Z, W]]))
```

distributes `Identity` into blocks. It seems appropriate to support scaled identity as well.
