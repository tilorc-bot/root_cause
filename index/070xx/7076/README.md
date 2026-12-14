# 7076: Plotting warning

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7076](https://github.com/sympy/sympy/issues/7076) |
| **State** | open |
| **Labels** | `Bug`, `imported`, `plotting` |
| **Opened** | 2013-08-15 |
| **Updated** | 2021-11-19 |

## Body

```
See https://travis-ci.org/sympy/sympy/jobs/10212578 around the plotting test

sympy/plotting/tests/test_plot.py[2] /home/travis/virtualenv/python3.3/lib/python3.3/site-packages/sympy/plotting/experimental_lambdify.py:164: UserWarning: The evaluation of the expression is problematic. We are trying a failback method that may still work. Please report this as a bug.
  warnings.warn('The evaluation of the expression is'
..                                     [OK]
sympy/plotting/tests/test_plot_implicit.py[1] /home/travis/virtualenv/python3.3/lib/python3.3/site-packages/sympy/plotting/plot_implicit.py:80: UserWarning: Adaptive meshing could not be applied to the expression. Using uniform meshing.
  warnings.warn("Adaptive meshing could not be applied to the"
.                             [OK]
```

Original issue for #7076: http://code.google.com/p/sympy/issues/detail?id=3977
Original author: https://code.google.com/u/asmeurer@gmail.com/

