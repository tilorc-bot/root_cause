# 9153: The distance from a prime to a nonprime should be known to be positive

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9153](https://github.com/sympy/sympy/issues/9153) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2015-03-16 |
| **Updated** | 2021-09-28 |

## Body

Sometimes `Abs` is smart enough:

``` python
>>> p = Symbol('p', prime=True)
>>> abs(p-1.5) > 0
True
>>> abs(p-2.5) > 0
True
```

and sometimes it is not:

``` python
>>> abs(p-6) > 0
Abs(p - 6) > 0
```

In general, it would be nice if the following assertions will hold:

``` python
>>> x = Symbol('x', real=True, integer=False)
>>> assert abs(p - x) > 0
>>> k = Symbol('k', integer=True, prime=False)
>>> assert abs(p - k) > 0
```

