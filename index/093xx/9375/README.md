# 9375: Are BaseDyadics commutative? 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9375](https://github.com/sympy/sympy/issues/9375) |
| **State** | open |
| **Labels** | `Needs Decision`, `NonCommutative`, `vector` |
| **Opened** | 2015-05-05 |
| **Updated** | 2019-03-22 |

## Body

On SymPy master (5cbd1c2c2facba833670e1fe26c314e72daa976e):

```
from sympy import Symbol
from sympy.vector import CoordSysCartesian
from sympy.vector.dyadic import BaseDyadic

N = CoordSysCartesian('N')
q = Symbol('q')
B = N.orient_new_axis('B', q, N.k)

b1 = BaseDyadic(B.i, N.i)
b2 = (B.i|N.i)
assert b1 == b2  # OK

print b1.is_commutative  # returns None
print b2.is_commutative  # returns True
```

I'm not an expert on this topic. I'm trying to solve this because its probably the last issue on https://github.com/sympy/sympy/pull/9374 before all the tests pass with SYMPY_USE_CACHE='no'.

This issue causes `./bin/doctest -C sympy/vector/functions.py` to fail on https://github.com/sympy/sympy/pull/9374.

