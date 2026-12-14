# 6520: lambdify of factorial gives error

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6520](https://github.com/sympy/sympy/issues/6520) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `utilities.lambdify` |
| **Opened** | 2012-10-03 |
| **Updated** | 2021-11-19 |

## Body


Note: This was originally reported https://github.com/sympy/sympy/issues/1554 The following code gives error

code::
```
sympy.lambdify(sympy.var("x"), sympy.functions.factorial(sympy.var("x")),"numpy")
```
error::
```
Traceback (most recent call last):
File "", line 1, in 
File "/usr/local/lib/python2.7/site-packages/sympy/utilities/lambdify.py", line 263, in lambdify
return eval(lstr, namespace)
File "", line 1
lambda x: (x!)
^
SyntaxError: invalid syntax
```

Original issue for #6520: http://code.google.com/p/sympy/issues/detail?id=3421
Original author: https://code.google.com/u/113046012287564521760/

