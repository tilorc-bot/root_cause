# 8107: Variance computation of long sums of finite random variables is slow

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8107](https://github.com/sympy/sympy/issues/8107) |
| **State** | open |
| **Labels** | `Performance`, `stats` |
| **Opened** | 2014-09-26 |
| **Updated** | 2019-03-24 |

## Body

Suppose I wish to calculate the variance of a sum of `n` independent dice rolls, each with `k` faces. When `n` or `k` are large (not **very** large), this is very time consuming in sympy.

My attempt is as follows:

``` python
## There must be a better way to achieve this...
In [24]: s = reduce(op.add, [sympy.stats.Die("d{i}".format(i=i), 10) for i in xrange(10)])

In [25]: timeit sympy.stats.variance(s)                                                                                                         
1 loops, best of 3: 4.41 s per loop
```

This is very high comparing to goal-specific implementations. In an implementation I've tried (without using sympy), the benchmarks were around 30ms. Of course, this gets high quite quickly, so sympy makes the attempt to calculating the variance of the sum of 50 dice, each with 50 faces, practically impossible (while it **is** possible in other implementations` my implementation does it in ~60sec.).

