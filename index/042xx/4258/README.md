# 4258: integrate(x/sqrt(x+y),x) doesn't do it

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4258](https://github.com/sympy/sympy/issues/4258) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `integrals` |
| **Opened** | 2008-10-16 |
| **Updated** | 2024-02-08 |

## Body

bc.. Sympy:
In [6]: integrate(x/sqrt(x+y),x)
Out[6]: 
⌠  
⎮     x  
⎮ ───────── dx
⎮   ⎽⎽⎽⎽⎽⎽⎽  
⎮ ╲╱ x + y  
⌡             

Mathematica:
               x
Integrate[-----------, x] == 
          Sqrt[x + y]
## 2 (x - 2 y) Sqrt[x + y]

```
       3
```

p. Original issue for "#4258":https://github.com/sympy/sympy/issues/4258: "http://code.google.com/p/sympy/issues/detail?id=1159":http://code.google.com/p/sympy/issues/detail?id=1159

p. Original author: "https://code.google.com/u/108972745133116904410/":https://code.google.com/u/108972745133116904410/

p. Original owner: "https://code.google.com/u/108972745133116904410/":https://code.google.com/u/108972745133116904410/

