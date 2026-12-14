# 17837: Need to call simplify twice to get zero for poly in I

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17837](https://github.com/sympy/sympy/issues/17837) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2019-11-01 |
| **Updated** | 2021-05-21 |

## Body

Given this expression:
```python
e = -32*I*(2 + 2*I*(-1 - I) - (1 - I)**2) - ((-2 + (-1 - I)**2)*(-1 - I) + 4*I)*((2 - 6*I)*(4 + 4*I*(-1 - I) - 2*(1 - I)**2) + (-4 + 4*I)*(6 + 2*I*(-1 - I) - (1 - I)**2))
```
we have:
```julia
In [11]: e                                                                                                                                     
Out[11]: 
       ⎛                          2⎞   ⎛⎛             2⎞               ⎞ ⎛          ⎛                            2⎞              ⎛           
- 32⋅ⅈ⋅⎝2 + 2⋅ⅈ⋅(-1 - ⅈ) - (1 - ⅈ) ⎠ - ⎝⎝-2 + (-1 - ⅈ) ⎠⋅(-1 - ⅈ) + 4⋅ⅈ⎠⋅⎝(2 - 6⋅ⅈ)⋅⎝4 + 4⋅ⅈ⋅(-1 - ⅈ) - 2⋅(1 - ⅈ) ⎠ + (-4 + 4⋅ⅈ)⋅⎝6 + 2⋅ⅈ⋅(-1

               2⎞⎞
 - ⅈ) - (1 - ⅈ) ⎠⎠

In [12]: simplify(e)                                                                                                                           
Out[12]: 
                   2
-128⋅ⅈ + 64⋅(1 + ⅈ) 

In [13]: simplify(simplify(e))                                                                                                                 
Out[13]: 0
```
I'm not sure exactly how simplify does this but `expand` is sufficient on the second pass:
```julia
In [14]: expand(simplify(e))                                                                                                                   
Out[14]: 0
```
I think that simplify should get the zero here without needing to be called twice.
