# 13267: BUG: Equation evaluates to FALSE if it contains a fraction

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13267](https://github.com/sympy/sympy/issues/13267) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2017-09-07 |
| **Updated** | 2019-02-14 |

## Body

The below example shows equations with quantities and a real number, an integer and a fraction. The one containing the fraction evaluates to `False`, which is certainly a bug.

Code:
```python
from sympy import Eq
from sympy.physics.units import Quantity, length, time, meter, second
vel1 = Quantity('vel1', length/time, meter/second)
dist1 = Quantity('dict1', length, meter)
tim1 = Quantity('tim1', time, second)
print Eq(vel1, 2*dist1/tim1)
print Eq(vel1, 0.5*dist1/tim1)
print Eq(vel1, 1/2*dist1/tim1)
```
Output:
```
Eq(vel1, 2*dict1/tim1)
Eq(vel1, 0.5*dict1/tim1)
False
```
