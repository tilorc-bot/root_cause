# 12738: More unevaluated operators for the vector module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12738](https://github.com/sympy/sympy/issues/12738) |
| **State** | open |
| **Labels** | `vector` |
| **Opened** | 2017-06-12 |
| **Updated** | 2019-03-07 |

## Body

We have introduced unevaluated expressions for some vector quantities:
https://github.com/sympy/sympy/pull/12696

This can be extended to include other operators, like:

- `Cross`, `Dot` operators (for cross and dot products),
- the laplacian,
- directional derivatives
