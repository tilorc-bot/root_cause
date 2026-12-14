# 16909: nonlinsolve misses corner case when unknowns are declared as finite

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16909](https://github.com/sympy/sympy/issues/16909) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2019-05-27 |
| **Updated** | 2019-05-27 |

## Body

This is coming from #16666 

This example comes from the nonlinsolve docstring (and the main tests):
```python
from sympy import pprint, symbols, nonlinsolve
from sympy.polys.polytools import is_zero_dimensional
a, b, c, d = symbols('a, b, c, d', real=True)
eq1 =  a + b + c + d
eq2 = a*b + b*c + c*d + d*a
eq3 = a*b*c + b*c*d + c*d*a + d*a*b
eq4 = a*b*c*d - 1
system = [eq1, eq2, eq3, eq4]
is_zero_dimensional(system)
pprint(nonlinsolve(system, [a, b, c, d]), use_unicode=False)
```
The output from this is
```
  -1       1               1      -1              
{(---, -d, -, {d} \ {0}), (-, -d, ---, {d} \ {0})}
   d       d               d       d  
```
We can't have d=0 here because eq4 requires `a*b*c*d = 1` so d=0 would mean a, b or c would need to be infinite.

However if I *declare* that a, b, c and d are finite with
```
a, b, c, d = symbols('a, b, c, d', real=True, finite=True)
```
then the solution set allows d to be zero:
```
  -1       1       1      -1      
{(---, -d, -, d), (-, -d, ---, d)}
   d       d       d       d
```
Note that if #16666 is merged then real=True automatically implies finite=True so the output will be incorrect unless the symbols are declared with extended_real=True instead.
