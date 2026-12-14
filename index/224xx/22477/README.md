# 22477: TypeError (cannot determine truth value of Relational) in Basic.replace

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22477](https://github.com/sympy/sympy/issues/22477) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-11-12 |
| **Updated** | 2021-11-13 |

## Body

Minimal code example
```python
import sympy as sp
import sympy.abc as abc

# works:
sp.Tuple(abc.a,abc.b).replace(
  ast.Tuple(sp.Wild("x"),sp.Wild("y")),
  lambda x,y: ast.Tuple(y)
)

# fails:
sp.Tuple(sp.Equality(abc.a,0),abc.b).replace(
  ast.Tuple(sp.Wild("x"),sp.Wild("y")),
  lambda x,y: ast.Tuple(y)
)
```

I tracked the error down to basic.py:1436 ff:

```python
# match dictionary keys get the trailing underscore stripped
# from them and are then passed as keywords to the callable;
# if ``exact`` is True, only accept match if there are no null
# values amongst those matched.
if exact:
    _value = lambda expr, result: (value(**
        {str(k)[:-1]: v for k, v in result.items()})
        if all(val for val in result.values()) else expr)
```

I think the test to only accept match if there are no null values needs to explicitly test against None instead of implicitly casting it to bool.

