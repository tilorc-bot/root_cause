# 6668: ReferenceFrame is not pickable

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6668](https://github.com/sympy/sympy/issues/6668) |
| **State** | open |
| **Labels** | `Bug`, `SymPy Live`, `imported`, `physics.mechanics` |
| **Opened** | 2012-12-20 |
| **Updated** | 2021-11-19 |

## Body

```
In [6]: import pickle

In [7]: from sympy.physics.mechanics import ReferenceFrame

In [8]: pickle.load(pickle.dumps(ReferenceFrame("N")))
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-8-93c21c0266b5> in <module>()
----> 1 pickle.load(pickle.dumps(ReferenceFrame("N")))

/sw/lib/python2.7/pickle.pyc in load(file)
   1376 
   1377 def load(file):
-> 1378     return Unpickler(file).load()
   1379 
   1380 def loads(str):

/sw/lib/python2.7/pickle.pyc in __init__(self, file)
    839         or any other custom object that meets this interface.
    840         """
--> 841         self.readline = file.readline
    842         self.read = file.read
    843         self.memo = {}

AttributeError: 'str' object has no attribute 'readline'

This makes the mechanics module not work in SymPy Live.
```

Original issue for #6668: http://code.google.com/p/sympy/issues/detail?id=3569
Original author: https://code.google.com/u/asmeurer@gmail.com/

