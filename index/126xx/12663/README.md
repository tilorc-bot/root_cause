# 12663: Sums don't use Ranges as limits

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12663](https://github.com/sympy/sympy/issues/12663) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2017-05-22 |
| **Updated** | 2019-03-08 |

## Body

`sp.Sum` uses tuples of `(variable, from, to)` as limits:

    k, n = sp.symbols('k n', integer=True)
    s = sp.Sum(k**2, (k, 1, n))

whereas there is a (semantically) [perfectly suitable class `Range`](http://docs.sympy.org/dev/modules/sets.html#range) which could serve the same purpose (at least, if it supported variable limits).
