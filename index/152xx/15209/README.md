# 15209: operation time out when integrating a simple expression

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15209](https://github.com/sympy/sympy/issues/15209) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2018-09-09 |
| **Updated** | 2020-02-21 |

## Body

I am definite integrating a simple expression like: 
```python
from sympy import integrate,cos,sqrt,Symbol
x=Symbol('x')
integrate((x**3*cos(x/2)+1/2)*sqrt(4-x**2),(x,-2,2))
```
but  I can't get the answer, and I don't know why. The integrate is seems very easy for a computer to solve, and maple works out it very fast 
