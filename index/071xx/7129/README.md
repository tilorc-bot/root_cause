# 7129: Sympy hangs on fairly simple expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7129](https://github.com/sympy/sympy/issues/7129) |
| **State** | open |
| **Labels** | `Could Close`, `series` |
| **Opened** | 2013-09-25 |
| **Updated** | 2022-08-22 |

## Body

Hi,

I'm trying to use sympy to create a symbolic Taylor series of a fairly simple expression:
```
from sympy import *
a, b, x, alpha = symbols('a b x alpha')
f = (a*x**2 +  b*x) ** (2 - alpha)
series(f, x)
```
returns 'nan'

[Wolfram alpha manages fine: ](http://www.wolframalpha.com/input/?i=taylor+series+%28a+x^2+%2B+bx%29^%282+-+2alpha%29 Help?)
```
In [49]: sympy.__version__
Out[49]: '0.7.3'
```

Original issue for #7129: http://code.google.com/p/sympy/issues/detail?id=4030
Original author: https://code.google.com/u/101140808581050767033/

