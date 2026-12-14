# 14444: collections.Counter must be used for storing prime factors 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14444](https://github.com/sympy/sympy/issues/14444) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2018-03-09 |
| **Updated** | 2019-02-26 |

## Body

Also, it does make sense as output format for ``roots()``.

``factor()`` and ``factor_list()`` have very different API, but ``factor_list()[1]`` also essentially like a Counter, except for hardwired ordering...

(Counter was added in CPython 3.1)

