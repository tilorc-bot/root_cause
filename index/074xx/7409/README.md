# 7409: simplify re(expr)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#7409](https://github.com/sympy/sympy/issues/7409) |
| **State** | open |
| **Labels** | `assumptions`, `core`, `simplify` |
| **Opened** | 2014-04-15 |
| **Updated** | 2019-04-07 |

## Body

``` py
In [41]: e = diff((x + I*y)**N, x); print e, "\t", count_ops(e)
N*(x + I*y)**N/(x + I*y)        7

In [42]: t = simplify(e); print e, "\t", count_ops(t)
N*(x + I*y)**(N - 1)    5

In [43]: t = re(simplify(e)); print e, "\t", count_ops(t) 
N*re((x + I*y)**N/(x + I*y))    8  ### Why does re() change the printed exponent r**(N-1) -> r**N/r ??

In [44]: t = simplify(re(simplify(e))); print e, "\t", count_ops(t)
N*re((x + I*y)**N/(x + I*y))    8
```

