# 27390: classify_ode should simplify d/e

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27390](https://github.com/sympy/sympy/issues/27390) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-12-22 |
| **Updated** | 2024-12-22 |

## Body

[1082](https://github.com/sympy/sympy/blob/b4ce69ad5d40e4e545614b6c76ca9b0be0b98f0b/sympy/solvers/ode/ode.py#L1082):              `check1 = check.subs({x: point, y: value})`

If `check1` is `d/oo` for a finite expression `d`, then `check1.has(oo)` returns `True`.

Changing it to,

`check1 = check.subs({x: point, y: value}).simplify()`

works.
