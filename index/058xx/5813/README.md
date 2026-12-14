# 5813: Use general rules in integral transforms code

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#5813](https://github.com/sympy/sympy/issues/5813) |
| **State** | open |
| **Labels** | `Enhancement`, `imported`, `integrals` |
| **Opened** | 2011-10-01 |
| **Updated** | 2021-12-08 |

## Body

```
for example, laplace_transform(f(t).diff(t), t, x) should give LaplaceTransform(f(t), t, x) - f(0)

This should actually be fairly easy: there is a "TODO" comment in integrals/transforms/transforms.py function IntegralTransform.doit where calls to methods that are overridden in the derived classes can be inserted.
```

Original issue for #5813: http://code.google.com/p/sympy/issues/detail?id=2714
Original author: https://code.google.com/u/104531927090589914088/
Original owner: https://code.google.com/u/104531927090589914088/

