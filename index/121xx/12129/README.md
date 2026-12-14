# 12129: solve() doesn't solve cos(2*a) = 0 in cos(a)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12129](https://github.com/sympy/sympy/issues/12129) |
| **State** | open |
| **Labels** | `solvers.solve`, `solvers.solveset` |
| **Opened** | 2017-02-05 |
| **Updated** | 2019-03-12 |

## Body

I found solve() cannot solve cos(n*a) = 0 in cos(a) when n > 1.
Following code reproduces the issue.

```python
from sympy import *

a = Symbol('a')
b = Symbol('b')

def findcos_ng(n):
    eq = cos(n*a)
    pprint(eq)
    pprint(solve(eq, cos(a)))

def findcos_ok(n):
    eq = expand_trig(cos(n*a))
    pprint(eq)
    pprint(solve(eq, cos(a)))

print("**** without expand ****")
findcos_ng(1)
findcos_ng(2)
findcos_ng(3)

print("**** with expand ****")
findcos_ok(1)
findcos_ok(2)
findcos_ok(3)
```

The output in my environment is below. If I expand the cos(n*a), sympy correctly find the solution.
But if I don't expand it, sympy cannot find it.
```
**** without expand ****
cos(a)
[0]
cos(2*a)
[]
cos(3*a)
[]
**** with expand ****
cos(a)
[0]
     2       
2*cos (a) - 1
    ___     ___ 
 -\/ 2    \/ 2  
[-------, -----]
    2       2   
     3              
4*cos (a) - 3*cos(a)
       ___     ___ 
    -\/ 3    \/ 3  
[0, -------, -----]
       2       2   
```

