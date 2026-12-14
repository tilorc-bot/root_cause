# 11212: IndexedBase: wrap more than a Symbol as base

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#11212](https://github.com/sympy/sympy/issues/11212) |
| **State** | open |
| **Labels** | `tensor` |
| **Opened** | 2016-06-08 |
| **Updated** | 2019-03-16 |

## Body

Currently, `IndexedBase` wraps a symbol to use as the _base_ symbol.

What about generalizing? For example, wrapping a function:

``` python
>>> af = Function("A")(x)
>>> A = IndexedBase(af)
>>> A[i]
A(x)[i]
```

As another example, random symbols could be wrapped to allow for a naive representation of stochastic processes.

