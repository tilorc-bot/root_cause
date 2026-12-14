# 9350: Integration Error (assumptions problem?)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9350](https://github.com/sympy/sympy/issues/9350) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2015-04-27 |
| **Updated** | 2021-11-19 |

## Body

Using Python 3.4 w/ Anaconda:

``` Python
In [1]: from sympy import *
In [2]: init_printing()
In [3]: import sympy
In [4]: sympy.__version__ 
Out[4]: '0.7.6'

In [5]: x, y = symbols('x y', real=True, positive=True)
In [6]: n = symbols('n', positive=True, integer=True)
In [7]: f = (x / y) ** n

In [8]: f.diff(x).integrate((x, 0, y))
Out[8]: 
  ⎛⎧                            Γ(n)                                   1            ⎞
  ⎜⎪                          ────────                             for ─ < 1 ∨ y < 1⎟
  ⎜⎪                          Γ(n + 1)                                 y            ⎟
n⋅⎜⎨                                                                                ⎟
  ⎜⎪ -n ╭─╮1, 1 ⎛1  n + 1 │  ⎞    -n ╭─╮0, 2 ⎛n + 1, 1       │  ⎞                   ⎟
  ⎜⎪y  ⋅│╶┐     ⎜         │ y⎟ + y  ⋅│╶┐     ⎜               │ y⎟      otherwise    ⎟
  ⎝⎩    ╰─╯2, 2 ⎝n    0   │  ⎠       ╰─╯2, 2 ⎝          n, 0 │  ⎠                   ⎠

In [9]: f.diff(x).integrate((x, 0, y)).simplify()
Out[9]: 
⎧                                                                   1            
⎪                              1                                for ─ < 1 ∨ y < 1
⎪                                                                   y            
⎨                                                                                
⎪   -n ⎛╭─╮1, 1 ⎛1  n + 1 │  ⎞   ╭─╮0, 2 ⎛n + 1, 1       │  ⎞⎞                   
⎪n⋅y  ⋅⎜│╶┐     ⎜         │ y⎟ + │╶┐     ⎜               │ y⎟⎟      otherwise    
⎩      ⎝╰─╯2, 2 ⎝n    0   │  ⎠   ╰─╯2, 2 ⎝          n, 0 │  ⎠⎠                   

In [10]: f.diff(x).simplify().integrate((x, 0, y))
Out[10]: 1
```

