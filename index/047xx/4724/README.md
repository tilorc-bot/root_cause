# 4724: sympify of logical operations gets confused with ==

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4724](https://github.com/sympy/sympy/issues/4724) |
| **State** | open |
| **Labels** | `Bug`, `Needs Better Patch`, `imported`, `parsing` |
| **Opened** | 2009-09-01 |
| **Updated** | 2021-11-19 |

## Body

```
I am using sympy 0.6.5 on linux but I see the behavior on windows too.

In [10]: sympy.sympify('A>2')
Out[10]: 2 < A

In [11]: sympy.sympify('A==2')
Out[11]: False


I even tried using the verbose "Equality" function:

This works and returns an expression that prints a "A == 2"
In [16]: sympy.sympify('Equality(A,2)')
Out[16]: A == 2

But "A == 2" will not sympify
In [17]: sympy.sympify('A == 2')
Out[17]: False

Using Equality() is very verbose so I was hoping that it was possible to 
get == working.

--Tom
```

Original issue for #4724: http://code.google.com/p/sympy/issues/detail?id=1625
Original author: https://code.google.com/u/110078974596186779257/

