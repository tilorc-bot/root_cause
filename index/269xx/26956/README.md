# 26956: integrate values with non-suitable parameters

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26956](https://github.com/sympy/sympy/issues/26956) |
| **State** | open |
| **Labels** | `floats`, `integrals`, `integrals.meijerg` |
| **Opened** | 2024-08-13 |
| **Updated** | 2024-11-20 |

## Body

For some reason integrate crashes with floats here:
```python
In [21]: from sympy import integrate, symbols
    ...: x = symbols('x')
    ...: I = Integral(x**(3/2) * (x-1/2), (x,0,1))

In [22]: I
Out[22]: 
1                  
⌠                  
⎮  1.5             
⎮ x   ⋅(x - 0.5) dx
⌡                  
0                  

In [23]: I.doit()
---------------------------------------------------------------------------
ValueError: Non-suitable parameters. 
```
