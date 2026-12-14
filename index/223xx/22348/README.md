# 22348: Ne(x, 2).as_set()  =X=> [-oo, 2) | (2, oo]

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22348](https://github.com/sympy/sympy/issues/22348) |
| **State** | open |
| **Labels** | `core.relational`, `sets` |
| **Opened** | 2021-10-22 |
| **Updated** | 2021-10-24 |

## Body

Rewriting Ne as a set is an ill-defined process and should be used with care. This is discussed in #22327.

Briefly, `Ne(x, 2)`, without knowledge about `x`, can be expressed as the set `Complement(Universalset, {2})` but it is writtn in master as `Union(Interval.open(-oo, 2), Interval.open(2, oo))` which implies that `x` is real...but it need not be, e.g. `Ne(zoo, 2)` is True but `zoo` is not in the reported `Union`.
