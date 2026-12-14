# 4500: 'simplify' not idempotent?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4500](https://github.com/sympy/sympy/issues/4500) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2009-05-03 |
| **Updated** | 2021-11-19 |

## Body

```
For certain symbolic matrices calling 'eigenvects' will return
eigenvalues, but no eigenvectors. Looking into this it turns
out that the problem is in simplify(), as called from 'eigenvects' ->
'nullspace' -> 'rref'. If I replace every occurrence of 'simplify()'
in 'rref' with 'simplify(simplify())', eigenvectors are returned.

This raises the question of whether 'simplify' shouldn't be idempotent?

---- testcase follows ----

UA    = Symbol("UA")
K_i   = Symbol("K_i")
K_w   = Symbol("K_w")

A = Matrix([[-K_i - UA + K_i**2/(K_i + K_w),       K_i*K_w/(K_i + K_w)],
            [           K_i*K_w/(K_i + K_w), -K_w + K_w**2/(K_i + K_w)]])

A.eigenvects()
```

Original issue for #4500: http://code.google.com/p/sympy/issues/detail?id=1401
Original author: https://code.google.com/u/104490253617518974981/

