# 26982: assumptions0 is not filled in when making a Symbol from a Function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26982](https://github.com/sympy/sympy/issues/26982) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-08-20 |
| **Updated** | 2024-08-20 |

## Body

I'm working with differential equations and being careful with my assumptions and I ran into this bug.  To deal with boundary conditions and such, I'm trying to automate turning "x(t)" into initial and final Symbols that are not a function of time (x_0, x_F) while still maintaining the assumptions (if x(t) is real, the initial and final values should be real too).  I tried to automate it, but my first try didn't work and I think it should have.  This code snippet shows the problem:
```
import sympy as sy
import unittest
t = sy.Symbol('t', positive=True, real=True)
# making x with t's assumptions works"""
x = sy.Symbol('x', **t.assumptions0) # copy assumptions
print(x.assumptions0) # dictionary is filled in, the next 2 asserts work
assert x.is_positive
assert x.is_real
# making a function has the assumptions gets odd
y = sy.Function('y', **t.assumptions0)
print(y.assumptions0) # is a property object, not a dict, but since this is a Function, probably ok?
assert y.is_positive
assert y.is_real
# y of t..
yOfT = y(t)
# the asserts pass, so the assumptions are getting used...
assert yOfT.is_positive
assert yOfT.is_real
# but the dictionary is empty
print(yOfT.assumptions0) 
```
Note that all of the asserts pass, and if I use the _assumptions dictionary instead when making y, it works (and that workaround is working great).  But the documentation said that for a general Symbol, assumptions0 should have the assumptions and it does not in this case.
