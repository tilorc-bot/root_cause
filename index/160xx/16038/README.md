# 16038: solve_poly_system works with integers but not floats

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16038](https://github.com/sympy/sympy/issues/16038) |
| **State** | open |
| **Labels** | `floats`, `polys`, `solvers` |
| **Opened** | 2019-02-21 |
| **Updated** | 2024-06-15 |

## Body

My issue looks like it relates to #6785 but that was closed about 5 years. It also might be have something to do with to #11179, #12594, and #12345.

Here is a simple example:

```
import sympy as sp

c1, c2, c3 = sp.symbols('c1, c2, c3')

sys1 = [(2*c1 - 8*c2)**2 + (5*c1 - 10*c2)**2 + (10*c1 - 7*c2)**2 - 437,
	   (7*c2 - 10*c3)**2 + (8*c2 - c3)**2 + (10*c2 - 9*c3)**2 - 474,
	   (-10*c1 + 10*c3)**2 + (-5*c1 + 9*c3)**2 + (-2*c1 + c3)**2 - 885]

sys2 = [(2.0*c1 - 8*c2)**2 + (5*c1 - 10*c2)**2 + (10*c1 - 7*c2)**2 - 437,
	   (7*c2 - 10*c3)**2 + (8*c2 - c3)**2 + (10*c2 - 9*c3)**2 - 474,
	   (-10*c1 + 10*c3)**2 + (-5*c1 + 9*c3)**2 + (-2*c1 + c3)**2 - 885]

sols1 = sp.solve_poly_system(sys1, (c1, c2, c3)) # [(-1, -2, -3), (1, 2, 3)]
sols2 = sp.solve_poly_system(sys2, (c1, c2, c3)) # None
```

The only difference from the first to the second is the inclusion of a floating point number (2.0). As shown in the comments, sols1 contains two of the four real solutions (though no complex ones), and sols2 is empty. Unless I'm using it wrong, it seems solve_poly_system doesn't work with floats in this case.
