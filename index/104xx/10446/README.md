# 10446: Add type declarations to C code printer.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10446](https://github.com/sympy/sympy/issues/10446) |
| **State** | open |
| **Labels** | `printing` |
| **Opened** | 2016-01-23 |
| **Updated** | 2024-11-19 |

## Body

I find myself prepending the type declaration to C code a lot and think that this should probably be an option to the printer. Something like:

```
In [3]: from sympy import ccode, symbols

In [5]: a, b = symbols('a, b')

In [6]: ccode(a**2, b)
Out[6]: 'b = pow(a, 2);'

In [7]: ccode(a**2, b, declare='double')
Out [7]: 'double b = pow(a, 2);'

In [8]: ccode(a, declare='double')
Out [8]: `double a;`
```

