# 22867: code generation does not handle expressions with indexedBase assignments

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22867](https://github.com/sympy/sympy/issues/22867) |
| **State** | open |
| **Labels** | `codegen`, `printing` |
| **Opened** | 2022-01-15 |
| **Updated** | 2022-01-17 |

## Body


```
import sympy as sp
from sympy.codegen.ast import Assignment

J = sp.IndexedBase('J')
a = sp.Idx('a', (1, 4))
i = sp.Idx('i', (1, 4))
x = J[a] + 2 * J[i]
print(x)

print(sp.ccode(x)) #no error
print(sp.ccode(Assignment(sp.symbols('k'), a+i))) #no error
print(sp.ccode(Assignment(sp.symbols('x'), x))) #error if assigning

# `IndexConformanceException: Indices are not consistent: J[a] + 2*J[i]`

```

the Assignment issue comes up when generating functions since the output needs to be assigned to a variable
