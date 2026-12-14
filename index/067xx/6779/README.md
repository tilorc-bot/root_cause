# 6779: Unexpected behaviour of .copy() on Symbol instance (master git branch)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6779](https://github.com/sympy/sympy/issues/6779) |
| **State** | open |
| **Labels** | `Bug`, `core`, `imported` |
| **Opened** | 2013-03-04 |
| **Updated** | 2021-11-19 |

## Body

```
In [1]: import sympy

In [2]: x=sympy.Symbol('x')

In [3]: x.copy()
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
/home/bjorn/rovc/sympy/sympy/core/tests/<ipython-input-3-d00102fa154f> in <module>()
----> 1 x.copy()

/home/bjorn/rovc/sympy/build/lib.linux-x86_64-2.7/sympy/core/basic.py in copy(self)
     89 
     90     def copy(self):
---> 91         return self.func(*self.args)
     92 
     93     def __reduce_ex__(self, proto):

TypeError: __new__() takes exactly 2 arguments (1 given)

In [4]: x.args
Out[4]: ()

In [5]: x.func(x.name)
Out[5]: x


So it looks like Symbol does not carry the "name" attributte in args. I backtracked the args attribute all the way back to Basic but I don't know where the fix of the above behaviour would be appropriate.

Best regards,
/Björn Dahlgren
```

Original issue for #6779: http://code.google.com/p/sympy/issues/detail?id=3680
Original author: https://code.google.com/u/110146463111572208103/

