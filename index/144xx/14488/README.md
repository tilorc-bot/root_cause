# 14488: Codegen fails when used on Matrix object

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14488](https://github.com/sympy/sympy/issues/14488) |
| **State** | open |
| **Labels** | `codegen`, `utilities.codegen` |
| **Opened** | 2018-03-12 |
| **Updated** | 2025-05-13 |

## Body

I'm trying to make sense of what codegen is doing here. I've stripped this down to a simple test case to show the problem, though the real situation is more complicated.

I want to generate a function that takes input arguments and returns an array of values. Codegen appears to be creating a dummy output argument in order to facilitate this. However, it is not clear to me how I am supposed to reference this argument from python in the case where I need to specify the input arguments (with argument_sequence). 

I also see this problem with Fortran.

Thanks in advance!

```
Python 3.6.4 |Anaconda custom (64-bit)| (default, Jan 16 2018, 12:04:33) 
[GCC 4.2.1 Compatible Clang 4.0.1 (tags/RELEASE_401/final)] on darwin
Type "help", "copyright", "credits" or "license" for more information.

>>> from sympy import *; from sympy.abc import *; from sympy.utilities.codegen import codegen
>>> codegen(('test', Matrix([0, 1, x**2])), 'C')

[('test.c', '/******************************************************************************\n *                      Code generated with sympy 1.1.1                       *\n *                                                                            *\n *              See http://www.sympy.org/ for more information.               *\n *                                                                            *\n *                       This file is part of \'project\'                       *\n ******************************************************************************/\n#include "test.h"\n#include <math.h>\n\nvoid test(double x, double *out_6665829299164070667) {\n\n   out_6665829299164070667[0] = 0;\n   out_6665829299164070667[1] = 1;\n   out_6665829299164070667[2] = pow(x, 2);\n\n}\n'), ('test.h', "/******************************************************************************\n *                      Code generated with sympy 1.1.1                       *\n *                                                                            *\n *              See http://www.sympy.org/ for more information.               *\n *                                                                            *\n *                       This file is part of 'project'                       *\n ******************************************************************************/\n\n\n#ifndef PROJECT__TEST__H\n#define PROJECT__TEST__H\n\nvoid test(double x, double *out_6665829299164070667);\n\n#endif\n\n")]

>>> codegen(('test', Matrix([0, 1, x**2])), 'C', argument_sequence=(x,))
 
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "/Users/woodscn/anaconda3/lib/python3.6/site-packages/sympy/utilities/codegen.py", line 2024, in codegen
    global_vars))
  File "/Users/woodscn/anaconda3/lib/python3.6/site-packages/sympy/utilities/codegen.py", line 655, in routine
    raise CodeGenArgumentListError(msg, missing)
sympy.utilities.codegen.CodeGenArgumentListError: ("Argument list didn't specify: out_6665829299164070667 ", [OutputArgument(out_6665829299164070667, Matrix([
[   0],
[   1],
[x**2]]), out_6665829299164070667)])

```
