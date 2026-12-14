# 12759: pretty printing of nabla operator in vector module

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#12759](https://github.com/sympy/sympy/issues/12759) |
| **State** | open |
| **Labels** | `printing.pretty`, `vector` |
| **Opened** | 2017-06-17 |
| **Updated** | 2019-03-07 |

## Body

Currently, `delop` operator (in mathematics 'nabla') is created inside constructor of `CoordSysCartesian` and his pretty representation is `name.delop`, where `name` is name of `CoordSysCartesian`. 

After removing dependency between `CoordSysCartesian` (#12749), we can create pretty representation of this operator as in mathematics, using `\nabla`
