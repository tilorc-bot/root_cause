# 26328: Improve the plot of floor()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#26328](https://github.com/sympy/sympy/issues/26328) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2024-03-08 |
| **Updated** | 2024-04-22 |

## Body

With current Sympy 1.12, the code
```python
from sympy import symbols, floor
from sympy.plotting import plot

x = symbols('x')
plot(floor(x))
```
gives
![plot](https://github.com/sympy/sympy/assets/21648/253ecdd3-bffc-4da9-91b8-b608088b7d2a)

This graph should not be connected at the discontinuities. Instead, full and empty circles should be plot there, to see where the actual value is. Compare 
![image](https://github.com/sympy/sympy/assets/21648/11c875b7-80b3-453b-acd4-0174fb09a2d5)
from https://en.wikipedia.org/wiki/Floor_and_ceiling_functions .
