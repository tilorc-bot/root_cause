# 16478: What should 0**I be?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16478](https://github.com/sympy/sympy/issues/16478) |
| **State** | open |
| **Labels** | `assumptions`, `core`, `core.evalf` |
| **Opened** | 2019-03-28 |
| **Updated** | 2019-04-06 |

## Body

I get inconsistent results with `0**I`:
```julia
In [1]: r = Pow(0, I, evaluate=False)                                                                                                          

In [2]: r                                                                                                                                      
Out[2]: 
 ⅈ
0 

In [3]: r.doit()                                                                                                                               
Out[3]: nan

In [4]: r.evalf()                                                                                                                              
Out[4]: 0

In [5]: abs(r)                                                                                                                                 
Out[5]: 1

In [6]: r.is_zero                                                                                                                              
Out[6]: False
```

One way to think about this is the limit of `x**I` as `x -> 0` which (for positive x) is the limit of `exp(I*log(x)) = cos(log(x)) + I*sin(log(x)`. In that case we have `abs(r)=1` and `r.is_zero` is False which makes sense. Also `r.doit` should give nan since the phase is unknowable. Then we should say that `r.evalf()` is incorrect and the other results are fine.

I'm sure there are other ways to think about this that lead to different conclusions though.

Taking a slightly different example:
```julia
In [8]: r = Pow(0, 1+I, evaluate=False)                                                                                                        

In [9]: r                                                                                                                                      
Out[9]: 
 1 + ⅈ
0     

In [10]: r.doit()                                                                                                                              
Out[10]: nan

In [11]: r.evalf()                                                                                                                             
Out[11]: 0

In [12]: abs(r)                                                                                                                                
Out[12]: 0

In [13]: r.is_zero   # None
```
Here we could see this as the limit of `exp((1+I)*log(x)) = x*(cos(log(x)+I*sin(log(x))` as `x->0` which would be 0. Then evalf and abs are correct but is_zero and doit are wrong.

```julia
In [14]: r = Pow(0, -1+I, evaluate=False)                                                                                                      

In [15]: r                                                                                                                                     
Out[15]: 
 -1 + ⅈ
0      

In [16]: r.doit()                                                                                                                              
Out[16]: nan

In [17]: r.evalf()                                                                                                                             
Out[17]: 0

In [18]: abs(r)                                                                                                                                
Out[18]: nan

In [19]: r.is_zero # None
```
Following the same reasoning as above this is the limit of `(1/x)*(cos(log(x))+I*sin(log(x)))` which should be zoo. Then doit should give zoo, abs should give oo, is_zero should be True, evalf should give ...?



