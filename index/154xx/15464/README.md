# 15464: Matrix and Array should be indexed like NumPy

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15464](https://github.com/sympy/sympy/issues/15464) |
| **State** | open |
| **Labels** | `Backwards Incompatibility`, `matrices`, `tensor` |
| **Opened** | 2018-11-08 |
| **Updated** | 2019-03-10 |

## Body

In NumPy if you give only one index to a matrix, you get the row corresponding to that index. This is compatible with the list of list representations.

Matrices and arrays in SymPy only return one element, corresponding to the element of the flattened array.

Shall we change this and turn the behaviour into the one of NumPy?
