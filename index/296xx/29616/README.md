# 29616: is it a bug in idiff?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#29616](https://github.com/sympy/sympy/issues/29616) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2026-03-30 |
| **Updated** | 2026-03-30 |

## Body

`idiff` should compute derivatives of an equation = 0.

So I ran into a problem. 
```
import sympy as sp


x,y = sp.symbols('x y')


F1 = x**2+y**2 - 9
F2 = (x**2+y**2 - 9)/sp.exp((x+y)/1000)
```

Notice that solutions for `F1=0` and `F2=0` are the same, as the denominator in `F2` is always positive and smooth. However:
```
dF1 = idiff(F1,x,y)
```
returns $-y/x$ as expected, but 
```
dF2 = idiff(F2,x,y)
```
returns $\frac{- x^{2} - y^{2} + 2000 y + 9}{x^{2} - 2000 x + y^{2} - 9}$

Moreover, both `dF2.equals(dF1)` and `dF1.equals(dF2)` return `False`.

Is it a bug, or am I mistaken somewhere?

my `sp.__version__` is 1.14.0
