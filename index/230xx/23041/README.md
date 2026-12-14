# 23041: nsimplify may trigger an AssertionError

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23041](https://github.com/sympy/sympy/issues/23041) |
| **State** | open |
| **Labels** | `simplify` |
| **Opened** | 2022-02-08 |
| **Updated** | 2022-02-17 |

## Body

In general I think we should avoid triggering AssertionErrors, even though this one happens in mpmath:
```python
>>> sympy.nsimplify(1-1e-10, tolerance=1e-50)
---------------------------------------------------------------------------
AssertionError                            Traceback (most recent call last)
...
/usr/local/lib/python3.8/dist-packages/mpmath/identification.py in pslq(ctx, x, tol, maxcoeff, maxsteps, verbose)
    156 
    157     tol = ctx.to_fixed(tol, prec)
--> 158     assert tol
    159 
    160     # Convert to fixed-point numbers. The dummy None is added so we can

AssertionError: 
```
