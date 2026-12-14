# 25876: `return mathml(str,printer="presentation")` returns a `RecursionError`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25876](https://github.com/sympy/sympy/issues/25876) |
| **State** | open |
| **Labels** | `printing.mathml` |
| **Opened** | 2023-11-05 |
| **Updated** | 2024-01-01 |

## Body

OS version:MacOS14
Python version:3.11.5
Python environment:`python3 -m venv /UserPath/math-sympy`
Describe:
- the code:
```
from sympy import *

#import vector modual from sympy
from sympy.vector import *

#import for generate mathml fomat result
from sympy.printing.mathml import print_mathml

'''
#first way to define the function
#the funciton to convert expr to mathml format
def mconvert(str):
   return mathml(str,printer="presentation")
'''

#second way to define to function
mconvert = lambda str:mathml(str,printer="presentation")

#vector module 
coor_N = CoordSys3D('N')
v1 = coor_N.i
v2 = coor_N.j

#this line will return an error
v4 = mconvert(v1|v2)

#or like this,it will return an error
#v4=mconvert(v1.outer(v2))

#this line works well
v4 = mathml(v1|v2,printer="presentation")
print(v4)

#this line works well,too
print_mathml(v1|v2,printer="presentation")
```
- bug returned
```
  File "/Users/zzp/workspace/app/math-sympy/lib/python3.11/site-packages/sympy/printing/str.py", line 998, in sstr
    s = p.doprint(expr)
        ^^^^^^^^^^^^^^^
  File "/Users/zzp/workspace/app/math-sympy/lib/python3.11/site-packages/sympy/printing/printer.py", line 292, in doprint
    return self._str(self._print(expr))
                     ^^^^^^^^^^^^^^^^^
  File "/Users/zzp/workspace/app/math-sympy/lib/python3.11/site-packages/sympy/printing/printer.py", line 309, in _print
    return getattr(expr, self.printmethod)(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zzp/workspace/app/math-sympy/lib/python3.11/site-packages/sympy/vector/dyadic.py", line 226, in _sympystr
    printer._print(self.args[0]), printer._print(self.args[1]))
    ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
  File "/Users/zzp/workspace/app/math-sympy/lib/python3.11/site-packages/sympy/printing/printer.py", line 309, in _print
    return getattr(expr, self.printmethod)(self, **kwargs)
           ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
RecursionError: maximum recursion depth exceeded
```
- after debug,i found the key of the problem is the function `mconvert` which is defined like the first way or the second way.and when i convert the result of two vectors' outer product,like `v1|v2`or`v1.outer(v2)`,i will get error information above.i dnnot know why python cannot return the result of mathml.by the way, the function `mconvert` can work by using args like `v1` or `v1&v2` or `v1^v2`.

> i am not sure if it's a bug or a mistake i made,and do not know if it is the right place to report the *bug*,sorry~
