# 7483: Make subs work on imageset.

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7483](https://github.com/sympy/sympy/issues/7483) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2014-05-10 |
| **Updated** | 2019-11-04 |

## Body

The expected output should be something like.

```
In[]: unit_disk = imageset(Lambda((r, theta), (r * cos(theta), r * sin(theta))), Interval(0, 1) * Interval(0, 2*pi))

In[]: unit_disk.subs({r: 1})
{(cos(θ), sin(θ)) |  θ ∊ [0, 2⋅π]}
```

