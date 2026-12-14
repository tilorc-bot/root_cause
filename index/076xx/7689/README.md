# 7689: sqrt should be auto evaluated for constant complex numbers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7689](https://github.com/sympy/sympy/issues/7689) |
| **State** | open |
| **Labels** | `core` |
| **Opened** | 2014-07-03 |
| **Updated** | 2021-10-08 |

## Body

Expressions like `sqrt(I + 1)` remains is not evaluated rather than being converted to the corresponding complex number. Branches of `sqrt` should not be an issue because the documentation clearly explains that the sqrt function computes the principal square root. Also it is not the case that a single value is not associated with `sqrt(1 + I)` since the conjugate of the expression is automatically evaluated to a single complex number.

```
In [93]: sqrt(1 + I)
Out[93]: sqrt(1 + I)

In [94]: sqrt(1 + I).conjugate()
Out[94]: 2**(1/4)*sqrt(sqrt(2)/4 + 1/2) - 2**(1/4)*I*sqrt(-sqrt(2)/4 + 1/2)

In [95]: sqrt(1 + I).conjugate().conjugate()
Out[95]: 2**(1/4)*sqrt(sqrt(2)/4 + 1/2) + 2**(1/4)*I*sqrt(-sqrt(2)/4 + 1/2)
```

