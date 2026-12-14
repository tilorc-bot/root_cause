# 28620: lambdify fails on element wise applied functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28620](https://github.com/sympy/sympy/issues/28620) |
| **State** | open |
| **Labels** | `matrices.expressions`, `utilities.lambdify` |
| **Opened** | 2025-11-19 |
| **Updated** | 2025-12-08 |

## Body

When I try to `lambdify` a matrix symbol that has an element wise function applied with `applyfunc`, it fails with a `SyntaxError`. Tested on the Sympy Live Shell (sympy 1.14.0, python 3.12) and sympy 1.13.3 from nixpkgs with python 3.13.

```py
import sympy as sp
p = sp.MatrixSymbol('p', 4, 1)
sp.lambdify(p, p.applyfunc(lambda x: x * 2))
```
```
Traceback (most recent call last):
  File /lib/python3.12/site-packages/IPython/core/interactiveshell.py:3577 in run_code
    exec(code_obj, self.user_global_ns, self.user_ns)

  Cell In[4], line 1
    lambdify(p, p.applyfunc(lambda x: x * 2))

  File /lib/python3.12/site-packages/sympy/utilities/lambdify.py:919 in lambdify
    c = compile(funcstr, filename, 'exec')

  File <lambdifygenerated-1>:2
    return Lambda(_d, 2*_d).(p)
                            ^
SyntaxError: invalid syntax
```
