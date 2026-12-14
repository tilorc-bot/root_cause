# 8927: different running times of f(y) versus f.subs(x,y)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8927](https://github.com/sympy/sympy/issues/8927) |
| **State** | open |
| **Labels** | `Performance`, `polys` |
| **Opened** | 2015-02-01 |
| **Updated** | 2019-03-22 |

## Body

``` python
In [1]: f = Poly(2.1*x**2+4.3*x+7.5)

In [2]: %timeit [f(1.6+y*3.8) for y in range(1000)]
1 loops, best of 3: 314 ms per loop

In [3]: %timeit [f.subs(x,1.6+y*3.8) for y in range(1000)]
1 loops, best of 3: 88.4 ms per loop
```

If we are doing this test with integer coefficients, f(y) is faster than f.subs(x,y).

``` python
In [1]: f = Poly(2*x**2+4*x+7)

In [2]: %timeit [f(1+y*3) for y in range(10000)]
1 loops, best of 3: 261 ms per loop

In [3]: %timeit [f.subs(x,1+y*3) for y in range(10000)]
1 loops, best of 3: 3.54 s per loop
```

