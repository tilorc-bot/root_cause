# 16415: Assumptions for zoo is_real, is_positive etc

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16415](https://github.com/sympy/sympy/issues/16415) |
| **State** | open |
| **Labels** | `assumptions`, `core` |
| **Opened** | 2019-03-24 |
| **Updated** | 2019-03-25 |

## Body

Currently on master we have:
```julia
In [1]: zoo.is_real                                                                                                                            
Out[1]: False

In [2]: zoo.is_positive                                                                                                                        
Out[2]: False

In [3]: zoo.is_negative                                                                                                                        
Out[3]: False
```
However:
```
In [4]: oo.is_real                                                                                                                             
Out[4]: True

In [5]: oo.is_positive                                                                                                                         
Out[5]: True
```

My interpretation of zoo is that it is infinite with uncertain complex phase so `oo*exp(I*theta)` for some `theta`. With that interpretation I would say that a `zoo` result could possibly be equal to an `oo` or `-oo` if the phase is `0` or `pi`.

I would therefore expect the following:
```julia
In [1]: zoo.is_real                                                                                                                            
Out[1]: None

In [2]: zoo.is_positive                                                                                                                        
Out[2]: None

In [3]: zoo.is_negative                                                                                                                        
Out[3]: None
```

Does that seem reasonable?
