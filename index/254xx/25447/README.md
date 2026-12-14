# 25447: nsolve and trignometric equation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25447](https://github.com/sympy/sympy/issues/25447) |
| **State** | open |
| **Labels** | `solvers.nsolve` |
| **Opened** | 2023-07-30 |
| **Updated** | 2024-06-06 |

## Body

Hi
I am trying to solve 2 simultaneous trignometric equation numerically using sympy nsolve.

```python
from sympy import *
x, y = symbols("x y",real=True)
solutions = nsolve([ Eq(sin(x) + (y-x)*cos(x), 0.) , Eq(-1.5*(y-x)*sin(1.5*x) + cos(1.5*x) - 2., 0.) ], [x,y], [0.1,0.1])
```

I get the following error
```python
Exception has occurred: TypeError
'>=' not supported between instances of 'NoneType' and 'int'
```
The solution of the equation can be found by running the same problem on wolfram alpha website:
solve sin(x) + (y-x)*cos(x) ==0 and -1.5*(y-x)*sin(1.5*x) + cos(1.5*x) - 2 ==0

Please let me know how I can get the numeric solution to the problem.


