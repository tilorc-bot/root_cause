# 11683: Point(1) in Interval(0, 2) == False ? - Fails in 1 dim

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11683](https://github.com/sympy/sympy/issues/11683) |
| **State** | open |
| **Labels** | `geometry` |
| **Opened** | 2016-09-30 |
| **Updated** | 2020-04-06 |

## Body

Hi, here a little weird thing

```
>>> Point(1) in Interval(0, 2)
False
>>> Point(1, 1) in Interval(0, 2)*Interval(0, 2)
True
```

as you can see Point works fine in 2 dims, but in 1 we get that.

Thx. Cya.

