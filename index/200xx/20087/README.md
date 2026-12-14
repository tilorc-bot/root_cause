# 20087: Bug in sympy.limit for complex valued expressions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20087](https://github.com/sympy/sympy/issues/20087) |
| **State** | open |
| **Labels** | `limits` |
| **Opened** | 2020-09-15 |
| **Updated** | 2022-01-22 |

## Body

The following script reveals a bug in sympy.limit
```
import sympy as sp

x = sp.Symbol("x", real=True)
g = (x ** 2 + sp.I * x) ** -1
g_re, g_im = g.expand(complex=True).as_real_imag()

print("Expression")
sp.pprint(g)

print("\nWrong limit (x->0)")
sp.pprint(sp.limit(g, x, 0))

print("\nCorrect limit (x->0)")
sp.pprint(sp.limit(g_re, x, 0) + sp.I * sp.limit(g_im, x, 0))
```
The output is
```
Expression
   1    
────────
 2      
x  + ⅈ⋅x

Wrong limit (x->0)
-∞⋅ⅈ

Correct limit (x->0)
1 - ∞⋅ⅈ
```
