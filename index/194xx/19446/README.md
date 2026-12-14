# 19446: Vector type not preserved during manipulation

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19446](https://github.com/sympy/sympy/issues/19446) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2020-05-27 |
| **Updated** | 2020-05-27 |

## Body

As reported [here](https://stackoverflow.com/questions/62043082/sympy-cannot-evaluate-dot-product-of-metamorphosed-vectors/62047802#62047802)
```python
from sympy import *
from sympy.vector import *
N = CoordSys3D('N')
x = symbols('x')
v = x * N.i + x**2 * N.j
vf=factor(v)
vf1=vf.as_independent(Vector)[1]
dot(vf1, vf1)
```
gives
```
1 + 2*Dot(N.i, N.j*x) + Dot(N.j*x, N.j*x)  # should be 1 + x**2
```

The factor step turns VectorAdd into a Mul with args `x` and and `Add`: the `N.i + N.j*x` is not a VectorAdd, now, just an Add. And the args of the Add are a BaseVector and a Mul (not a VectorMul) so the `dot` function fails to simplify the result.
