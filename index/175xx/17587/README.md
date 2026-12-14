# 17587: CSE with Order around nonzero point loses terms

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17587](https://github.com/sympy/sympy/issues/17587) |
| **State** | open |
| **Labels** | `series`, `simplify` |
| **Opened** | 2019-09-08 |
| **Updated** | 2021-11-06 |

## Body

Using `cse` with an Order works fine if the Order is around 0:
```julia
In [16]: from sympy.simplify import cse

In [17]: e = exp(x).series(n=5)

In [18]: e
Out[18]: 
         2    3    4        
        x    x    x     ⎛ 5⎞
1 + x + ── + ── + ── + O⎝x ⎠
        2    6    24        

In [19]: cse(e)
Out[19]: 
⎛    ⎡         2    3    4        ⎤⎞
⎜    ⎢        x    x    x     ⎛ 5⎞⎥⎟
⎜[], ⎢1 + x + ── + ── + ── + O⎝x ⎠⎥⎟
⎝    ⎣        2    6    24        ⎦⎠
```
If the Order is around any other point though then `cse` absorbs all the terms into the Order:
```julia
In [20]: e = exp(x).series(x, 1, n=5)

In [21]: e
Out[21]: 
                         2            3            4                     
                ℯ⋅(x - 1)    ℯ⋅(x - 1)    ℯ⋅(x - 1)     ⎛       5       ⎞
ℯ + ℯ⋅(x - 1) + ────────── + ────────── + ────────── + O⎝(x - 1) ; x → 1⎠
                    2            6            24                         

In [22]: cse(e)
Out[22]: ([(x₀, x - 1)], [O(1; x → 1)])
```
