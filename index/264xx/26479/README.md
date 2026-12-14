# 26479: Can't add N-dim arrays?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26479](https://github.com/sympy/sympy/issues/26479) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-04-08 |
| **Updated** | 2024-06-16 |

## Body

The following code
```python
from sympy.tensor.array.expressions import ArraySymbol
a = ArraySymbol('a',(2,))
b = ArraySymbol('b',(2,))
print((a+b)[0])
```
gives the error
```
Traceback (most recent call last):
  File "<path to file>", line 4, in <module>
    print((a+b)[0])
          ~~~~^^^^
TypeError: 'Add' object is not subscriptable
```

The can cause less obvious errors later. For example if you try to differentiate `a + b` with respect to `a` or `b` gives a derivative that is not even the correct shape (2 rather than 2x2).

Notes:
- I'm not an experienced (or brand new) Sympy user, but this does seem like a proper bug to me.
- My use case involves taking derivatives of expressions involving vectors, matrices, and tensors, so I can't easily get by with Matrix and MatrixSymbol, etc.

