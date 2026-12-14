# 12443: Trigonometric functions with units: degrees and radians

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12443](https://github.com/sympy/sympy/issues/12443) |
| **State** | open |
| **Labels** | `physics.units` |
| **Opened** | 2017-03-28 |
| **Updated** | 2023-10-24 |

## Body


```python
In [2]: from sympy.physics.units import *

In [3]: sin(30*degree)
Out[3]: sin(30*degree)

In [4]: sin(pi*radian)
Out[4]: sin(pi*radian)

In [6]: sin(30*degree.scale_factor)
Out[6]: 1/2

In [7]: sin(pi/6)
Out[7]: 1/2
```

Should trigonometric functions accept expression with units?
