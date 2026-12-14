# 27895: use `jax.scipy.special` for printing in jax

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27895](https://github.com/sympy/sympy/issues/27895) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2025-04-05 |
| **Updated** | 2025-06-03 |

## Body

Sympy expressions with, for example, the `erf` function which get printed to jax or numpy will have the `erf` call translated to `math.erf`, but scipy will use the scipy version of the function. It seems like it should be straightforward to add to the jax known function similar to [how is done for scipy](https://github.com/sympy/sympy/blob/sympy-1.13.3/sympy/printing/numpy.py#L314-L319)

```
>>> import sympy as sp
>>> from sympy.printing.numpy import JaxPrinter, NumPyPrinter, SciPyPrinter
>>> x = sp.Symbol('x')
>>> ex = sp.erf(x)
>>> NumPyPrinter().doprint(ex)
'math.erf(x)'
>>> JaxPrinter().doprint(ex)
'math.erf(x)'
>>> SciPyPrinter().doprint(ex)
'scipy.special.erf(x)'
>>> 
```

If this proposed change seems fine, I wouldn't mind taking the time to put in a PR

