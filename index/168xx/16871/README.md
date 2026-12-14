# 16871: unevaluated ImageSet not recognized as subset of Integers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16871](https://github.com/sympy/sympy/issues/16871) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2019-05-22 |
| **Updated** | 2019-12-24 |

## Body

```
>>> ImageSet(Lambda(x, x - 3), S.Integers).is_subset(S.Integers)  -> unevaluated
False
>>> imageset(Lambda(x, x - 3), S.Integers)  -> evaluated
Integers
```
