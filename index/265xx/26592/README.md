# 26592: inconsistent treatment of hyperbolic functions with simplify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26592](https://github.com/sympy/sympy/issues/26592) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2024-05-12 |
| **Updated** | 2024-05-14 |

## Body

Here is my Ipython interaction with SymPy:

```
In [1]: import sympy as sp

In [2]: x, y = sp.symbols('x, y', real=True)

In [3]: sp.simplify(sp.sinh(x)**2 + 1)
Out[3]: cosh(x)**2

In [4]: sp.simplify(sp.sinh(x + y)**2 + 1)
Out[4]: cosh(x + y)**2

In [5]: sp.simplify(sp.cosh(x)**2 - 1)
Out[5]: sinh(x)**2

In [6]: sp.simplify(sp.cosh(x + y)**2 - 1)
Out[6]: cosh(x + y)**2 - 1

```

The results of the first three `In[]`- expressions meet my expectations but I would expect the Output of the last expression to yield `sp.sinh(x + y)**2`. 

```
In [7]: sp.__version__
Out[7]: '1.12'
```
