# 10177: sympified Matrix.is_real returns False

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10177](https://github.com/sympy/sympy/issues/10177) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2015-11-28 |
| **Updated** | 2016-01-05 |

## Body

```
>>> t = Matrix([[1, 2]])
>>> t.is_real
---------------------------------------------------------------------------
AttributeError                            Traceback (most recent call last)
<ipython-input-13-044f54166c25> in <module>()
----> 1 t.is_real

/home/gxyd/Public/sympy/sympy/matrices/matrices.py in __getattr__(self, attr)
   3193         else:
   3194             raise AttributeError(
-> 3195                 "%s has no attribute %s." % (self.__class__.__name__, attr))
   3196 
   3197     def integrate(self, *args):

AttributeError: MutableDenseMatrix has no attribute is_real


>>> sympify(t).is_real
False                             # why false now?
```

I don't think this is expected. Atleast the reason to me seems like: Since `MatrixBase` is not a subclass of `Basic`. And when it is `sympified` it attains the attribute returning `False`.

