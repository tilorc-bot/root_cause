# 14438: Symbolic implementation of __trunc__ (math.trunc)

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#14438](https://github.com/sympy/sympy/issues/14438) |
| **State** | open |
| **Labels** | `core`, `functions` |
| **Opened** | 2018-03-09 |
| **Updated** | 2023-05-04 |

## Body

The math.trunc function should work on SymPy numeric types, but they don't implement `__trunc__`. See https://docs.python.org/3/library/math.html. 

It could also be implemented symbolically on Expr (any return type is allowed). 
