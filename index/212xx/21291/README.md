# 21291: Add standard namespaces for parse_expr

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#21291](https://github.com/sympy/sympy/issues/21291) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2021-04-11 |
| **Updated** | 2021-04-27 |

## Body

Not sure if this is an issue but the following worked with sympy 1.7.1 and not anymore with 1.8:

```python
import sympy as sp

expr = sp.parse_expr("shape * exp(x)")
```
Give the following error:
```python
ValueError: Error from parse_expr with transformed code: "shape *exp (Symbol ('x' ))"


The above exception was the direct cause of the following exception:

Traceback (most recent call last):

  File "<ipython-input-1-7e220fc8363d>", line 3, in <module>
    expr = sp.parse_expr("shape * exp(x)")

  File "/home/eric/Dev/others/sympy/sympy/parsing/sympy_parser.py", line 1018, in parse_expr
    raise e from ValueError(f"Error from parse_expr with transformed code: {code!r}")

  File "/home/eric/Dev/others/sympy/sympy/parsing/sympy_parser.py", line 1016, in parse_expr
    return eval_expr(code, local_dict, global_dict)

  File "/home/eric/Dev/others/sympy/sympy/parsing/sympy_parser.py", line 910, in eval_expr
    expr = eval(

  File "<string>", line 1, in <module>

TypeError: unsupported operand type(s) for *: 'function' and 'exp'
```

Bisection shows that the failure have been introduced in https://github.com/sympy/sympy/pull/20791. Is it an expected behaviour?

See https://github.com/hyperspy/hyperspy/pull/2701 for background.
