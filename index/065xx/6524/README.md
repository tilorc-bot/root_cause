# 6524: Can't do integrate(exp(-2*c*d*x*(1-x)-2*c*x), (x, 0, p))

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6524](https://github.com/sympy/sympy/issues/6524) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2012-10-07 |
| **Updated** | 2021-11-19 |

## Body

```
c, d, x, p = symbols('c d x p')
integrate(exp(-2*c*d*x*(1-x)-2*c*x), (x, 0, p))

Just gives an Integral. http://www.wolframalpha.com/input/?i=integrate(exp(-2*c*d*x*(1-x)-2*c*x)%2C+(x%2C+0%2C+p))&dataset= gives a nice closed form answer in terms of erfi (the imaginary error function, see http://mathworld.wolfram.com/Erfi.html .
```

Original issue for #6524: http://code.google.com/p/sympy/issues/detail?id=3425
Original author: https://code.google.com/u/asmeurer@gmail.com/

