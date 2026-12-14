# 10702: Expression tan(x)*cot(x) is not constant

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10702](https://github.com/sympy/sympy/issues/10702) |
| **State** | open |
| **Labels** | `calculus`, `functions` |
| **Opened** | 2016-02-28 |
| **Updated** | 2021-10-23 |

## Body

In [11]: a = tan(x)*cot(x)

In [12]: a.is_constant()
Out[12]: True

That's wrong

