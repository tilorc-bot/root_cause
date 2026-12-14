# 12664: FiniteSet(foo).contains(x) -> Or(*[Eq(x,i) for i in foo])

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12664](https://github.com/sympy/sympy/issues/12664) |
| **State** | open |
| **Labels** | `sets` |
| **Opened** | 2017-05-23 |
| **Updated** | 2019-03-08 |

## Body

Currently, the `FiniteSet(foo).countains(x)` remains unevaluated, returning a Contains instance. Like `Interval(a,b).contains(x)` which produces `And(x>=a, x<=b)` a FiniteSet could produce an `Or` with `Eq` instances in it:

```
>> FiniteSet(1, 2).contains(x)
Or(Eq(x, 1), Eq(x, 2))
```
