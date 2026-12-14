# 22343: Sympy cannot find the result of `Integral(sec(x)**2/(-3*tan(x) + sec(x)**2 + 1), x)` without help

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#22343](https://github.com/sympy/sympy/issues/22343) |
| **State** | open |
| **Labels** | `integrals` |
| **Opened** | 2021-10-21 |
| **Updated** | 2021-10-21 |

## Body

Hi,

I've read original SAINT (symbolic automatic integrator) paper by James R. Slage from 1963 and he mentioned the following integral, which, to my surprise isn't straightforwardly integrated by SymPy:

```
In [1]: from sympy.abc import x, u

In [2]: from sympy import Integral, sec, tan

In [3]: i = Integral(sec(x)**2/(-3*tan(x) + sec(x)**2 + 1), x)

In [4]: i.doit()
Out[4]: Integral(sec(x)**2/(-3*tan(x) + sec(x)**2 + 1), x)
```


after either simple substitution 

```
In [5]: i.transform(tan(x), u).doit()
Out[5]: log(u - 2) - log(u - 1)
```

or (not so simple) trigonometric simplification
```
In [6]: i.trigsimp().doit()
Out[6]: log(tan(x) - 2) - log(tan(x) - 1)
```

Substitution is both faster and returns easier integrand that is even possible to 

```
In [7]: %timeit i.trigsimp().doit()
225 ms ± 2.96 ms per loop (mean ± std. dev. of 7 runs, 1 loop each)

In [8]: %timeit i.simplify().doit()
213 ms ± 2.57 ms per loop (mean ± std. dev. of 7 runs, 1 loop each)

In [9]: %timeit i.transform(tan(x), u).doit()
67.8 ms ± 1 ms per loop (mean ± std. dev. of 7 runs, 10 loops each)

In [10]: i.transform(tan(x), u)
Out[10]: Integral(1/(u**2 - 3*u + 2), u)

In [11]: i.transform(tan(x), u).doit(manual=True)
Out[11]: log(2*u - 4) - log(2*u - 2)
```

I think it probably misses some simple heuristic since after substitution it works immediately and returns easier formula.
