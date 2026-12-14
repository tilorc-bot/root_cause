# 11101: Sum.doit() fails for expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11101](https://github.com/sympy/sympy/issues/11101) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2016-05-11 |
| **Updated** | 2021-11-04 |

## Body

I tried the code as following 

``` python
from sympy import *
i,j,k,N,Ns=symbols('i j k N N_s',real=True)
n_bar=symbols(r'\bar{n} ',real=True,positive=True)
PDF_thermal=Sum(n_bar**i/(1+n_bar)**(i+1),(i,0,oo))
simplify(PDF_thermal.doit())
```

I expect to get '1', however the result is still in sum form.

```
  N                               
 ___                              
 \  `                             
  \          i              -i - 1
  /   \bar{n} *(\bar{n} + 1)      
 /__,                             
i = 0  
```

---

if I try the similar form of the expersion

``` python
PDF_thermal=Sum(n_bar**i/(1+n_bar)**i,(i,0,oo))/(1+n_bar)
simplify(PDF_thermal.doit())
```

this can give the result.

when I type above both forms in Mathematica, both can give the right result '1'

I think the Sum function  can only deal with the fractions  only when numerator and denominator have the same index power.  This is not convinent. It should  find the  factor when numerator and denominator have a know factor difference.

