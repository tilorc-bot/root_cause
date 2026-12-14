# 17738: Plot of discontinuous Piecewise should not connect edges

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#17738](https://github.com/sympy/sympy/issues/17738) |
| **State** | open |
| **Labels** | `functions.elementary.piecewise`, `plotting` |
| **Opened** | 2019-10-16 |
| **Updated** | 2024-09-12 |

## Body

I am using sympy-1.4.

With
```python
import sympy as sp
from sympy.plotting import plot

x = sp.Symbol('x')
f = sp.Piecewise(
    (-x ** 2 / 2 + 1, x <= 0),
    (x ** 2 / 2, True)
)

plt = plot(f, (x,-2,2))
```
, I get 
![image](https://user-images.githubusercontent.com/21648/66921343-41359e80-f025-11e9-9ed5-2d869e692403.png)

I suggest that the condition `x <= 0` should have the effect that the two piecewise branches do not become connected with a line. Instead, the left branch should get a filled dot at the jump, and the right branch should get an empty dot there, as e.g. seen [here](https://en.wikipedia.org/wiki/Piecewise_function#/media/File:Upper_semi.svg).

