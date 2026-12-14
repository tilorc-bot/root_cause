# 22139: Integration of piecewise functions may or may not succeed depending on how conditions are written

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22139](https://github.com/sympy/sympy/issues/22139) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2021-09-23 |
| **Updated** | 2021-09-24 |

## Body

Here is a case where integrating a piecewise function may or may not succeed depending on the piecewise condition.  Note that in the second case (with `x <= z`), the integration succeeds, but in the first case (with `x/z <= 1`), the integration fails, even though both integrands are equivalent.

```
pw=Piecewise((1, (x >= 0) & (x/z <= 1)), (0, True))/z
pprint(integrate(pw,(z,0,3)))
pw=Piecewise((1, (x >= 0) & (x <= z)), (0, True))/z
pprint(integrate(pw,(z,0,3)))
```
