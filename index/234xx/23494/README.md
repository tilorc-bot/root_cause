# 23494: Integral with float exponent leads has incorrect sign

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23494](https://github.com/sympy/sympy/issues/23494) |
| **State** | open |
| **Labels** | `Wrong Result`, `floats`, `integrals`, `integrals.definite`, `integrals.meijerg`, `simplify` |
| **Opened** | 2022-05-13 |
| **Updated** | 2026-09-05 |

## Body

From SO:
https://stackoverflow.com/questions/72223270/sympy-evaluates-integral-sign-wrong

With a float exponent `0.5` the integral comes out with the wrong sign:
```python
In [11]: i = Integral((1-x**2)**y/(4*x), (x, 1/sqrt(2), 1))

In [12]: i
Out[12]: 
1              
⌠              
⎮          y   
⎮  ⎛     2⎞    
⎮  ⎝1 - x ⎠    
⎮  ───────── dx
⎮     4⋅x      
⌡              
√2             
──             
2              

In [13]: i.subs(y, .5).doit()
Out[13]: 
        ┌─  ⎛-0.5, -0.5 │  ⎞                        ┌─  ⎛-0.5, -0.5 │  ⎞
0.25⋅ⅈ⋅ ├─  ⎜           │ 1⎟ - 0.176776695296637⋅ⅈ⋅ ├─  ⎜           │ 2⎟
       2╵ 1 ⎝   0.5     │  ⎠                       2╵ 1 ⎝   0.5     │  ⎠

In [14]: N(_)    #  wrong sign:
Out[14]: -0.0435667014582489 - 2.68e-17⋅ⅈ

In [15]: i.subs(y, S.Half).doit()
Out[15]: 
  √2   acosh(√2)
- ── + ─────────
  8        4    

In [16]: N(_)
Out[16]: 0.0435667014582489

In [17]: i.subs(y, S.Half).evalf()
Out[17]: 0.0435667014582489
```
The integral seems to be evaluated by meijerg so I guess that the bug is in there somewhere.
