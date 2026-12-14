# 14115: Sum((exp(pi*I/2))**n, (n, 0, oo)).is_convergent()   is not implemented

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14115](https://github.com/sympy/sympy/issues/14115) |
| **State** | open |
| **Labels** | `concrete` |
| **Opened** | 2018-02-08 |
| **Updated** | 2019-02-27 |

## Body

`Sum((exp(pi*I/2))**n, (n, 0, oo)).is_convergent()`
Traceback (most recent call last):

  File "<ipython-input-44-64f14acbff6b>", line 1, in <module>
    Sum((exp(pi*I/2))**n, (n, 0, oo)).is_convergent()

  File ".\sympy\concrete\summations.py", line 447, in is_convergent
    lim_evaluated = lim.doit()

  File ".\sympy\series\limits.py", line 193, in doit
    raise NotImplementedError()

NotImplementedError
