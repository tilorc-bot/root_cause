# 20435: FCodePrinter and Integer arguments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20435](https://github.com/sympy/sympy/issues/20435) |
| **State** | open |
| **Labels** | `Bug`, `codegen`, `printing` |
| **Opened** | 2020-11-16 |
| **Updated** | 2026-02-13 |

## Body

How can I overcome the error which this code generates:

```
import sympy as sp
from sympy.utilities.autowrap import autowrap
from sympy.printing.fcode import FCodePrinter
from sympy.utilities.codegen import FCodeGen
x = sp.Symbol('x')
n = sp.Symbol('n', integer= True)
exp = sp.besselj(n+1,x**2)
printer = FCodePrinter(settings={'user_functions':{'besselj':'BESJN'}})
besjn = autowrap(exp, args=[n,x], backend="f2py", code_gen=FCodeGen(printer=printer),tempdir='autowraptmp')
```
The error is
```wrapped_code_0.f90:14:17:
   14 | autofunc = BESJN(n + 1.0d0, x**2)
      |                 1
Error: 'n' argument of 'besjn' intrinsic at (1) must be INTEGER
```
which due to FCodePrinter replacing an integer in the function argument with the float.
Removing +1 from `exp = sp.besselj(n+1,x**2)` is working fine.
