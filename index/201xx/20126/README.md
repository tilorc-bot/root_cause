# 20126: Add a type check for `_sympify`

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#20126](https://github.com/sympy/sympy/issues/20126) |
| **State** | open |
| **Labels** | `core.sympify` |
| **Opened** | 2020-09-21 |
| **Updated** | 2020-10-04 |

## Body

It is quite common in sympy library code to use `_sympify` as a way to prepare and validate arguments that should be of type `Basic`. However in may cases the argument should be more precise than just `Basic` e.g. it should be a `Boolean`, `Set`, `Expr`, `MatrixExpr` etc. and that is known at the time `_sympify` is called.

Maybe `_sympify` could have an optional second argument that can be used to specify the expected type so that an error can be raised when the result is not of the expected type. It could be something like:
```
>>> _sympify({1}, Set)
{1}
>>> _sympify(1, Set)
SympifyTypeError: Argument was expected to be of type Set but found Integer: 1
```
Perhaps the error message could be better than that but the general gist would be that it could be routine to check for the expected types when using `_sympify` but without any boilerplate.
