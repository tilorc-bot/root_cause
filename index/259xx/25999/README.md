# 25999: Bunch-up arguments in an array for `codegen`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25999](https://github.com/sympy/sympy/issues/25999) |
| **State** | open |
| **Labels** | `Documentation`, `codegen` |
| **Opened** | 2023-12-18 |
| **Updated** | 2024-01-09 |

## Body

I am moving from MATLAB symbolic toolbox to `sympy`. I have a big symbolic code that generates equations of motion for a quadcopter and the goal is to generate C/C++ code out of those equations of motion. The `KanesMethod` has worked super nicely for me. However, I've hit a dead-end in generating C code.

I would like to set input arguments as arrays, while the `sympy` code defines each symbol individually. Here is what I mean, let's say I have two state variables `q1, u1` which are defined using `dynamicsymbols`. At the end of the `KanesMethod`, I can extract the mass matrix and forcing to solve for the state derivatives. I would like to follow the derivative solver argument structure, where all the state variables would be defined in a single array and the return value would also be an array. However, I have not found any way so far to bunch-up the input arguments `q1, u1` in a single array.

Following is a much more simplified working example.
```
import sympy
import sympy.utilities.codegen

x, y, z = sympy.symbols("x y z", real=True);
f = x**2 + y**2 + z**2;

[(c_name, c_code), (h_name, c_header)] = sympy.utilities.codegen.codegen(('test',f),'C',argument_sequence=(sympy.Matrix([x,y,z])));
print(c_code);
```

Result:
```
/******************************************************************************
 *                       Code generated with SymPy 1.12                       *
 *                                                                            *
 *              See http://www.sympy.org/ for more information.               *
 *                                                                            *
 *                       This file is part of 'project'                       *
 ******************************************************************************/
#include "test.h"
#include <math.h>

double test(double x, double y, double z) {

   double test_result;
   test_result = pow(x, 2) + pow(y, 2) + pow(z, 2);
   return test_result;

}
```

Expected Result:
```
/******************************************************************************
 *                       Code generated with SymPy 1.12                       *
 *                                                                            *
 *              See http://www.sympy.org/ for more information.               *
 *                                                                            *
 *                       This file is part of 'project'                       *
 ******************************************************************************/
#include "test.h"
#include <math.h>

double test(double* in1) {

   double x = in1[0];
   double y = in1[1];
   double z = in1[2];
   double test_result;
   test_result = pow(x, 2) + pow(y, 2) + pow(z, 2);
   return test_result;

}
```

It would be great if someone can tell me whether this is currently possible or not using `codegen`.
