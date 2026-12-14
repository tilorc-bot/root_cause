# 14918: Bug: Simplify, Piecewise, Q.is_true, assuming don't make sense

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14918](https://github.com/sympy/sympy/issues/14918) |
| **State** | open |
| **Labels** | `assumptions`, `simplify` |
| **Opened** | 2018-07-14 |
| **Updated** | 2019-02-09 |

## Body

sensible:
```
Mathematica 11.1.0 Kernel for Microsoft Windows (64-bit)
Copyright 1988-2017 Wolfram Research, Inc.

In[1]:= Assuming[Abs[x] < 1,  Simplify[Piecewise[{{a, Abs[x] < 1}, {b, True}}]]]

Out[1]= a

In[2]:=
```
not sensible:
```
Python 3.6.4 (default, Jan  7 2018, 15:53:53) 
Type "copyright", "credits" or "license" for more information.

IPython 4.2.1 -- An enhanced Interactive Python.
?         -> Introduction and overview of IPython's features.
%quickref -> Quick reference.
help      -> Python's own help system.
object?   -> Details about 'object', use 'object??' for extra details.

In [1]: from sympy import *

In [2]: from sympy.abc import a, b, x

In [3]: with assuming(Q.is_true(abs(x) < 1)): print(simplify(Piecewise((a, abs(x) < 1), (b, True))))

Piecewise((a, Abs(x) < 1), (b, True))

In [5]: 
```
