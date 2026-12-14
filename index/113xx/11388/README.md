# 11388: Series of Integral returns evaluated expansion

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11388](https://github.com/sympy/sympy/issues/11388) |
| **State** | open |
| **Labels** | `integrals`, `series` |
| **Opened** | 2016-07-13 |
| **Updated** | 2022-01-11 |

## Body

Consider the difference:

``` python
In [20]: Derivative(sin(x), x).series(x)
Out[20]: 
  ⎛  5⎞     ⎛  3 ⎞                
d ⎜ x ⎟   d ⎜-x  ⎟   d        ⎛ 6⎞
──⎜───⎟ + ──⎜────⎟ + ──(x) + O⎝x ⎠
dx⎝120⎠   dx⎝ 6  ⎠   dx           

In [21]: Integral(-cos(x), x).series(x)
Out[21]: 
      3     5        
     x     x     ⎛ 6⎞
-x + ── - ─── + O⎝x ⎠
     6    120        
```

_Derivative_ is expanded into a series of unevaluated derivatives. Shouldn't _Integral_ be expanded as a series of unevaluated integrals as well.

