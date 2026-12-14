# 7812: ``factor`` not always the inverse of ``expand``

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7812](https://github.com/sympy/sympy/issues/7812) |
| **State** | open |
| **Labels** | `polys`, `simplify` |
| **Opened** | 2014-07-30 |
| **Updated** | 2025-03-07 |

## Body

When dealing with complex numbers `factor` does not perform the inverse of `expand`

``` py
a, b = symbols('a, b', real=True)

expand((a+I*b)*(a-I*b))
# -> a**2 + b**2

factor(a**2 + b**2) 
# -> a**2 + b**2
```

Does it make sense to add a `complex` kwarg to `factor`, s.t. `factor` can factor `a**2 + b**2` back into `(a+I*b)*(a-I*b)`?

