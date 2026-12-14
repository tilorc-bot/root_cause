# 18252: `Interval.contains` should give `Contains` rather than `Relational`:

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18252](https://github.com/sympy/sympy/issues/18252) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2020-01-06 |
| **Updated** | 2020-01-08 |

## Body

`Interval.contains` should give `Contains` rather than `Relational`:
```julia
In [13]: S = Interval(0, 1)                                                                                                                    

In [14]: S.contains(x)                                                                                                                         
Out[14]: 0 ≤ x ∧ x ≤ 1

In [15]: S.contains(I)                                                                                                                         
Out[15]: False

In [16]: S.contains(x).subs(x, I)                                                                                                              
---------------------------------------------------------------------------
TypeError 
```

_Originally posted by @oscarbenjamin in https://github.com/sympy/sympy/issues/18241#issuecomment-570963073_
