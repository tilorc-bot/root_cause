# 15897: Evalf of piecewise doesn't fully eval

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15897](https://github.com/sympy/sympy/issues/15897) |
| **State** | open |
| **Labels** | `core.evalf`, `functions.elementary.piecewise` |
| **Opened** | 2019-01-31 |
| **Updated** | 2019-04-03 |

## Body

Calling evalf on a piecewise doesn't evalf the subexpressions properly:
```julia
In [99]: (I**I)                                                                                                                                
Out[99]: 
 ⅈ
ⅈ 

In [100]: (I**I).evalf()                                                                                                                       
Out[100]: 0.207879576350762

In [101]: Piecewise((I**I, x>1), (1, True))                                                                                                    
Out[101]: 
⎧ ⅈ           
⎪ⅈ   for x > 1
⎨             
⎪1   otherwise
⎩             

In [102]: Piecewise((I**I, x>1), (1, True)).evalf()                                                                                            
Out[102]: 
⎧ ⅈ            
⎪ⅈ    for x > 1
⎨              
⎪1.0  otherwise
⎩           
