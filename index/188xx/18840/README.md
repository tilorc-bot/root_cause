# 18840: Simplification of expressions having abs and pow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18840](https://github.com/sympy/sympy/issues/18840) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-03-12 |
| **Updated** | 2020-03-18 |

## Body

Simplification does not occur for these kind of expressions:
```python
In [56]: x = Symbol('x', zero=False)                                                                                                                                                                        

In [57]: t = Symbol('t')                                                                                                                                                                                    

In [58]: z = abs(t*abs(x)/x)**2                                                                                                                                                                             

In [59]: z                                                                                                                                                                                                  
Out[59]: 
       2
│t⋅│x││ 
│─────│ 
│  x  │ 

In [60]: z.simplify()                                                                                                                                                                                       
Out[60]: 
       2
│t⋅│x││ 
│─────│ 
│  x  │ 

```

The expression above should simplify to `abs(t)**2`
