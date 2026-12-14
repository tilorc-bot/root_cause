# 17052: refine doesn't simplify conjugate. Maybe bug in python 3?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17052](https://github.com/sympy/sympy/issues/17052) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2019-06-19 |
| **Updated** | 2019-06-21 |

## Body

Im running the following code:
```
from sympy import refine, Q
from sympy.functions import conjugate
from sympy.abc import x
refine(conjugate(x),Q.real(x))
```
In my computer, the result is conjugate(x)
In SymPy Live Shell, the result is correct: x

The only difference that I can see is the python version. 3.6.8 in my computer vs 2.7 in the live shell.

Am I doing something wrong?

Thanks
Jaime.
