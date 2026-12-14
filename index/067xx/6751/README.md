# 6751: Make sure classes play nice with potential subclasses

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#6751](https://github.com/sympy/sympy/issues/6751) |
| **State** | open |
| **Labels** | `Bug`, `Code quality`, `Easy to Fix`, `Uncategorised`, `imported` |
| **Opened** | 2013-02-17 |
| **Updated** | 2021-11-19 |

## Body

I noticed this when fixing issue 6793 . All methods of classes that return another instance of that class should return `self.func(*args)` instead of `Class(*args)`. That way, if someone subclasses that class, that method will automatically return an instance of the subclass, instead of the super class.  

In principle, this is easy to fix. Just go through the method definitions of classes and make sure that they never create a new instance of the same class directly.  There might be some subtleties, though, where it is indeed correct to create the superclass.

Original issue for #6751: http://code.google.com/p/sympy/issues/detail?id=3652
Original author: https://code.google.com/u/asmeurer@gmail.com/
Referenced issues: #6793, #6698
Original owner: https://code.google.com/u/102137482174297837682/

