# 15890: Floats with equal repr are unequal

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15890](https://github.com/sympy/sympy/issues/15890) |
| **State** | open |
| **Labels** | `floats` |
| **Opened** | 2019-01-31 |
| **Updated** | 2019-01-31 |

## Body

This is coming from #15770.

SymPy can create floats that are unequal and compare unequal but have the same `repr`:
```julia
In [65]: s1 = integrate(2*exp(1.6*x)*exp(x))                                                                                                   

In [66]: s2 = 0.769230769230769*exp(2.6*x)                                                                                                     

In [67]: s1                                                                                                                                    
Out[67]: 
                   2.6⋅x
0.769230769230769⋅ℯ     

In [68]: s2                                                                                                                                    
Out[68]: 
                   2.6⋅x
0.769230769230769⋅ℯ     

In [69]: repr(s1) == repr(s2)                                                                                                                  
Out[69]: True

In [70]: s1 == s2                                                                                                                              
Out[70]: False

In [7]: s1 - s2                                                                                                                                
Out[7]: 
                      2.6⋅x
2.22044604925031e-16⋅ℯ     
```
The repr of the float should ideally be sufficient to recreate the same float or at least the same number even if the precision is different.

