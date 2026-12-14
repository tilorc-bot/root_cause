# 15883: Make all matrix properties accessible as @property

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15883](https://github.com/sympy/sympy/issues/15883) |
| **State** | open |
| **Labels** | `Needs Decision`, `matrices` |
| **Opened** | 2019-01-30 |
| **Updated** | 2020-01-06 |

## Body

The properties in `MatrixProperties` class in `common.py` are not accessed in consistent manner right now.
Though it may have been a very old issue.

| Properties | Functions |
|---|---|
| is_hermitian | is_symmetric |
| is_Identity | is_anti_symmetric |
| is_square | is_diagonal |
| is_lower_hessenberg | |
| is_upper_hessenberg | |
| is_lower | |
| is_upper | |

~~And also,~~

| Properties | Functions |
|---|---|
| free_symbols | atoms |
| | values |
| | is_symbolic |

~~These may not have been consistent,~~
~~though But has~~ These may be leaved as-is like before.

One of the problem it had introduced, it that some optional arguments like `simplify`would not work once it is set to property,
```
from sympy import *
a = Matrix.eye(10)
a.is_hermitian(simplify=False)
```
unlike the code advertises like it should be
https://github.com/sympy/sympy/blob/cb8a524e930266fe2f4cda39d7d0b1523c4fa38b/sympy/matrices/common.py#L1155-L1156
because `a.is_hermitian` as a whole becomes a boolean object after called if set as property, and it would not be callable.
I think there would not be a possible way to overload such thing in python nature, as something like `a.is_hermitian` to be used as property while also as `a.is_hermitian()` or `a.is_hermitian(simplify=False)`,
so literally it would be no different than making the function hardcoded with simplify.

It would also mean that it will be tricky to make compatible with legacies, if we make any changes.
Because it will simply not be usable as functions once we add `@property` decorator with it.

If it should be made changes with, I think there should be some compatibility layer added with some global variables, to make an option to choose whether to use Old_MatrixProperty class or New_MatrixProperty class,
so that it would be possible to throw some deprecation warning that you should change some global variable, and then it may be possible to use `a.is_symmetric` instead of `a.is_symmetric()` or such.
