# 9498: Proposal:Drop `row_insert()` and `col_insert()` from Immutable Matrices

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#9498](https://github.com/sympy/sympy/issues/9498) |
| **State** | open |
| **Labels** | `Needs Decision`, `matrices` |
| **Opened** | 2015-06-10 |
| **Updated** | 2021-11-19 |

## Body

**Proposal** : Currently `row_del` and `col_del` act in-place for all matrices, so `Immutable Matrices` do not possess such methods. But for `row_insert()` and `col_insert()` **do not** act in-place for Matrices, hence Immutable Matrices also possess such methods. I proposed `row_insert()` and `col_insert()` to act in-place for Matrices in my PR #9477 . Now hence with `row_insert()` and `col_insert()` made to be in-place. I propose Immutable Matrices be dropped from possessing such methods.
**Argument** :
1. Since we have no method of `row_del` and `col_del` for the Immutable Matrices. If Immutable Matrices do not have a row_del method then why is there a special need for `row_insert()` for them. Since we have worked out earlier without `row_del` for Immutable Matrices then why not without `row_insert()` ? 
2. In current code base only one-line uses the `col_insert()` on an Immutable Matrix, which too can be solved, as done my PR.
[line](https://github.com/sympy/sympy/blob/master/sympy/matrices/matrices.py#L3403)

