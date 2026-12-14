# 21513: round() for some complex number causes TypeError: Invalid comparison of non-real zoo

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21513](https://github.com/sympy/sympy/issues/21513) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2021-05-24 |
| **Updated** | 2021-08-20 |

## Body

I am a very beginner of Sympy, so I am sorry if below report has any mistake or misunderstanding.
```
from sympy import *
x=Symbol('x')
y=Symbol('y')
nr=poly(x ** 6  -  x ** 5  -  3*x+1).nroots(500)
y=expand(nr[0]*nr[1]*nr[2]*nr[3]*nr[4]*nr[5])
print(y)
round(y)
```

The last call of round(y) causes TypeError: Invalid comparison of non-real zoo. 
sympy/core/relational.py line 706 is the place to raise this error. There is no mention of errors in the document of round() in core.html . 

As the coefficients and solution relation holds, y should be 1.0 (the constant in the given polynomial). print(y) tells that the real part of y is indeed 1.0 and the imaginary part of y is 9.1772099...e-502. I expect round(y) return 1.0.

My environment is Apple iMac with macos 15.10.7.
Python 3.9.2 (default, Mar 26 2021, 23:27:12) 
[Clang 12.0.0 (clang-1200.0.32.29)] on darwin
