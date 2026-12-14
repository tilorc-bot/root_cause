# 23452: Complex expressions with mixed units with the same dimensionality don't auto evaluate/cancel out.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#23452](https://github.com/sympy/sympy/issues/23452) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2022-05-01 |
| **Updated** | 2022-05-07 |

## Body

When working with units, its fairly common to get a resulting expression that looks like this.

```
13140019104.1279*(-7209794853.0*ampere*ohm + 9125000000.0*volt)/(ampere*meter**3*ohm)
```

But it is equivalent to

```
2.51658322199041e+19/meter**3
```

Basically, sympy can't cancel out equivalent units.

This seems to be a deficiency of `quantity_simplify()`.
