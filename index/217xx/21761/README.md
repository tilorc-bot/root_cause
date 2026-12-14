# 21761: sympy.polys.polyerrors.NotAlgebraic Exception

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21761](https://github.com/sympy/sympy/issues/21761) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2021-07-19 |
| **Updated** | 2021-07-19 |

## Body

`factor(-exp(x)*tan(pi/7) + 1, extension=True)`
Without the `extension` flag everything is OK.
