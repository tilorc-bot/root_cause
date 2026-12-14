# 11641: Order in diff vars are important!

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11641](https://github.com/sympy/sympy/issues/11641) |
| **State** | open |
| **Labels** | `calculus` |
| **Opened** | 2016-09-21 |
| **Updated** | 2019-03-13 |

## Body

Hi, well a unexpected thing:

```
>>> x=S("x")
>>> y=S("y")
>>> f=Function("f")(x, y)
>>> f.diff(x, y)
Derivative(f(x, y), x, y)
>>> f.diff(y, x)
Derivative(f(x, y), x, y)
```

This don't is true, to can be true have conditions to comply, but if you have only the `f` function you don't know if are true.
check this doc: https://en.wikipedia.org/wiki/Symmetry_of_second_derivatives

Thx. Cya.

