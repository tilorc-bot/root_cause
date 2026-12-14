# 19385: Can't integrate exp(-sqrt(x ** 2 + y ** 2)) over the plane

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19385](https://github.com/sympy/sympy/issues/19385) |
| **State** | open |
| **Labels** | `integrals.definite` |
| **Opened** | 2020-05-20 |
| **Updated** | 2020-05-20 |

## Body

Sympy cannot integrate the function
```python
import sympy
from sympy import oo, pi

x, y = sympy.symbols("x, y")
print(sympy.integrate(
    sympy.exp(-sympy.sqrt(x ** 2 + y ** 2)),
    (x, -oo, +oo),
    (y, -oo, +oo)
))
```
What does work:
 * The function in 1D
    ```python
    print(sympy.integrate(
        sympy.exp(-sympy.sqrt(x ** 2)),
        (x, -oo, +oo),
    ))
    ```
    ```
    2
    ```
 * the squared exponent
    ```python
    print(sympy.integrate(
        sympy.exp(-(x ** 2 + y ** 2)),
        (x, -oo, +oo),
        (y, -oo, +oo),
    ))
    ```
    ```
    pi
    ```

* Polar coordinates
    ```python
    r, phi = sympy.symbols("r, phi")
    print(sympy.integrate(
        r * sympy.exp(-r),
        (r, 0, +oo),
        (phi, 0, 2*pi)
    ))
    ```
    ```
    2 * pi
    ```
