# 19835: apart raises Exception

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#19835](https://github.com/sympy/sympy/issues/19835) |
| **State** | open |
| **Labels** | `polys` |
| **Opened** | 2020-07-24 |
| **Updated** | 2025-02-27 |

## Body

`(2^(-n) (n^2 + n + 5 2^n))/(n (n + 1)).apart()` raises `Exception`.
I guess it is not for non-polynomials.
How to split the expression in `5/(n*(n + 1)) + 2^(-n)`?
