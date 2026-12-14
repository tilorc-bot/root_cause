# 20412: Diophantine tutorial

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20412](https://github.com/sympy/sympy/issues/20412) |
| **State** | open |
| **Labels** | `SymPy Live`, `solvers.diophantine` |
| **Opened** | 2020-11-12 |
| **Updated** | 2020-11-18 |

## Body

This is with regards to

`>>> from sympy.solvers.diophantine.diophantine import diop_solve`

from this [doc](https://docs.sympy.org/latest/modules/solvers/diophantine.html#sympy.solvers.diophantine.diophantine.diop_general_pythagorean)

The above import doesn't work in SymPy Live Shell:

```
Traceback (most recent call last):
  File "<string>", line 1, in <module>
ImportError: No module named diophantine
```

It would work if it were to be replaced with

`>>> from sympy.solvers.diophantine import diop_solve`

I believe this can be done by modifying the following [code](https://github.com/sympy/sympy/blob/master/doc/src/modules/solvers/diophantine.rst)

The same needs to be done for any code snippet that is of the form

`>>> from.sympy.solvers.diophantine.diophantine  import *`
