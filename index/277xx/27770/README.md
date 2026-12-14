# 27770: Different behaviour of 'parse_expr' for different types

> Index record, written by `tools/sync_index.py` from the GitHub API. It is raw search
> material and makes no claim about the issue. Do not edit: the next sync overwrites it.

| | |
| --- | --- |
| **Issue** | [sympy/sympy#27770](https://github.com/sympy/sympy/issues/27770) |
| **State** | open |
| **Labels** | `parsing` |
| **Opened** | 2025-03-15 |
| **Updated** | 2025-03-15 |

## Body

'parse_expr' with 'evaluate=False' works incorrectly for some types and functions.

Example of usual result:
```
expr_str = "2 + 2"
parsed_expr = parse_expr(expr_str, evaluate=False)
#output: 2 + 2
```

```
expr_str = "log(1) + log(1)"
parsed_expr = parse_expr(expr_str, evaluate=False)
#output: log(1)+log(1)
```

Example of incorrect result:
```
expr_str = "Matrix([1, 2]) + Matrix([1, 2])"
parsed_expr = parse_expr(expr_str, evaluate=False)
#output: Matrix([2, 4])
```

```
expr_str = "factorial(5) + factorial(5)"
parsed_expr = parse_expr(expr_str, evaluate=False)
#output: 120 + 120
```

Not clear why it simplify expression automatically and how to control this behavior.
