# 6961: rcollect doesn't work as expected

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6961](https://github.com/sympy/sympy/issues/6961) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `simplify` |
| **Opened** | 2013-06-03 |
| **Updated** | 2021-11-19 |

## Body

```
According to rcollect, it recursively collects Adds.  But I could not get it to do much with this expression

In [126]: print a
(a0*a1*a2*a3*a4 + a0*a1*a2 + a0*a1*a4 + a0*a3*a4 + a0 + a2*a3*a4 + a2 + a4)/(a1*a2*a3*a4 + a1*a2 + a1*a4 + a3*a4 + 1)

In [127]: rcollect(a, a0, a1, a2, a3, a4)
Out[127]:
a₀⋅(a₁⋅a₂⋅a₃⋅a₄ + a₁⋅a₂ + a₁⋅a₄ + a₃⋅a₄ + 1) + a₂⋅(a₃⋅a₄ + 1) + a₄
──────────────────────────────────────────────────────────────────
               a₁⋅(a₂⋅a₃⋅a₄ + a₂ + a₄) + a₃⋅a₄ + 1


On the other hand, a true recursive collect does something

In [122]: collect(a, a0, lambda x: collect(x, a1, lambda y: collect(y, a2, lambda z: collect(z, a3))))
Out[122]:
a₀⋅(a₁⋅(a₂⋅(a₃⋅a₄ + 1) + a₄) + a₃⋅a₄ + 1) + a₂⋅(a₃⋅a₄ + 1) + a₄
───────────────────────────────────────────────────────────────
              a₁⋅(a₂⋅(a₃⋅a₄ + 1) + a₄) + a₃⋅a₄ + 1

Maybe this wasn't the intention of rcollect, though. It's not clear from the docstring.
```

Original issue for #6961: http://code.google.com/p/sympy/issues/detail?id=3862
Original author: https://code.google.com/u/asmeurer@gmail.com/

