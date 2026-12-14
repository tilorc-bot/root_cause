# 24416: 'strides' property from IndexedBase is lost after cse

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#24416](https://github.com/sympy/sympy/issues/24416) |
| **State** | open |
| **Labels** | `printing`, `tensor` |
| **Opened** | 2022-12-22 |
| **Updated** | 2022-12-29 |

## Body

Hi,
I am trying to use the ability of `ccode` from `sympy.printing.c` to interprete the `strides` property from `IndexedBase`, but while applying the `sympy.cse` method, it occurs that the property is lost:
```python
import sympy
from sympy import symbols
from sympy import Idx, IndexedBase, Indexed
from sympy.printing.c import ccode

# Define an IndexedBase with shape and strides witgh Fortran order
i, m, n = symbols('i m n', integer=True)
surface = IndexedBase('surface', shape=(m, n), strides='F', real=True, positive=True)
strides0 = surface.strides
code0    = ccode(surface[i,2])
print(f"surface.strides [before] = {strides0}")
print(f"surface [before] = {code0}")

# Apply cse
rvar, rexpr = sympy.cse(surface)
surface = rexpr[0]

print(f"surface.strides [after] = {surface.strides}")
print(f"surface [after] = {ccode(surface[i,2])}")
assert(strides0 == surface.strides)
assert(code0 == ccode(surface[i,2]))
```
which results :
```
$> python3 work_unit/test.py
surface.strides [before] = F
surface [before] = surface[i + 2*m]
surface.strides [after] = None
surface [after] = surface[i*n + 2]
Traceback (most recent call last):
  File "work_unit/test.py", line 20, in <module>
    assert(strides0 == surface.strides)
AssertionError
```
Thanks for your help !!!
Bertrand M.

