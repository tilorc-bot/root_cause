# 16687: Writing the nth integral of an expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16687](https://github.com/sympy/sympy/issues/16687) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2019-04-19 |
| **Updated** | 2019-04-27 |

## Body

I can write the nth derivative of a function or expression with:
```julia
In [7]: f(x).diff((x, n))                                                                                                                                     
Out[7]: 
  n      
 d       
───(f(x))
  n      
dx  

In [10]: e = (x**2).diff((x, n))                                                                                                                              

In [11]: e                                                                                                                                                    
Out[11]: 
  n    
 d ⎛ 2⎞
───⎝x ⎠
  n    
dx  
```
Then I can use that e.g. with subs:
```julia
In [12]: e.subs(n, 1)                                                                                                                                         
Out[12]: 
d ⎛ 2⎞
──⎝x ⎠
dx    

In [13]: e.subs(n, 1).doit()                                                                                                                                  
Out[13]: 2⋅x
```

Is there a way to write the nth integral? E.g. dsolve cannot solve this ODE:
```julia
In [14]: eq = Eq(f(x).diff((x, n)), x)                                                                                                                        

In [15]: eq                                                                                                                                                   
Out[15]: 
  n          
 d           
───(f(x)) = x
  n          
dx           

In [16]: dsolve(eq)                                                                                                                                           
---------------------------------------------------------------------------
TypeError
```
Is there even a way to express the solution which is the nth integral of x wrt x?

(Actually the solution returned by dsolve would need to also involve integration constants but even so...)
