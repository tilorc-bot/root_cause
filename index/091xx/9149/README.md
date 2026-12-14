# 9149: exp(n) is not known to be at least e for positive integer n

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9149](https://github.com/sympy/sympy/issues/9149) |
| **State** | open |
| **Labels** | `assumptions` |
| **Opened** | 2015-03-16 |
| **Updated** | 2019-03-22 |

## Body

In fact, `exp(n)` is not even known to be at least 1. See this:

``` python
>>> n = Symbol('n', integer=True, positive=True)
>>> exp(n) >= 1
exp(n) >= 1
```

The following two assertions should hold:

``` python
>>> n = Symbol('n', integer=True, positive=True)
>>> x = Symbol('x', nonnegative=True)
>>> assert exp(n) >= E
>>> assert exp(x) >= 1
```

And, as a bonus, we may try to achieve the following assertion as well:

``` python
>>> p = Symbol('p', prime=True)
>>> assert exp(p) >= E**2
```

