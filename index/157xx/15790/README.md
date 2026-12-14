# 15790: MutableDenseMatrix becomes ImmutableDenseMatrix in printers

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#15790](https://github.com/sympy/sympy/issues/15790) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2019-01-16 |
| **Updated** | 2019-01-29 |

## Body

```
>>>from sympy import *

>>>A = MutableMatrix([[1, 2], [3, 4]])
>>>print_ccode(A)
// Not supported in C:
// ImmutableDenseMatrix
Matrix([
[1, 2],
[3, 4]])

>>>print_fcode(A)
C     Not supported in Fortran:
C     ImmutableDenseMatrix
      Matrix([
      [1, 2],
      [3, 4]])
```

I think it is because of the mutable matrix becoming immutable matrix after `sympify` https://github.com/sympy/sympy/blob/9d53296873723e7a3a287b7508669f830c300400/sympy/printing/codeprinter.py#L94

And #1667 makes sympify to force immutable matrix, regardless of matrix mutablility of matrix

Is it an intended behavior?
