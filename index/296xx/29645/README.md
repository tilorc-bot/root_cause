# 29645: Integration of product of `assoc_legendre` functions doesn't work

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29645](https://github.com/sympy/sympy/issues/29645) |
| **State** | open |
| **Labels** | `integrals`, `integrals.definite` |
| **Opened** | 2026-04-04 |
| **Updated** | 2026-08-05 |

## Body

These should be orthogonal in specific cases, so I was hopeful there but apparently it doesn't work:

```
....
In [43]: n1, m, n2 = symbols('n1 m n2', real=True, positive=True)
In [44]: Integral(assoc_legendre(n1, m, u)*assoc_legendre(n2, m, u), (u, -1, 1))
Out[44]: Integral(assoc_legendre(n1, m, u)*assoc_legendre(n2, m, u), (u, -1, 1))
```

Is there another way to ask Sympy to do it or this is simply too specific ?
