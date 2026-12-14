# 23024: TypeError: cannot add <class 'sympy.matrices.immutable.ImmutableDenseMatrix'> and <class 'sympy.core.numbers.Zero'>

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23024](https://github.com/sympy/sympy/issues/23024) |
| **State** | open |
| **Labels** | `matrices.expressions`, `series` |
| **Opened** | 2022-02-05 |
| **Updated** | 2023-08-24 |

## Body

When attempting to evaluate and simplify a symbolic limit using Sympy it raises a **TypeError : cannot add <class 'sympy.matrices.immutable.ImmutableDenseMatrix'>
and <class 'sympy.core.numbers.Zero'>**
```
from sympy import *
a = symbols('a')
m = Matrix([[0, -a],[a,0]])
I = Matrix([[1,0],[0,1]])
n = symbols('n', integer=True)
limit = Limit(MatPow(I + m/n, n), n, oo)

limit.doit() # The error can be triggered either by .doit()
simplify(limit) # or by running simplify() on the limit
```



*It was originally asked on StackOverflow which looked like a bug.
https://stackoverflow.com/questions/70993755/sympy-limit-simplification-error-typeerror-cannot-add-immutabledensematrix-a*
