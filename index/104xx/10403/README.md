# 10403: nsimplify could use as_real_imag

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10403](https://github.com/sympy/sympy/issues/10403) |
| **State** | open |
| **Labels** | `core.evalf`, `simplify` |
| **Opened** | 2016-01-17 |
| **Updated** | 2019-03-20 |

## Body

``` python
>>> n = S('-I*log(1/2 - sqrt(3)*I/2)')
>>> nsimplify(n)
-I*log(1/2 - sqrt(3)*I/2)
>>> n.as_real_imag()
(-pi/3, 0)
```

