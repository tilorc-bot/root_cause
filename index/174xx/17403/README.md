# 17403: secondquant.Dagger cannot interpret scalar symbols

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17403](https://github.com/sympy/sympy/issues/17403) |
| **State** | open |
| **Labels** | `physics.quantum` |
| **Opened** | 2019-08-13 |
| **Updated** | 2022-10-20 |

## Body

The following code
```Python
from sympy import symbols
from sympy.physics.secondquant import Dagger
x = symbols('x', real=True)
xd = Dagger(x)
print(xd)
```
prints 
> Dagger(x)

i.e. Dagger does not recognise the symbol `x` as representing a scalar and the expression cannot be evaluated further. This means that even for very simple expressions such as `x*B(i)`, applying Dagger does not give the expected result. 

This can be contrasted with the `sympy.physics.quantum.Dagger` which does perform the expected behaviour for the scalar `x`, but not for the creation and annihilation operators (see #5980).
