# 16634: Intercept numpy functions instead of failing

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16634](https://github.com/sympy/sympy/issues/16634) |
| **State** | open |
| **Labels** | `Needs Decision`, `external` |
| **Opened** | 2019-04-12 |
| **Updated** | 2019-07-16 |

## Body

The following code snippet raises an exception:

```python
    import sympy
    import numpy as np
    x = sympy.Symbol('x')
    v1 = sympy.sin(x)
    v2 = np.sin(x)  # AttributeError: 'Symbol' object has no attribute 'sin'
    assert v1 == v2
```

This can be fixed by implementing `__array_ufunc__`. For example, the following code runs to completion:

```python
    import sympy
    import numpy as np

    table = {
        np.sin: sympy.sin,
        np.cos: sympy.cos,
        np.exp: ...
    }
    def monkey_patched__array_ufunc__(self, ufunc, method, *inputs, **kwargs):
        f = table.get(ufunc, None)
        if f is None:
            return NotImplemented
        return f(*inputs, **kwargs)
    sympy.Symbol.__array_ufunc__ = monkey_patched__array_ufunc__

    x = sympy.Symbol('x')
    v1 = sympy.sin(x)
    v2 = np.sin(x)
    assert v1 == v2
```


