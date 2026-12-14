# 11394: Series expansion of Integral missing integration constant

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11394](https://github.com/sympy/sympy/issues/11394) |
| **State** | open |
| **Labels** | `integrals`, `series` |
| **Opened** | 2016-07-14 |
| **Updated** | 2022-01-20 |

## Body

Series of integral has no constant term:

``` python
In [5]: Integral(exp(x), x).series()
Out[5]: 
     2    3    4     5        
    x    x    x     x     ⎛ 6⎞
x + ── + ── + ── + ─── + O⎝x ⎠
    2    6    24   120  
```

while the integrate function has a constant:

``` python
In [6]: exp(x).series()
Out[6]: 
         2    3    4     5        
        x    x    x     x     ⎛ 6⎞
1 + x + ── + ── + ── + ─── + O⎝x ⎠
        2    6    24   120 
```

This could potentially lead to mistakes. SymPy does not include the integration constant for simplicity reasons in the integral result:

``` python
In [7]: Integral(exp(x), x).doit()
Out[7]: 
 x
ℯ 
```

Maybe we should include it in the series expansion?

