# 31154: TypeError in ImplicitRegion.regular_point() due to list subscripting on singular points fallback

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#31154](https://github.com/sympy/sympy/issues/31154) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2026-11-17 |
| **Updated** | 2026-11-24 |

## Body

### Description

In `sympy.vector.implicitregion.regular_point()`, when none of the trial points on the coordinate axes are regular points, the function falls back to returning a point from `self.singular_points()`. However, line 130 uses square brackets `list[...]` on the built-in `list` type instead of parentheses `list(...)`:

https://github.com/sympy/sympy/blob/master/sympy/vector/implicitregion.py#L129-L130

```python
        if len(self.singular_points()) != 0:
            return list[self.singular_points()][0]
```

In Python 3.9+, subscripting `list` with a set (e.g. `list[{(0, 0)}]`) attempts to construct a generic type alias and raises:

```
TypeError: list[{(0, 0)}] is not a generic class
```

(or in earlier Python versions, `TypeError: 'type' object is not subscriptable`).

### Reproducible Example

```python
from sympy import symbols
from sympy.vector import ImplicitRegion

x, y = symbols('x y')
# For the cusp curve y**2 - x**3, (0, 0) is the only point on the coordinate axes,
# and (0, 0) is a singular point (the gradient is (0, 0)).
r = ImplicitRegion((x, y), y**2 - x**3)
r.regular_point()
```

### Traceback

```
Traceback (most recent call last):
  File "<stdin>", line 1, in <module>
  File "sympy/vector/implicitregion.py", line 130, in regular_point
    return list[self.singular_points()][0]
           ~~~~~~~~~~~~~~~~~~~~~~~~~~~~^^^
TypeError: list[{(0, 0)}] is not a generic class
```

### Expected Behavior

`regular_point()` should successfully convert `self.singular_points()` to a list using `list(self.singular_points())[0]`.

### Suggested Fix

In `sympy/vector/implicitregion.py`:

```diff
-        if len(self.singular_points()) != 0:
-            return list[self.singular_points()][0]
+        if len(self.singular_points()) != 0:
+            return list(self.singular_points())[0]
```

