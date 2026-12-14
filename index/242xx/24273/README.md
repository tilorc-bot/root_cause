# 24273: Documentation of parameter names often incorrect in sympy.stats

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24273](https://github.com/sympy/sympy/issues/24273) |
| **State** | open |
| **Labels** | `Documentation`, `stats` |
| **Opened** | 2022-11-18 |
| **Updated** | 2022-12-07 |

## Body

For example, the documentation of `Normal` [says that parameters are named](https://github.com/sympy/sympy/blob/master/sympy/stats/crv_types.py#L3175) `mu` and `sigma`, but trying to pass those as keyword arguments fails:
```python
>>> from sympy import symbols
>>> from sympy.stats import Normal
>>> y, mu_y, sigma_y = symbols('y mu_y sigma_y')
>>> Y = Normal(y, mu=mu_y, sigma=sigma_y)
---------------------------------------------------------------------------
TypeError                                 Traceback (most recent call last)
Cell In [3], line 4
      2 from sympy.stats import Normal
      3 y, mu_y, sigma_y = symbols('y mu_y sigma_y')
----> 4 Y = Normal(y, mu=mu_y, sigma=sigma_y)

TypeError: Normal() got an unexpected keyword argument 'mu'
```
The user actually has to look at the source code (or use CPython's `inspect` module) to figure out what the parameter names are.

Looking at the docstrings in `sympy.stats` module, I also notice that the name parameter is often not documented, as if it's a [position only argument](https://peps.python.org/pep-0570/#syntax-and-semantics). But it's not specified as such in code (requires Python 3.8 and unclear if we can change that now due to backcomp).

We should update the docs so that the parameter names actually matches. Bonus points for automating this with some kind of test. I simply stumbled upon this, but a quick survey indicates that the problem is common, e.g.:
https://github.com/sympy/sympy/blob/master/sympy/stats/crv_types.py#L4523
