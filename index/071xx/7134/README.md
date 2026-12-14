# 7134: fibonacci(n) + fibonacci(n + 1) not simplified

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7134](https://github.com/sympy/sympy/issues/7134) |
| **State** | open |
| **Labels** | `concrete`, `simplify` |
| **Opened** | 2013-09-29 |
| **Updated** | 2019-04-16 |

## Body

```
>>> n= symbols('n', integer=True, positive=True)
>>> (fibonacci(n)+fibonacci(n+1)).simplify()
fibonacci(n) + fibonacci(n + 1)

Should return: fibonacci(n + 2)
```

Original issue for #7134: http://code.google.com/p/sympy/issues/detail?id=4035
Original author: https://code.google.com/u/118279007905392951376/

