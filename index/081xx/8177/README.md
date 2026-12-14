# 8177: __add__ operator for FiniteSet should not do union

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8177](https://github.com/sympy/sympy/issues/8177) |
| **State** | open |
| **Labels** | `Needs Decision`, `sets` |
| **Opened** | 2014-10-02 |
| **Updated** | 2019-03-24 |

## Body

Currently, `FiniteSet.__add__` is a proxy for union. This should not be so (in my opinion), for at least the following reasons:
1. There's already `FiniteSet.__or__` for that
2. It is not consitent with Python's conventions for sets (see for example [this discussion](http://stackoverflow.com/questions/7692324/why-is-not-understood-by-python-sets))
3. There are other interpretations for sets addition, such as `A+B={a+b|a in A, b in B}` (see for example [this discussion](http://math.stackexchange.com/questions/659128/set-addition-vs-set-union) and the wikipedia page about the [Minkowski sum](http://en.wikipedia.org/wiki/Minkowski_addition))

