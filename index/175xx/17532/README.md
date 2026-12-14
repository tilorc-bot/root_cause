# 17532: Interval not sure if it contains its bounds

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17532](https://github.com/sympy/sympy/issues/17532) |
| **State** | open |
| **Labels** | `core`, `sets` |
| **Opened** | 2019-08-28 |
| **Updated** | 2019-08-28 |

## Body

This is perhaps related to the issues that @smichr has been raising (e.g. #17530). I notice while working on #17256 that Interval isn't sure if its end points are included when they are arbitrary symbols without assumptions:
```julia
In [6]: m = Symbol('m') 

In [7]: Interval(m, m+1).contains(m)  
Out[7]: m ≥ m ∧ m ≤ m + 1

In [8]: m = Symbol('m', real=True) 

In [9]: Interval(m, m+1).contains(m) 
Out[9]: True
```
This is another example where in principle we could substitute m as an invalid non-extended_real number that would lead to an exception so we are prevented from making obvious conclusions like:
```julia
In [12]: from sympy.abc import m

In [13]: m >= m 
Out[13]: m ≥ m

In [14]: m <= m+1   
Out[14]: m ≤ m + 1
```

