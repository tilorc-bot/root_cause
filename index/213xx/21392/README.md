# 21392: get_points() generates error when used with Heaviside() function

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21392](https://github.com/sympy/sympy/issues/21392) |
| **State** | open |
| **Labels** | `plotting` |
| **Opened** | 2021-04-27 |
| **Updated** | 2022-06-28 |

## Body

The following code used to work with older versions of sympy (e.g. 1.3) but generates an error with 1.7.1

```
import sympy as sym

t = sym.symbols('t')
p = sym.plot(sym.Heaviside(t), (t, -5, 5), show=False)
points = p[0].get_points()
```

results in

`AttributeError: 'ImmutableDenseNDimArray' object has no attribute 'as_coefficient'`
