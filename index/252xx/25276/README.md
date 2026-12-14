# 25276: Should Q.positive(x, y) throw an error?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25276](https://github.com/sympy/sympy/issues/25276) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-06-20 |
| **Updated** | 2025-04-17 |

## Body

              > But maybe Q.positive(x,y) should throw an error?

This used to be an error but a recent refactor of the predicates made it not one. In SymPy 1.0:

```py
>>> Q.positive(x, y)
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
TypeError: __call__() takes 2 positional arguments but 3 were given
```

We should reintroduce this type check.

_Originally posted by @asmeurer in https://github.com/sympy/sympy/issues/25221#issuecomment-1595264220_
            
