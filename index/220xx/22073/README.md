# 22073: Interval with oo

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22073](https://github.com/sympy/sympy/issues/22073) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2021-09-11 |
| **Updated** | 2021-09-30 |

## Body

Hi:
when use Interval with oo, can not get Lopen or Ropen interval.
```
Interval.Lopen(-oo, 5)
Out[1]: Interval(-oo, 5)
Interval.Ropen(5, +oo)
Out[2]: Interval(5, oo)
```
how to solve this？
Thanks
