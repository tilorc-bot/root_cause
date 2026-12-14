# 17747: Why have injecting functions like vring and vfield?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17747](https://github.com/sympy/sympy/issues/17747) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2019-10-16 |
| **Updated** | 2025-03-03 |

## Body

The functions vring and vfield defined in polys inject symbols into the global namespace. I think that this magic is not useful and should be deprecated.

Does anyone know of a good reason to have these?
