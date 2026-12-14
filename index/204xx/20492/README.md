# 20492: Improve MV Derivative support in collect

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20492](https://github.com/sympy/sympy/issues/20492) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2020-11-25 |
| **Updated** | 2020-11-27 |

## Body

From SO:
https://stackoverflow.com/questions/65013398/sympy-trouble-with-simplifying-partial-derivatives

```python
In [68]: e = -2*Derivative(sinh(x)*cosh(y), y)*Derivative(sinh(x)*cosh(y), x, (y, 2))                                             

In [69]: e                                                                                                                        
Out[69]: 
                          3                   
   ∂                     ∂                    
-2⋅──(sinh(x)⋅cosh(y))⋅──────(sinh(x)⋅cosh(y))
   ∂y                    2                    
                       ∂y  ∂x                 

In [70]: simplify(e)                                                                                                              
---------------------------------------------------------------------------
...

~/current/sympy/sympy/sympy/simplify/radsimp.py in parse_derivative(deriv)
    215                 order += 1
    216             else:
--> 217                 raise NotImplementedError(
    218                     'Improve MV Derivative support in collect')
    219 

NotImplementedError: Improve MV Derivative support in collect
```
I'm not sure what the error means...
