# 24427: Symbolic integration of asinh(1/x) doesn't evaluate unless log representation is chosen

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24427](https://github.com/sympy/sympy/issues/24427) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2022-12-26 |
| **Updated** | 2022-12-26 |

## Body

See for example 

```
import sympy as smp

x,L,a= smp.symbols ("x L a" , positive=True, nonzero=True )

a=smp.integrate(smp.asinh(1/x),(x))
a
```


vs 

```
import sympy as smp

x,L,a= smp.symbols ("x L a" , positive=True, nonzero=True )

a=smp.integrate(smp.asinh._eval_rewrite_as_log(smp.asinh,1/x),(x))
#def func(x):
#    return smp.log(x+smp.sqrt(x**2+1))

#a=smp.integrate(func(1/x), (x))  
a
 ```
 
 
![image](https://user-images.githubusercontent.com/47481645/209515926-a6328cd5-ed78-4733-9fa2-a8ea15ba05ea.png)

