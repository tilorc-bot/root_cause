# 25023: [improving readibility]: 

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#25023](https://github.com/sympy/sympy/issues/25023) |
| **State** | open |
| **Labels** | none |
| **Opened** | 2023-04-04 |
| **Updated** | 2023-04-04 |

## Body

While the code is neatly documented, at places there can be verbose and things may seem counter-intuitive. 
For example, https://github.com/ceyxasm/sympy/blob/master/sympy/logic/inference.py

1. We can use import_module directly in the satisfiable function without first checking if algorithm is None.
2. In the valid function, we can simplify the return statement by returning the negation of the satisfiable function.
3. We can replace is with == in the if condition in the satisfiable function when checking if pycosat is not None.  Also, you can use a try-except block instead of checking if the module is None.
