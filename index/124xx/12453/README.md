# 12453: Codegen : Complex Implementation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12453](https://github.com/sympy/sympy/issues/12453) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2017-03-29 |
| **Updated** | 2019-12-05 |

## Body

consider the following code snippet
```
>>> [(c,d),(e,f)]=codegen(("f",(x+y*I)**2),"C",header=False,empty=False)
>>> print d
#include "f.h"
#include <math.h>
double f(double x, double y) {
   double f_result;
   f_result = pow(x + I*y, 2);
   return f_result;
}
```
should generate:
```
#include "f.h"
#include <complex.h>
double complex f(double x,double y){
     double complex f_result;
     f_result = cpow( x + I*y , 2);
    return f_result;
}
```
i.e we have to add complex library for calculation involving complex symbols in c. 
