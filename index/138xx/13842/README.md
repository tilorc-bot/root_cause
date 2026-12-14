# 13842: det(matrix) should support 'method' argument, like matrix.det() does

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13842](https://github.com/sympy/sympy/issues/13842) |
| **State** | open |
| **Labels** | `matrices` |
| **Opened** | 2018-01-05 |
| **Updated** | 2020-03-20 |

## Body

The determinant of a matrix M can be computed as `det(M)` or as `M.det()`. The former is more intuitive syntax for users familiar with other CAS, so even though it's not mentioned anywhere in SymPy docs, it gets used (e.g., in #13835). 

However, there is an inconsistency in that `M.det()` allows the `method` keyword argument, while `det(M)` does not. I think `det` should pass any `**kwargs` it gets along, and its docstring should mention that. 

(Somewhat related: the `method` keyword is not mentioned anywhere in docs either; one has to read the source code to find what it does.) 

Pointers to code: 

1. [`det` function](https://github.com/sympy/sympy/blob/master/sympy/matrices/expressions/determinant.py#L41), 
2. [`_eval_determinant`](https://github.com/sympy/sympy/blob/master/sympy/matrices/matrices.py#L269) method, which is called by it.
3. [`det` method](https://github.com/sympy/sympy/blob/master/sympy/matrices/matrices.py#L382), which is called by the previous method. 
