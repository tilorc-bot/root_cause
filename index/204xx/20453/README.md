# 20453: arg function does not understand simple phase symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20453](https://github.com/sympy/sympy/issues/20453) |
| **State** | open |
| **Labels** | `functions` |
| **Opened** | 2020-11-19 |
| **Updated** | 2020-11-30 |

## Body

Running from the latest master (b3cae120dad022dd83e338df69c45f60dd95efd9):

~~~
>>> from sympy import exp, I, arg, symbols
>>> ϕ = symbols('phi', positive=True)
>>> ϕ.is_real
True
>>> ϕ.is_positive
True
>>> arg(exp(I * ϕ))
arg(exp(I*phi))
~~~

I would expect this to be smart enough to return just `ϕ`.
