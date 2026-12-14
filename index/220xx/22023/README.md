# 22023: Integral of sum of piecewise functions depends on integration order

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22023](https://github.com/sympy/sympy/issues/22023) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `integrals` |
| **Opened** | 2021-09-05 |
| **Updated** | 2021-09-08 |

## Body

When integrating the sum of two piecewise linear functions, the result depends on the integration order, which it shouldn't. The results for the individual terms does not.

```
>>> a,b,c,d,v=symbols('a b c d v')
... p1=Piecewise((24, (a<=0.95) & (b<=0.2)),(12,a<=0.95),(v,True))
... p2=Piecewise((20, (c<=0.05) & (d<=0.2)),(10,c<=0.05),(v,True))
... p=p1+p2
... print(integrate(p1,(a,0,1),(b,0,1),(c,0,1),(d,0,1)))
... print(integrate(p1,(c,0,1),(b,0,1),(d,0,1),(a,0,1)))
... print(integrate(p2,(a,0,1),(b,0,1),(c,0,1),(d,0,1)))
... print(integrate(p2,(c,0,1),(b,0,1),(d,0,1),(a,0,1)))
... print(integrate(p1+p2,(c,0,1),(b,0,1),(d,0,1),(a,0,1)))
... print(integrate(p1+p2,(a,0,1),(b,0,1),(c,0,1),(d,0,1)))
... 
0.05*v + 13.68
0.05*v + 13.68
0.95*v + 0.6
0.95*v + 0.6
1.152*v + 12.456
1.0*v + 14.28
```
