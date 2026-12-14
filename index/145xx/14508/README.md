# 14508: [feature] Subset and NonEmpty set objects

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14508](https://github.com/sympy/sympy/issues/14508) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2018-03-15 |
| **Updated** | 2018-03-31 |

## Body

We can represent a boolean condition based on an element's inclusion in a set e.g. `Contains(x, S.Integers)` will be true if `x` is an integer. Perhaps it would be useful to have a `ContainsAll` and `ContainsAny` to represent more than one item so, for example, instead of writing `And(Contains(x, S.Integers), Contains(y, S.Integers))` one could write `ContainsAll({x, y}, S.Integers)`.
