# 11813: Sympy can't do this integral?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11813](https://github.com/sympy/sympy/issues/11813) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2016-11-06 |
| **Updated** | 2026-08-21 |

## Body

Sympy can't do this integral?

```
>>> integrate((x-t)**(-1/2)*t,(t,0,x))
Integral(t/sqrt(-t + x), (t, 0, x))

>>> integrate((x-t)**(-1/2)*t,(t,0,x))
  x              
  /              
 |               
 |      t        
 |  ---------- dt
 |    ________   
 |  \/ -t + x    
 |               
/                
0
```
