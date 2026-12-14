# 11304: dsolve() constants not created as symbols in Jupyter session

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11304](https://github.com/sympy/sympy/issues/11304) |
| **State** | open |
| **Labels** | `solvers.dsolve`, `solvers.dsolve.constantsimp` |
| **Opened** | 2016-06-27 |
| **Updated** | 2020-03-06 |

## Body

```
from sympy import *
equationToSolve = Eq(f(x).diff(x, x) + 9*f(x), 1)
solutionToEquation = dsolve(equationToSolve, f(x))
solutionToEquation.free_symbols
solutionToEquation.subs([(C1,0),(C2,0)])
```

fails with:

```
NameError: name 'C1' is not defined
```

however if I add:

```
C1, C2 = symbols('C1 C2')
```

before the substitution, the code works.  

Should `dsolve()` add constants as symbols to the session?

