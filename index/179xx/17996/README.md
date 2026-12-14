# 17996: Intersection of S.Complexes with Imageset is not simplified to Imageset

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17996](https://github.com/sympy/sympy/issues/17996) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2019-12-03 |
| **Updated** | 2019-12-05 |

## Body

`imageset(Lambda(n, 2*pi*n*I+log(5)*I), S.Integers).intersection(S.Complexes)`

Shouldn't be `S.Complexes.intersection(any_set)` be `any_set`?
