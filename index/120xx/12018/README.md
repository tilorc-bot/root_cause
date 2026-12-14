# 12018: solution not found by Sum and gosper_sum

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12018](https://github.com/sympy/sympy/issues/12018) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2017-01-04 |
| **Updated** | 2019-03-13 |

## Body

This should be found by `gosper_sum`. It is Exercise 5.7.11a from the A==B book.
```
>>> binomial(n + 1, k)/2**(n + 1) - binomial(n, k)/2**n
 -n - 1 ⎛n + 1⎞    -n ⎛n⎞
2      ⋅⎜     ⎟ - 2  ⋅⎜ ⎟
        ⎝  k  ⎠       ⎝k⎠
>>> Sum(_,(k,0,n))
  n                              
 ____                            
 ╲                               
  ╲   ⎛ -n - 1 ⎛n + 1⎞    -n ⎛n⎞⎞
   ╲  ⎜2      ⋅⎜     ⎟ - 2  ⋅⎜ ⎟⎟
   ╱  ⎝        ⎝  k  ⎠       ⎝k⎠⎠
  ╱                              
 ╱                               
 ‾‾‾‾                            
k = 0                            
>>> gosper_sum(binomial(n + 1, k)/2**(n + 1) - binomial(n, k)/2**n,k)
>>>
```
