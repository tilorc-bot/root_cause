# 23326: Numerical evaluation of NonElementaryIntegral

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23326](https://github.com/sympy/sympy/issues/23326) |
| **State** | open |
| **Labels** | `core.evalf`, `integrals` |
| **Opened** | 2022-04-06 |
| **Updated** | 2022-04-09 |

## Body

# Issue

Version: `sympy 1.9`

If a definite integral cannot be evaluated, it goes to NonElementaryIntegral, which is blissfully unaffected by `N()` or `.evalf()`, even if numerical value exists. `.is_number` parameter returns correctly.

## Minimal example

```python
from sympy import *
from sympy.integrals.risch import NonElementaryIntegral

x = symbols("x")
i1 = Integral(x, (x, 0, 1))
i2 = NonElementaryIntegral(x, (x, 0, 1))

i1.doit() # rational 1/2
i1.evalf() # 0.5
i2.evalf() # returns itself
```

## Real-life example

```python
from sympy import *

x = symbols("x")
i = Integral(x**2/(exp(x)-1), (x, 0, oo)) # Has analytic expression, gamma(3)*zeta(3)
i.doit() # evaluates to NonElementaryIntegral, what a bummer
i.evalf() # 2.404...
i.doit().evalf() # returns self...
```

## More weird behavior

Tho evalf() doesn't work, NonElementaryIntegral is exported to scipy correctly:
```python
from sympy import *

x, y = symbols("x y")
i = integrate(x**2/(exp(x)-1), (x, 0, oo))
python_function = lambdify(y, i)
python_function(1) # 2.404...
```
with function body:
```python

def _lambdifygenerated(y):
    return quad(lambda x: x**2/(exp(x) - 1), 0, PINF)[0]

```
