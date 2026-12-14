# 11189: Derivative of integral not intelligent in some cases

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11189](https://github.com/sympy/sympy/issues/11189) |
| **State** | open |
| **Labels** | `Performance`, `calculus`, `integrals` |
| **Opened** | 2016-06-03 |
| **Updated** | 2019-03-16 |

## Body

``` python
diff(Integral(E**(sin(x) + cos(x))))
```

returns `exp(sin(x) + cos(x))`, as expected. However, this hangs:

``` python
Derivative(Integral(E**(sin(x) + cos(x)))).doit()
```

I guess it's trying to actually compute `integrate(E**(sin(x) + cos(x)))`, then differentiate it.

