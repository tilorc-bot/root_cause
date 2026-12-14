# 23299: Sympy is unable to integrate this

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23299](https://github.com/sympy/sympy/issues/23299) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals.definite`, `series` |
| **Opened** | 2022-03-30 |
| **Updated** | 2022-06-17 |

## Body

Sympy is unable to integrate this equation

```
import sympy as sp
sp.init_printing(use_latex=True)

a, x = sp.symbols('a x')
sp.integrate(a * x**(a-1) * sp.ln(x), (x,0,1))

  1                 
  ⌠                 
  ⎮  a - 1          
a⋅⎮ x     ⋅log(x) dx
  ⌡                 
  0                 
```

The output from [WolframAlpha](https://www.wolframalpha.com/input?i=integrate+a+*+Power%5Bx%2C+a-1%5D*+ln%28x%29+dx+from+0+to+1) is
<img src="https://render.githubusercontent.com/render/math?math=-1/a">


Any idea why Sympy couldn't do it?
