# 17978: Vector definition through sympify method

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17978](https://github.com/sympy/sympy/issues/17978) |
| **State** | open |
| **Labels** | `vector` |
| **Opened** | 2019-11-29 |
| **Updated** | 2021-05-11 |

## Body

Seems that Vector object defined through sympify method contains issue. The sympify function performed well, but output of the result Vector object shows an AttributeError, as well any attempt to conduct math operation with this Vector object leads to endless loop(memory overload) or error.

```
from sympy.vector import *
from sympy import *
expr = sympify('Vector(R.i*3, R.j*4, R.k*5)', locals=dict(R=CoordSys3D('R'), Vector=Vector))
expr
```

```
...
/srv/conda/lib/python3.6/site-packages/sympy/vector/vector.py in components(self)
     39         # The '_components' attribute is defined according to the
     40         # subclass of Vector the instance belongs to.
---> 41         return self._components
     42 
     43     def magnitude(self):

AttributeError: 'Vector' object has no attribute '_components'
```
