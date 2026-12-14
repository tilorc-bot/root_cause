# 4688: maxima wrapper implemented

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#4688](https://github.com/sympy/sympy/issues/4688) |
| **State** | open |
| **Labels** | `Bug`, `Needs Better Patch`, `imported`, `parsing` |
| **Opened** | 2009-08-10 |
| **Updated** | 2021-11-19 |

## Body

```
The "maxima2" branch at: http://github.com/certik/sympy/tree/maxima2 implements maxima wrapper. From the Maxima class docstring:

    """
    Pexpect wrapper to the Maxima executable.

    Examples:

    >>> from sympy.parsing.maxima_wrapper import Maxima
    >>> m = Maxima()
    >>> m.run_command("factor(8);")
    2^3
    >>> m.run_command("factor(x^2 + 2*x*y + y^2);")
    (y+x)^2

    >>> from sympy import symbols, sin
    >>> x, y = symbols("x y")
    >>> m.factor(x**2 + 2*x*y + y**2)
    (x + y)**2
    >>> m.integrate(sin(x)**2, x)
    x/2 - sin(2*x)/4
    >>> m.integrate(x**2, x, -1, 1)
    2/3

    """


Fabian, could you please check that it works on Mac?
```

Original issue for #4688: http://code.google.com/p/sympy/issues/detail?id=1589
Original author: https://code.google.com/u/104039945248245758823/
Original owner: https://code.google.com/u/104039945248245758823/

