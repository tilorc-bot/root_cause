# 18179: NameError from lambdify with hyper/exp_polar

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#18179](https://github.com/sympy/sympy/issues/18179) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2019-12-30 |
| **Updated** | 2020-04-29 |

## Body

Functions involving `hyper` or `exp_polar` don't lambdify correctly:
```julia
In [99]: lam = lambdify(x, hyper([1], [1], x))                                                                                    

In [100]: lam(1)                                                                                                                  
---------------------------------------------------------------------------
NameError                                 Traceback (most recent call last)
<ipython-input-100-8dfdd37fe1f2> in <module>
----> 1 lam(1)

<lambdifygenerated-7> in _lambdifygenerated(x)
      1 def _lambdifygenerated(x):
----> 2     return (hyper((1,), (1,), x))

NameError: name 'hyper' is not defined

In [101]: lam = lambdify(x, exp_polar(x))                                                                                         

In [102]: lam(1)                                                                                                                  
---------------------------------------------------------------------------
NameError                                 Traceback (most recent call last)
<ipython-input-102-8dfdd37fe1f2> in <module>
----> 1 lam(1)

<lambdifygenerated-8> in _lambdifygenerated(x)
      1 def _lambdifygenerated(x):
----> 2     return (exp_polar(x))

NameError: name 'exp_polar' is not defined
```
This causes `nsolve` to fail for equations involving these functions as in here:
https://stackoverflow.com/a/59532115/9450991
