# 14752: Issues with ordinals module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14752](https://github.com/sympy/sympy/issues/14752) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2018-05-29 |
| **Updated** | 2019-02-11 |

## Body

I just noticed the new ordinals module (https://github.com/sympy/sympy/pull/13682). There are a few issues with it (sorry I didn't notice this when it was being reviewed).

- The printing should be defined in the printers in sympy.printing, not in `__str__` (also side note here, methods should not define behavior for subclasses. If you want to define behavior on a subclass, put the method on the subclass. I'm referring to [this](https://github.com/sympy/sympy/pull/13682/files#diff-a8f69dc0508ee33f2b4239b7fc255d18R156) line). 
- Why is the class Basic? The operations produce Mul, so either the class should be Expr, or the ordinal operators should use their own classes.
- The classes should not be on S (I am removing them over at https://github.com/sympy/sympy/pull/12524 so don't worry about this one). 
- The str printer should print `omega`, since that is what the variable name is called.
- The pretty printer should use `ω` instead of `w`. 
- Doing fancy stuff in `__eq__` is generally considered an antipattern in SymPy (objects should compare with `==` structurally, not mathematically). I haven't dug into what it is actually doing, though, so this may be OK. 

CC @ashishkg0022 
