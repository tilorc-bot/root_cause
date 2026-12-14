# 22584: quintic no longers is solved in 1.9 (regression)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22584](https://github.com/sympy/sympy/issues/22584) |
| **State** | open |
| **Labels** | `solvers.solve` |
| **Opened** | 2021-12-01 |
| **Updated** | 2022-02-04 |

## Body

from [SO](https://stackoverflow.com/questions/70179741/using-sympy-to-rearrange-an-expression?noredirect=1#comment124071868_70179741):

```python
from sympy import *
T_i, T_p = symbols('T_i T_p')
eq = Eq(1.32*(T_i - T_p)**1.25 + 58.5*T_i, 3774)
solve(eq, T_p)
```
The above gives `[]` in 1.9 but previously gave 5 solutions (1 of which is valid, I believe, and the others do not resolve in checksol to be excluded).

The source of the issue is changes in `unrad`:
```python
unrad(2925*T_i + 66*(T_i - T_p)**(5/S(4)) - 188700, T_p) 

1.9 unrads as 

-234256*T_i**5 + 1171280*T_i**4*T_p + 903687890625*T_i**4 - 2342560*T_i**3*T_p**2 - 233197818750000*T_i**3 + 2342560*T_i**2*T_p**3 + 22566373537500000*T_i**2 - 1171280*T_i*T_p**4 - 970546937100000000*T_i + 234256*T_p**5 + 15653180088100000000

pre-1.9 unrads as 

(22*_p**5 + 975*T_i - 62900, [_p, _p**4 - T_i + T_p])
```
The latter can be solved but the former is not solved by `solve`. It's interesting to keep a constant in the change-of-variables which also appears in the equation to be solved...but since it is a constant, this is not of concern. So that ability removed in #21276 should be restored.

