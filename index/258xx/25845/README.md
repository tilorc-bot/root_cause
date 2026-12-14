# 25845: generalized exponential integral cannot be lambdified?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25845](https://github.com/sympy/sympy/issues/25845) |
| **State** | open |
| **Labels** | `utilities.lambdify` |
| **Opened** | 2023-10-30 |
| **Updated** | 2024-01-01 |

## Body

Not sure why this is happening, but apparently the generalized exponential integral ([sp.expint](https://docs.sympy.org/latest/modules/functions/special.html#sympy.functions.special.error_functions.expint)) cannot be lambdified and exits with a `NameError`.


```python
import sympy as sp
z = sp.Symbol("z")
nu = sp.Symbol("nu")

lambda_expint = sp.lambdify([nu, z], sp.expint(nu, z))
lambda_expint(.1, .2)

>>>   File <lambdifygenerated-22>:2 in _lambdifygenerated
>>>    return expint(nu, z)
>>>
>>> NameError: name 'expint' is not defined
```

Using `.evalf()` works just fine:
```python
sp.expint(.1, .2).evalf() 
>>> 3.5364155916973
```

Using a custom implementation via [sp.uppergamma](https://docs.sympy.org/latest/modules/functions/special.html#sympy.functions.special.gamma_functions.uppergamma) also seems to do the job nicely:
```python
import sympy as sp
z = sp.Symbol("z")
nu = sp.Symbol("nu")

lambda_expint_custom = sp.lambdify([nu, z], z**(nu-1) * sp.uppergamma(1-nu, z))
lambda_expint_custom(.1, .2)
>>> 3.5364155916973
```







