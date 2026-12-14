# 13203: solving equations involving Piecewise

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13203](https://github.com/sympy/sympy/issues/13203) |
| **State** | open |
| **Labels** | `solvers.solve`, `solvers.solveset` |
| **Opened** | 2017-08-26 |
| **Updated** | 2021-08-21 |

## Body

In addition to #12414, here are a couple of other issues regarding the solving of Piecewise equations:

1. It seems to me that both solutions for the following should be the same as the 2nd solution. This comes from issue #6060
```
x = Symbol('x')
absxm3 = Piecewise(
    (x - 3, S(0) <= x - 3),
    (3 - x, S(0) > x - 3)
)

y = Symbol('y')
assert solve(absxm3 - y, x) == [
        Piecewise((-y + 3, -y < 0), (S.NaN, True)),
        Piecewise((y + 3, 0 <= y), (S.NaN, True))
    ]

y = Symbol('y', positive=True)
assert solve(absxm3 - y, x) == [-y + 3, y + 3]
```
2.
```
>>> solve(Piecewise((x - 3, y > 0), (x**2 - 4, True)), x)
[-2, 2, Piecewise((3, y > 0), (nan, True))]
>>> solveset(Piecewise((x - 3, y > 0), (x**2 - 4, True)), x)
{-2, 3}
```
I think the solution to the 2nd equation should be `[Piecewise((3, y>0), (2, True)),Piecewise((3, y>0), (-2, True))]` in the case of `solve`. The principle is that when the conditions contain symbols that are not being solved for, there may be redundant solutions returned. For example, substituting `y=1` gives `[3, 3]` while substituting `y=0` gives `[2, -2]`. The length of the returned list will match the length of the longest solution obtained from any piece in the Piecewise function. 

When using `solveset` the solution can be `Piecewise(({3}, y > 0), ({-2, 2}, True))` because FiniteSet is a Basic object (whereas a list, as returned by `solve`, is not).
