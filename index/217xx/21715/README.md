# 21715: The `._mat` and `._smat` attributes of Matrix/SparseMatrix are deprecated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21715](https://github.com/sympy/sympy/issues/21715) |
| **State** | open |
| **Labels** | `Deprecation Removal`, `domainmatrix`, `matrices` |
| **Opened** | 2021-07-06 |
| **Updated** | 2021-07-21 |

## Body

This is a deprecation removal issue for the `._mat` attribute of Matrix and the `._smat` attribute of SparseMatrix.

These will be deprecated in #21626 (if it is merged).

The internal representation of Matrix and SparseMatrix is changed to be a DomainMatrix in #21626 so that it is no longer possible to expose a mutable list/dict as a way of mutating a Matrix. Instead of `._mat` the new `.flat()` method can be used which returns a new list that can not be used to mutate the Matrix itself. Instead of `._smat` the `.todok()` method can be used which returns a new dict.
