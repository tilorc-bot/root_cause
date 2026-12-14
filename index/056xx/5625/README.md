# 5625: Making sympy __mul__s return NotImplemented wherever applicable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5625](https://github.com/sympy/sympy/issues/5625) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `matrices`, `polys` |
| **Opened** | 2011-06-28 |
| **Updated** | 2021-11-19 |

## Body

```
Currently in Sympy, there are instances of __mul__ functions which do no return NotImplemented for types it is not aware of or types that it should not operate on. This gives some sort of exception instead of delegating the work to the right object's __rmul__.

For example, FF(2)(-1) * Matrix, fails because the __mul__ function of FF(q) does not recognize Matrix. But in that case it should let Matrix handle the multiplication.
```

Original issue for #5625: http://code.google.com/p/sympy/issues/detail?id=2526
Original author: https://code.google.com/u/107298455532294735855/
Original owner: https://code.google.com/u/107298455532294735855/

