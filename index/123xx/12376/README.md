# 12376: Ellipse.normal_lines gives wrong result

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12376](https://github.com/sympy/sympy/issues/12376) |
| **State** | open |
| **Labels** | `Wrong Result`, `geometry` |
| **Opened** | 2017-03-21 |
| **Updated** | 2017-03-22 |

## Body

{I am just adding this to make sure this doesn't get lost.}

The solution in the doctest for `Ellipse.normal_lines` should read:

```
        >>> e.normal_lines((3, 3), prec=2)
        [Line2D(Point2D(-0.81, -2.7), Point2D(0.19, -1.2)),
        Line2D(Point2D(1.5, 2.0), Point2D(2.5, 2.7))]
```

I started to address this in #12350 but that's overkill for this issue in itself.
