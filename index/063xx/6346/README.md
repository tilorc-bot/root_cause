# 6346: problem with summation() function, simple problem it do not solve

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6346](https://github.com/sympy/sympy/issues/6346) |
| **State** | open |
| **Labels** | `Bug`, `concrete`, `imported` |
| **Opened** | 2012-04-26 |
| **Updated** | 2021-11-19 |

## Body

```
This is sympy from git as of 25.04.2012:

(Example from the book A=B)

In [42]: summation( (-1)**(n+r+s)*binomial(n,r)*binomial(n,s)*binomial(n+r,r)*binomial(n+s,s)*binomial(2*n-r-s,n),(r,0,n),(s,0,n))
Out[42]:
  n     n                                                     
 ____  ____                                                   
 ╲     ╲                                                      
  ╲     ╲       n + r + s ⎛n⎞ ⎛n⎞ ⎛n + r⎞ ⎛n + s⎞ ⎛2⋅n - r - s⎞
   ╲     ╲  (-1)         ⋅⎜ ⎟⋅⎜ ⎟⋅⎜     ⎟⋅⎜     ⎟⋅⎜           ⎟
   ╱     ╱                ⎝r⎠ ⎝s⎠ ⎝  r  ⎠ ⎝  s  ⎠ ⎝     n     ⎠
  ╱     ╱                                                     
 ╱     ╱                                                      
 ‾‾‾‾  ‾‾‾‾                                                   
s = 0 r = 0                                                   



According to A=B this should have the same value as the following:

In [43]: summation( binomial(n,k)**4, (k,0,n))
Out[43]:
 ┌─  ⎛-n, -n, -n, -n │  ⎞
 ├─  ⎜               │ 1⎟
4╵ 3 ⎝   1, 1, 1     │  ⎠


Kjetil
```

Original issue for #6346: http://code.google.com/p/sympy/issues/detail?id=3247
Original author: https://code.google.com/u/101829861740325140319/

