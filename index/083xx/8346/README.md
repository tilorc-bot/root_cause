# 8346: evalf fails if a set element is a tuple

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8346](https://github.com/sympy/sympy/issues/8346) |
| **State** | open |
| **Labels** | `core.evalf` |
| **Opened** | 2014-10-29 |
| **Updated** | 2015-01-01 |

## Body

``` python
In [3]: A = FiniteSet((1,2,3))

In [4]: A.evalf()
Traceback (most recent call last):
  File "<ipython-input-4-45ba0184cb48>", line 1, in <module>
    A.evalf()
  File "sympy/core/evalf.py", line 1329, in evalf
    v = self._eval_evalf(prec)
  File "sympy/sets/sets.py", line 1710, in _eval_evalf
    return FiniteSet(*[elem.evalf(prec) for elem in self])
AttributeError: 'Tuple' object has no attribute 'evalf'
```

I am not sure what is the right behaviour in such cases, though.

