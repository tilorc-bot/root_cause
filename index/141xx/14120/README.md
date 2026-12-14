# 14120: GeneratorsError for primitive_element([Poly(x**2 - 2)], x)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14120](https://github.com/sympy/sympy/issues/14120) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-02-08 |
| **Updated** | 2025-03-05 |

## Body

But with ex=True (different algorithm):
```
In [4]: primitive_element([Poly(x**2 - 2)], x, ex=True)
Out[4]: 
⎛ 2                   ⎞
⎝x  - 2, [1], [[1, 0]]⎠
```

