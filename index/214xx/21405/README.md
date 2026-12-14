# 21405: The RawMatrix class is deprecated

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21405](https://github.com/sympy/sympy/issues/21405) |
| **State** | open |
| **Labels** | `Deprecation Removal`, `matrices`, `polys` |
| **Opened** | 2021-04-30 |
| **Updated** | 2021-05-16 |

## Body

Since #21402 the RawMatrix class is deprecated. The RawMatrix class was a subclass of Matrix that used domain elements instead of Expr as the elements of the matrix. This breaks a key internal invariant of Matrix and this kind of subclassing limits improvements to the Matrix class so this is deprecated and will likely not work soon in a new release of sympy.

The only part of sympy that documented the use of the RawMatrix class was the Smith normal form code and that has now been changed to use DomainMatrix instead. It is recommended that anyone using RawMatrix with the previous Smith Normal Form code should switch to using DomainMatrix as shown in #21402. A better API for the Smith normal form will be added later.
