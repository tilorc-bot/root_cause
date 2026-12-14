# 24236: NumPyPrinter prints unnecessary einsum-calls w/ Assignment

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24236](https://github.com/sympy/sympy/issues/24236) |
| **State** | open |
| **Labels** | `codegen`, `printing` |
| **Opened** | 2022-11-08 |
| **Updated** | 2022-11-09 |

## Body

Dear sympy-developers,

I just noticed a strange behaviour, that happens with `sympy 1.11.1` but not with `sympy 1.10.1`. Please see the following code:
```python
from sympy import symbols
from sympy.codegen.ast import Assignment
from sympy.printing.numpy import NumPyPrinter


x0, x1, a, b = symbols("x:2 a b", real=True)
print_func = NumPyPrinter().doprint
lhs = x1
rhs = x0*a*b
print(print_func(Assignment(x1, rhs)), "Assignment looks weird")  # Looks fine with sympy 1.10.1
print(print_func(rhs), "RHS along looks good")
```
Above snippet with `sympy 1.11.1` will produce
```
x1 = numpy.einsum(",,", a, b, x0) Assignment looks weird
a*b*x0 RHS along looks good
```
but in `sympy 1.10.1` is fine:
```
x1 = a*b*x0 Assignment looks weird
a*b*x0 RHS along looks good
```

Looks like a regression to me, or is this intended behaviour? If you confirm this as a bug I can try to bisect the issue.

All the best,
Johannes
