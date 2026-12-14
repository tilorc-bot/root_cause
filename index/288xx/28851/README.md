# 28851: nonlinsolve returns EmptySet for re/im equations

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28851](https://github.com/sympy/sympy/issues/28851) |
| **State** | open |
| **Labels** | `solvers.nonlinsolve` |
| **Opened** | 2025-12-28 |
| **Updated** | 2025-12-29 |

## Body

```python
from sympy import *
x = symbols('x')
nonlinsolve([re(x) - 1, im(x) - 2], [x])  #output:- Empty set(phi) but Expected: {(1 + 2*I,)} 
```
Tested on:- SymPy version:- `1.14.0`
