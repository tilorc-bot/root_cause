# 6435: All IndexedBase objects are assumed to require tensor expansion

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6435](https://github.com/sympy/sympy/issues/6435) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `tensor` |
| **Opened** | 2012-07-28 |
| **Updated** | 2021-11-19 |

## Body

Currently, all IndexedBase objects are assumed to require tensor expansion.  This results in code such as this:
```
{{{
import sympy
from sympy.utilities.codegen import codegen
A, B, C, D = map(sympy.IndexedBase, "ABCD")
m = sympy.Symbol("m", integer=True)
i = sympy.Idx("i", m)
expr = sympy.Equality(D[i], A[i]*B[i]+C[i])
rv = codegen( ("f1", expr), "C", "temp", header=False)
print rv[0][1]
}}}
```
returning:
```
{{{
   for (int i=0; i<m; i++){
      for (int i=0; i<m; i++){
         D[i] = A[i]*B[i] + D[i];
      }
   }
}}}
```
The repeated indices in `{{{A[i] * B[i]}}}` are summed over.

More discussion: https://groups.google.com/forum/?fromgroups#!topic/sympy/KXoO-BvmD_w

Original issue for #6435: http://code.google.com/p/sympy/issues/detail?id=3336
Original author: https://code.google.com/u/106495956319144885505/

