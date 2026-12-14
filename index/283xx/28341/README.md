# 28341: Add tangent method for Parabola in geometry module.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#28341](https://github.com/sympy/sympy/issues/28341) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2025-08-23 |
| **Updated** | 2025-08-27 |

## Body

### **Description**

Currently, `Parabola` in `sympy.geometry` does not provide a built-in method to compute the tangent line at a given point on the parabola.
 
It would be useful to add a method `tangent(self, p)` that:

 - Checks if the point `p` lies on the parabola.

 - If not, raises a `ValueError`.

 - If yes, it computes the slope of the tangent at that point using implicit differentiation and returns the `tangent Line`.

### **Example**

```python
from sympy import Parabola, Point 
p = Parabola(Point(0, 0), Point(0, 4)) # parabola with vertex (0,0) and focus (0,4) 
t = p.tangent(Point(2, 8)) 
print(t) # Expected: Line passing through (2, 8) with correct slope of tangent 
```

### **Motivation**
  - Improves usability of the geometry module.
  - Matches existing functions for other shapes (e.g., `circle.tangent_line`,` ellipse.tangent_line`)
  

