# 13999: sympify should pass evaluate=False to SymPy functions

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#13999](https://github.com/sympy/sympy/issues/13999) |
| **State** | open |
| **Labels** | `core.sympify` |
| **Opened** | 2018-01-24 |
| **Updated** | 2020-06-21 |

## Body

The flag evaluate=False of `sympify` is meant to prevent evaluation: 
```
>>> sympify("2.2 + 3.3", evaluate=False)
2.2 + 3.3
```
But it doesn't help with functions of a floating point argument:
```
>>> sympify("log(5.5)", evaluate=False)
1.70474809223843
```
This is despite `log`, and other SymPy functions, supporting `evaluate=False` on their own: 
```
>>> log(5.5, evaluate=False)
log(5.5)
```

If ` evaluate=False` is set in `sympify`, it should propagate to any SymPy functions found in the parsed string. 
