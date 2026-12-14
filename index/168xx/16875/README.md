# 16875: dsolve can't solve an integrable system of ODEs

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16875](https://github.com/sympy/sympy/issues/16875) |
| **State** | open |
| **Labels** | `solvers.dsolve`, `solvers.dsolve.system` |
| **Opened** | 2019-05-22 |
| **Updated** | 2021-08-14 |

## Body

Coming from StackOverflow:
https://stackoverflow.com/questions/56133257/sympy-limitations-in-the-computation-ability-of-dsolve-function/56265636#56265636

The system of ODEs is 
```python
from sympy import *
x = symbols('x')
EI1,EI2,EI3,a1,a2,a3,Qh,Mecc = symbols('EI1 EI2 EI3 a1 a2 a3 Qh Mecc')
u1,u2,u3 = symbols('u1 u2 u3', cls=Function)

eq = (Eq(EI1*diff(u1(x),x,x,x,x)+EI2*diff(u2(x),x,x,x,x)+EI3*diff(u3(x),x,x,x,x), Qh),Eq(a1*EI1*diff(u1(x),x,x,x,x)+a2*EI2*diff(u2(x),x,x,x,x)+a3*EI3*diff(u3(x),x,x,x,x),Mecc),Eq((u1(x)+u3(x))/2,u2(x)))
```
This comes out as:
```julia
In [83]: eq[0]                                                                                                                    
Out[83]: 
      4                4                4            
     d                d                d             
EI₁⋅───(u₁(x)) + EI₂⋅───(u₂(x)) + EI₃⋅───(u₃(x)) = Qh
      4                4                4            
    dx               dx               dx             

In [84]: eq[1]                                                                                                                    
Out[84]: 
         4                   4                   4              
        d                   d                   d               
EI₁⋅a₁⋅───(u₁(x)) + EI₂⋅a₂⋅───(u₂(x)) + EI₃⋅a₃⋅───(u₃(x)) = Mecc
         4                   4                   4              
       dx                  dx                  dx               

In [85]: eq[2]                                                                                                                    
Out[85]: 
u₁(x)   u₃(x)        
───── + ───── = u₂(x)
  2       2  
```

The third equation makes this a DAE system but even after differentiating that 4 times dsolve can't solve it. The resulting system of equations can be rearranged (e.g. using solve) into the form `u1(x).diff(x,4)=const` and similar for u2 and u3. At that point all that is needed is to integrate the rhs 4 times.
