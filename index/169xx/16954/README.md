# 16954: S.Reals should check is_real for __contains__

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#16954](https://github.com/sympy/sympy/issues/16954) |
| **State** | open |
| **Labels** | `assumptions`, `sets` |
| **Opened** | 2019-06-03 |
| **Updated** | 2019-06-10 |

## Body

```julia
In [15]: a = Symbol('a', real=True)

In [16]: FiniteSet(log(a)) & S.Reals
Out[16]: {log(a)}
```
Here we don't know that `log(a)` is real unless a is positive so this could also be the empty set and probably shouldn't evaluate.

This seems to be the problem:
```julia
In [18]: print(log(a).is_real)
None

In [19]: log(a) in S.Reals
Out[19]: True
```
Now that is_real does not include oo it should correspond exactly to S.Reals.
