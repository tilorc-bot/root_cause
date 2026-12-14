# 8406: Support numba in ufuncify

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#8406](https://github.com/sympy/sympy/issues/8406) |
| **State** | open |
| **Labels** | `utilities.codegen` |
| **Opened** | 2014-11-07 |
| **Updated** | 2016-04-24 |

## Body

Numba's @vectorize is pretty similar to ufuncify. It would be nice to have it as a backend. The benefit is that you don't really have to worry about the compiler dependency (assuming you install it with Anaconda or Miniconda anyway). 

