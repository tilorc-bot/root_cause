# 11613: Interval arithmetic wrong?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11613](https://github.com/sympy/sympy/issues/11613) |
| **State** | open |
| **Labels** | `Documentation`, `sets` |
| **Opened** | 2016-09-14 |
| **Updated** | 2021-05-27 |

## Body

It looks like the current SymPy master branch interprets the `+` operator as an interval union, which looks as an abuse of notation, since we already have the `|` operator, and `+` has another meaning in mathematics.

``` python
In [3]: Interval(2, 3) + Interval(1, 2)
Out[3]: [1, 3]
```

For some reason, some inequalities are wrong:

``` python
In [5]: 2 < Interval(2, 3)
Out[5]: True

In [6]: 3 < Interval(2, 3)
Out[6]: True

In [7]: 4 < Interval(2, 3)
Out[7]: True

```

My expectations:
1. `[3, 5]` (the some of objects belonging to those intervals will fall inside this new interval).
2. Unevaluated expression (`2 < 2` is `False` but for other values in the interval, it's `True`, so in total it`s undefined).
3. `False` (no numbers in the interval are strictly greater than 3)
4. `False` (same reasoning as point 6)

https://en.wikipedia.org/wiki/Interval_arithmetic

``` python
In [22]: Interval(3, 5) - Interval(2, 4)
Out[22]: (4, 5]
```

This other one seems to emulate the set difference operator (same as Python's builtin set).

