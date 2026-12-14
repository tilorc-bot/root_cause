# 10297: make subs into Or consider that Ne args might be true

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10297](https://github.com/sympy/sympy/issues/10297) |
| **State** | open |
| **Labels** | `core`, `logic` |
| **Opened** | 2015-12-21 |
| **Updated** | 2019-08-03 |

## Body

For `Or(x < 1, Ne(x, 1)).subs(x, 1 + I)` a TypeError is raised because the substitution fails with the `x < 1` (because it is only valid if `x` is real). But `Ne(x, 1)` would not fail and if any term in `Or` is true then the result should be true. So the presence of `Ne` terms which permits non-real comparisons.

