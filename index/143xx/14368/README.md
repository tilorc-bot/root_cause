# 14368: Shouldn't be dup_count_complex_roots() == count non-real roots?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14368](https://github.com/sympy/sympy/issues/14368) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-03-02 |
| **Updated** | 2019-02-26 |

## Body

An example:
```
In [1]: R, x = ring("x", QQ)

In [2]: f = x**4 + x**3 - x + 1

In [3]: R.dup_count_complex_roots(f)
Out[3]: 4

In [4]: f.is_squarefree
Out[4]: True

In [5]: len(R.dup_isolate_complex_roots_sqf(f))
Out[5]: 4

In [6]: g = (x - 1)*f

In [7]: g.is_squarefree
Out[7]: True

In [8]: R.dup_count_complex_roots(g)
Out[8]: 5

In [9]: len(R.dup_isolate_complex_roots_sqf(g))
Out[9]: 4
```

Apparently, dup_count_complex_roots and dup_isolate_complex_roots_sqf use different convention.  First - count all roots.  Second - return only roots with nonzero imaginary part.
