# 21098: `quantile` returns a set for continuous random variables

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21098](https://github.com/sympy/sympy/issues/21098) |
| **State** | open |
| **Labels** | `stats` |
| **Opened** | 2021-03-16 |
| **Updated** | 2022-01-26 |

## Body

It seems that for triangular random variables (and perhaps for other kinds of random variables), `quantile` returns a set rather than a function.  Perhaps the quantile method should take into account that quantiles of a random variable are increasing functions.

```
In [33]: tri=Triangular('T',0,1,S.Half)

In [34]: qf=quantile(tri)(x)

In [35]: qf                                                                                                                     
Out[35]: 
⎧                                ⎛           ⎧       _______           _______    ⎫⎞            
⎪⎛           ⎧-√2⋅√x   √2⋅√x⎫⎞   ⎜           ⎪  √2⋅╲╱ 1 - x       √2⋅╲╱ 1 - x     ⎪⎟            
⎪⎜[0, 1/2) ∩ ⎨───────, ─────⎬⎟ ∪ ⎜[1/2, 1) ∩ ⎨- ──────────── + 1, ──────────── + 1⎬⎟  for x ≥ 0 
⎨⎝           ⎩   2       2  ⎭⎠   ⎜           ⎪       2                 2          ⎪⎟            
⎪                                ⎝           ⎩                                    ⎭⎠            
⎪                                                                                               
⎩                                        nan                                              otherw

       
       
∧ x ≤ 1
       
       
       
ise    
```


