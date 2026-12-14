# 23375: Units get lost when using convert_to()

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23375](https://github.com/sympy/sympy/issues/23375) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2022-04-16 |
| **Updated** | 2022-05-27 |

## Body

In some circumstances, `convert_to()` seems to result in a loss of units.

Example code:
```python
import sympy
from sympy import *
from sympy.physics.units import *

expr1 = Mul(Float('2.9357798165137616e-13', precision=53), Pow(centimeter, Integer(-2)), Pow(meter, Integer(-2)), kilogram, Add(Mul(Float('415734822253.0', precision=53), Pow(centimeter, Integer(2))), Mul(Float('29293750.0', precision=53), Pow(meter, Integer(2)))))
print(expr1.simplify())
print(convert_to(expr1, kg/m**2).simplify())
```

Output:
```
2.08050590019229e-5*kilogram/centimeter**2
0.208050590019229*kilogram
```

Note however, this only occurs when `simplify()` is called on the result of `convert_to()`:
```python
print(convert_to(expr1.simplify(), kg/m**2))
```

Output:
```
0.208050590019229*kilogram/meter**2
```

Observed on conda python 3.9 with the following package:
```
> conda list sympy
# Name                    Version                   Build  Channel
sympy                     1.10.1           py39haa95532_0
```

