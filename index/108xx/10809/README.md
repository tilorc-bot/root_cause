# 10809: solveset(exp(I*x)-1,x,S.Reals) -> {0} instead of all multiples of 2*pi

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10809](https://github.com/sympy/sympy/issues/10809) |
| **State** | open |
| **Labels** | `solvers.solveset` |
| **Opened** | 2016-03-12 |
| **Updated** | 2019-03-19 |

## Body

master:

``` python
>>> solveset(exp(I*x)-1,x,S.Reals)
{0}
```

expected:

``` python
>>> solveset(exp(I*x)-1,x,S.Reals)
ImageSet(Lambda(_n, 2*_n*pi), Integers())
```

