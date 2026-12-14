# 9509: Solving harmonic(k) <= log(k)+1

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9509](https://github.com/sympy/sympy/issues/9509) |
| **State** | open |
| **Labels** | `solvers` |
| **Opened** | 2015-06-11 |
| **Updated** | 2019-03-21 |

## Body

It shouldn't be too hard to solve

``` python
>>> harmonic(k) <= log(k) + 1
```

and

``` python
>>> harmonic(k) >= log(k)
```

