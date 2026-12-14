# 15644: Should Matrix Expression's as_explicit method use Sum in its output?

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15644](https://github.com/sympy/sympy/issues/15644) |
| **State** | open |
| **Labels** | `matrices`, `matrices.expressions` |
| **Opened** | 2018-12-15 |
| **Updated** | 2019-01-24 |

## Body

This is the current output of `as_explicit()`:
```
>>> A = MatrixSymbol('A', 9, 2)
>>> (A.T*A).as_explicit()
Matrix([
[                                             A[0, 0]**2 + A[1, 0]**2 + A[2, 0]**2 + A[3, 0]**2 + A[4, 0]**2 + A[5, 0]**2 + A[6, 0]**2 + A[7, 0]**2 + A[8, 0]**2, A[0, 0]*A[0, 1] + A[1, 0]*A[1, 1] + A[2, 0]*A[2, 1] + A[3, 0]*A[3, 1] + A[4, 0]*A[4, 1] + A[5, 0]*A[5, 1] + A[6, 0]*A[6, 1] + A[7, 0]*A[7, 1] + A[8, 0]*A[8, 1]],
[A[0, 0]*A[0, 1] + A[1, 0]*A[1, 1] + A[2, 0]*A[2, 1] + A[3, 0]*A[3, 1] + A[4, 0]*A[4, 1] + A[5, 0]*A[5, 1] + A[6, 0]*A[6, 1] + A[7, 0]*A[7, 1] + A[8, 0]*A[8, 1],                                              A[0, 1]**2 + A[1, 1]**2 + A[2, 1]**2 + A[3, 1]**2 + A[4, 1]**2 + A[5, 1]**2 + A[6, 1]**2 + A[7, 1]**2 + A[8, 1]**2]])
```
I would prefer to get back 
```
Matrix([
[      Sum(A[i, 0]**2, (i, 0, 8)),     Sum(A[i, 0]*A[i, 1], (i, 0, 8))],
[Sum(A[i, 0]**A[i, 1], (i, 0, 8)),      Sum(A[i, 1]**2, (i, 0, 8))]])
```
Rationale: Applying `.doit()` to the latter Matrix expands all sums, returning its most explicit form.

But there is  no `.undoit()` that could be applied to get the latter form from the current `as_explicit`. 

Changing the default behavior would be a breaking change, but perhaps `as_explicit` could have a boolean flag like `do_sums=True`?
