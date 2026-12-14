# 21029: Continuous limits involving division by x

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21029](https://github.com/sympy/sympy/issues/21029) |
| **State** | open |
| **Labels** | `series` |
| **Opened** | 2021-03-03 |
| **Updated** | 2021-10-22 |

## Body

Take the function `(sinh(x)+cosh(x)-1)/4`.  This function when divided by `x`, has a limit of 1/4 at 0:

```
In [77]: cc=(sinh(x)+cosh(x)-1)/4                                                                                                                  

In [78]: limit(cc/x,x,0)                                                                                                                           
Out[78]: 1/4

```

However, when the limit is taken as "`x` approaches a symbol" such as `z`, the result of `limit` doesn't take into account the fact that `z` could be 0:

```
In [79]: limit(cc/x,x,z)                                                                                                                           
Out[79]: 
 z    
ℯ  - 1
──────
 4⋅z  

In [80]: limit(cc/x,x,z).subs(z,0)                                                                                                                 
Out[80]: nan
```

In this case the correct solution to the limit would be a piecewise function:

- 1/4 if `z` = 0.
- `(exp(z) - 1)/(4*z)` otherwise.
