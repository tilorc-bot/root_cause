# 16500: Assumptions: (cot(x)*cot(conjugate(x) should be real

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16500](https://github.com/sympy/sympy/issues/16500) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2019-03-30 |
| **Updated** | 2020-02-01 |

## Body

```julia
In [43]: expr = cot(x)*cot(conjugate(x))                                                                                                       

In [47]: expr                                                                                                                                  
Out[47]: 
          ⎛_⎞
cot(x)⋅cot⎝x⎠

In [48]: print(expr.is_real)                                                                                                                   
None
```
However I think that `cot(conjugate(x))` is the same as `conjugate(cot(x))`
```julia
In [57]: cot(conjugate(x)) - conjugate(cot(x))                                                                                                 
Out[57]: 0
```
So `cot(x)*cot(conjugate(x)) = cot(x)*conjugate(cot(x)) = abs(cot(x))**2` and should be real.
