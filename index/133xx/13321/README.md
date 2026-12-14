# 13321: autowrap sparse matrix with cython

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13321](https://github.com/sympy/sympy/issues/13321) |
| **State** | open |
| **Labels** | `codegen` |
| **Opened** | 2017-09-18 |
| **Updated** | 2019-02-28 |

## Body

I started off by wanting to see if sympy does something clever when generating C code for sparse matrices (something like `memset`  to set zeros and then only setting the relevant elements). 

The answer to that seems to be no, but instead what I ran into was I think a simple bug.

```
import sympy as sp
from sympy.utilities.autowrap import autowrap
from sympy.matrices import SparseMatrix

a,b=sp.symbols('a,b')
M=SparseMatrix(3,3,0)
M[0,1]=a
M[1,2]=b
autowrap(M,args=[a,b],backend='cython',tempdir='.')
```
Threw an error when compiling. See the generated C code -- `autofunc` is being declared as a `double` but treated as `double*`.

```
#include "wrapped_code_5.h"
#include <math.h>

double autofunc(double a, double b) {

   double autofunc_result;
   autofunc_result[0] = 0;
   autofunc_result[1] = a;
   autofunc_result[2] = 0;
   autofunc_result[3] = 0;
   autofunc_result[4] = 0;
   autofunc_result[5] = b;
   autofunc_result[6] = 0;
   autofunc_result[7] = 0;
   autofunc_result[8] = 0;
   return autofunc_result;

}
```
