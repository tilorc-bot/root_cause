# 21983: Trace normalization should take into account Hadamard products

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21983](https://github.com/sympy/sympy/issues/21983) |
| **State** | open |
| **Labels** | `matrices.expressions` |
| **Opened** | 2021-08-30 |
| **Updated** | 2021-08-30 |

## Body

Trace normalization should be aware of the property of Hadamard products in order to return a common form in case of traces containing Hadamard products (especially the case of a trace of a Hadamard product expression).
