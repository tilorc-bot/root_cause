# 25128: `Reals**N` fails for symbolic N

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25128](https://github.com/sympy/sympy/issues/25128) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-05-10 |
| **Updated** | 2023-05-11 |

## Body

```python
import sympy
N = sympy.Symbol("N", integer=True, positive=True)
sympy.core.singleton.S.Reals**N
```
Currently results in `ValueError: N: Exponent must be a positive Integer`.

Full message:
```python
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
Cell In[9], line 2
      1 N = sympy.Symbol("N", integer=True, positive=True)
----> 2 sympy.core.singleton.S.Reals**N

File ~/Projects/python/oss/sympy/sympy/core/decorators.py:236, in _SympifyWrapper.make_wrapped.<locals>._func(self, other)
    234 if not isinstance(other, expectedcls):
    235     return retval
--> 236 return func(self, other)

File ~/Projects/python/oss/sympy/sympy/sets/sets.py:781, in Set.__pow__(self, exp)
    778 @sympify_return([('exp', Expr)], NotImplemented)
    779 def __pow__(self, exp):
    780     if not (exp.is_Integer and exp >= 0):
--> 781         raise ValueError("%s: Exponent must be a positive Integer" % exp)
    782     return ProductSet(*[self]*exp)

ValueError: N: Exponent must be a positive Integer
```
