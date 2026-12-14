# 4818: implement from sympy.abc import lower, greek

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4818](https://github.com/sympy/sympy/issues/4818) |
| **State** | open |
| **Labels** | `Bug`, `Needs Better Patch`, `imported` |
| **Opened** | 2009-11-26 |
| **Updated** | 2021-11-19 |

## Body

```
smichr: 
"I wish this would raise an error... If x isn't a function, what
meaning would x(1) have? One problem with no warning being given is
that if you import everything from symp.abc as in "from symp.abc
import *" you will wipe out S and N as special sympy classes. Then,
because S(1) will not complain about not being a function,
calculations will proceed but S(1) will not behave like S.One."

This has to be fixed.
```

Original issue for #4818: http://code.google.com/p/sympy/issues/detail?id=1719
Original author: https://code.google.com/u/Vinzent.Steinberg@gmail.com/
Original owner: https://code.google.com/u/Vinzent.Steinberg@gmail.com/

