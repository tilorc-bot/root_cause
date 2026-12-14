# 16831: return canonical Relational if only real assumption is missing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16831](https://github.com/sympy/sympy/issues/16831) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2019-05-14 |
| **Updated** | 2019-05-14 |

## Body

One of the reasons we can't return True from something like `x > x - 1` is that this should only evaluate if `x` is real. But instead of leaving it unevaluated (as if to say nothing can be said) we could return `x < oo` or `x > -oo`. Basically, the same operator could be used with the appropriate `oo` on the rhs, e.g. `x <= x + 1` -> `x <= oo`.
