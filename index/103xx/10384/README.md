# 10384: MatPow expresions problem (simplify, expand)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#10384](https://github.com/sympy/sympy/issues/10384) |
| **State** | open |
| **Labels** | `Could Close`, `matrices` |
| **Opened** | 2016-01-12 |
| **Updated** | 2019-12-03 |

## Body

Hi all, well here a little problem with this expressions basically if have a matrix A
A*A!=MatPow(A, 2)

this is because the right side MatPow only use the expresion but it can't be expanded or simplified (don't exist this in MatPow).

Code ex:

```
A
Matrix([
[1, 2],
[3, 4]])
>>> MatPow(A, 2)
Matrix([
[1, 2],
[3, 4]])**2
>>> A*A
Matrix([
[ 7, 10],
[15, 22]])
```

Thx

