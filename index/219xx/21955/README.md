# 21955: Printing of UnevaluatedExpr needs parenthesis around Add terms

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21955](https://github.com/sympy/sympy/issues/21955) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2021-08-26 |
| **Updated** | 2021-10-08 |

## Body

Floating point "add" is non-associative, i.e. `(x+y)+z` often differs from `x+(y+z)`. In SymPy `Add` (re)orders its arguments (for good reasons), but for representing e.g. an algorithm in finite precision this creates a problem (see e.g. [Kahan summation on wikipedia](https://en.wikipedia.org/wiki/Kahan_summation_algorithm)).

Typically we use `UnevaluatedExpr` for situations like this:
```python
>>> from sympy import UnevaluatedExpr as ue
>>> from sympy.abc import k,l,m
>>> ue(k+m)+l
l + k + m
>>> ue(k+m)+l + k
k + l + k + m
```
but, as you see the printer is not emitting the required parenthesis to make this useful for representing non-associative add.
 
Note that SymEngine gets this right:
```python
>>> from symengine import Symbol as S, UnevaluatedExpr as UE
>>> x,y,z = map(S, 'xyz')
>>> UE(y + x) + z
z + (x + y)
```

I propose that we fix this in the printers (I suspect updating precedence for `UnevaluatedExpr` might be enough, I haven't tried yet though). At the very least, the code printers should output parenthesis, but I think it's reasonable for the `StrPrinter` to do so as well?
