# 20779: diff of physical dimensions not working

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20779](https://github.com/sympy/sympy/issues/20779) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2021-01-11 |
| **Updated** | 2021-01-30 |

## Body

I wanted to try a very simple example of Newtons 2nd law, but am unable to differentiate the dimensions.

## Steps to reproduce

Dependencies
```python
import sys
!{sys.executable} -m pip install --upgrade pip
!{sys.executable} -m pip install numpy astropy sympy
```

Imports
```python
import numpy as np
from sympy import symbols, diff
from sympy.physics.units.systems import si
from sympy.physics.units.systems.si import dimsys_SI
from sympy.physics.units import force, mass, acceleration, momentum, time
```

## Current Behavior

This works
```python
F = mass * acceleration
assert dimsys_SI.get_dimensional_dependencies(F) == dimsys_SI.get_dimensional_dependencies(force)
```

This fails
```python
F = diff(momentum, time)
assert dimsys_SI.get_dimensional_dependencies(F) == dimsys_SI.get_dimensional_dependencies(force)
```

```txt
---------------------------------------------------------------------------
ValueError                                Traceback (most recent call last)
<ipython-input-67-e1ede7df8902> in <module>
----> 1 F = diff(momentum, time)
      2 assert dimsys_SI.get_dimensional_dependencies(F) == dimsys_SI.get_dimensional_dependencies(force)

~\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.9_qbz5n2kfra8p0\LocalCache\local-packages\Python39\site-packages\sympy\core\function.py in diff(f, *symbols, **kwargs)
   2490     """
   2491     if hasattr(f, 'diff'):
-> 2492         return f.diff(*symbols, **kwargs)
   2493     kwargs.setdefault('evaluate', True)
   2494     return _derivative_dispatch(f, *symbols, **kwargs)

~\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.9_qbz5n2kfra8p0\LocalCache\local-packages\Python39\site-packages\sympy\core\expr.py in diff(self, *symbols, **assumptions)
   3472     def diff(self, *symbols, **assumptions):
   3473         assumptions.setdefault("evaluate", True)
-> 3474         return _derivative_dispatch(self, *symbols, **assumptions)
   3475 
   3476     ###########################################################################

~\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.9_qbz5n2kfra8p0\LocalCache\local-packages\Python39\site-packages\sympy\core\function.py in _derivative_dispatch(expr, *variables, **kwargs)
   1940         from sympy.tensor.array.array_derivatives import ArrayDerivative
   1941         return ArrayDerivative(expr, *variables, **kwargs)
-> 1942     return Derivative(expr, *variables, **kwargs)
   1943 
   1944 

~\AppData\Local\Packages\PythonSoftwareFoundation.Python.3.9_qbz5n2kfra8p0\LocalCache\local-packages\Python39\site-packages\sympy\core\function.py in __new__(cls, expr, *variables, **kwargs)
   1366             if not v._diff_wrt:
   1367                 __ = ''  # filler to make error message neater
-> 1368                 raise ValueError(filldedent('''
   1369                     Can't calculate derivative wrt %s.%s''' % (v,
   1370                     __)))

ValueError: 
Can't calculate derivative wrt Dimension(time, T).
```

## Expected Behavior

```python
assert dimsys_SI.get_dimensional_dependencies(mass * acceleration) == dimsys_SI.get_dimensional_dependencies(diff(momentum, time))
```

## Environment

```
numpy 1.19.5
Python 3.9
Windows 10.0.19042.0 (x64)
```
