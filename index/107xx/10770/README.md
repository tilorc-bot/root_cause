# 10770: Adding a row or a column to an empty matrix

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10770](https://github.com/sympy/sympy/issues/10770) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2016-03-09 |
| **Updated** | 2019-03-19 |

## Body

There are methods `row_insert()`, `col_insert()`, `row_join()`, `col_join()`, `row_del()` and `col_del()` for modifying the matrices. Using the delete operations on a matrix, a matrix can be transformed to an empty matrix. But later how to bring that back to a matrix of real shape? Real shape in my sense is to have both number of rows and columns greater than zero. With the existing insert and join methods we are not able to do that to my knowledge.

