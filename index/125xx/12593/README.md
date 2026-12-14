# 12593: Handling of attributes not in args

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12593](https://github.com/sympy/sympy/issues/12593) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2017-04-27 |
| **Updated** | 2019-03-09 |

## Body

Optional attributes are not well suited to be stored in `args` (e.g. as `None`), as an alternative one may directly add attributes to objects. Currently, however, these attributes are lost during reconstruction of objects:
```
>>> from sympy import IndexedBase, Symbol
>>> A = IndexedBase('A', strides=(3,4), offset=2)
>>> from sympy import ccode
>>> i, j = [Symbol(n, integer=True) for n in 'ij']
>>> ccode(A[i, j])
'A[3*i + 4*j + 2]'
>>> _a, _b = Symbol('A'), Symbol('B')
>>> assert _a is A.label
>>> A2 = A.subs(_a, _b).subs(_b, _a)
>>> A2.strides
>>> A.strides
(3, 4)
```
This should ideally "just work". See #12490 for some discussion on this particular case, and https://groups.google.com/forum/#!topic/sympy/VVaDc-yFtlQ
for a discussion about the general case.
